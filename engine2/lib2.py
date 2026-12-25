"""Neuer Stil: beleuchtetes 2,5D (Parallax, Licht-Map, Bokeh, Bloom, Filmkorn). Alles original gezeichnet."""
import math, numpy as np, cv2, cairocffi as cairo

W, H = 1080, 1920
PX, PY = 60, 100
LW, LH = W + 2 * PX, H + 2 * PY
rng = np.random.default_rng(11)


def surf(w=LW, h=LH):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    return s, cairo.Context(s)


def toarr(s):
    s.flush()
    a = np.frombuffer(s.get_data(), np.uint8).reshape(s.get_height(), s.get_stride() // 4, 4)[:, :s.get_width()]
    return a.copy()


def rgb(c, a=1.0):
    return (c[0] / 255, c[1] / 255, c[2] / 255, a)


def lin(x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for o, c, *a in stops:
        g.add_color_stop_rgba(o, *rgb(c, a[0] if a else 1))
    return g


def rad(x, y, r0, r1, stops):
    g = cairo.RadialGradient(x, y, r0, x, y, r1)
    for o, c, *a in stops:
        g.add_color_stop_rgba(o, *rgb(c, a[0] if a else 1))
    return g


def over(dst, src):
    """dst uint8 BGR (H,W,3), src premult BGRA gleicher Groesse."""
    a = src[..., 3:4].astype(np.uint16)
    out = src[..., :3].astype(np.uint16) + dst.astype(np.uint16) * (255 - a) // 255
    dst[:] = np.minimum(out, 255).astype(np.uint8)


class Cam:
    def __init__(self, z0, z1, fx, fy, pan0=(0, 0), pan1=(0, 0), dur=1.0, ease=True):
        self.z0, self.z1, self.fx, self.fy, self.p0, self.p1, self.dur, self.ease = z0, z1, fx, fy, pan0, pan1, dur, ease

    def at(self, t):
        u = min(max(t / self.dur, 0), 1)
        if self.ease: u = u * u * (3 - 2 * u)
        self.Z = self.z0 + (self.z1 - self.z0) * u
        self.px = self.p0[0] + (self.p1[0] - self.p0[0]) * u
        self.py = self.p0[1] + (self.p1[1] - self.p0[1]) * u
        return self

    def s(self, d): return 1 + (self.Z - 1) * d

    def M(self, d):
        s = self.s(d); tx = self.px * d; ty = self.py * d
        return np.float32([[s, 0, -s * (PX + self.fx) + self.fx + tx], [0, s, -s * (PY + self.fy) + self.fy + ty]])

    def pt(self, x, y, d):
        s = self.s(d)
        return s * (x - self.fx) + self.fx + self.px * d, s * (y - self.fy) + self.fy + self.py * d

    def apply(self, ctx, d):
        s = self.s(d)
        ctx.translate(self.fx + self.px * d, self.fy + self.py * d); ctx.scale(s, s); ctx.translate(-self.fx, -self.fy)


def warp(layer, cam, d):
    return cv2.warpAffine(layer, cam.M(d), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)


# ---------------------------------------------------------------- Licht
_yy, _xx = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32)
_yy *= 4; _xx *= 4


def lightmap(sources, ambient):
    """sources: [(x,y,radius,(r,g,b) 0-1.5, intensity)] -> float32 (H,W,3) BGR-Multiplikator."""
    amb = np.array(ambient[::-1], np.float32)
    L = np.ones((H // 4, W // 4, 3), np.float32) * amb
    for x, y, R, col, I in sources:
        d = np.sqrt((_xx - x) ** 2 + ((_yy - y) * 0.85) ** 2) / R
        f = np.exp(-d ** 1.5) * I
        L += f[..., None] * np.array(col[::-1], np.float32)
    return cv2.resize(L, (W, H), interpolation=cv2.INTER_LINEAR)


def apply_light(frame, L):
    frame[:] = np.clip(frame.astype(np.float32) * L, 0, 255).astype(np.uint8)


_glow_sprite = None


def glow(add, x, y, R, col_bgr, I):
    """additiver weicher Lichtfleck."""
    global _glow_sprite
    if _glow_sprite is None:
        g = np.mgrid[-64:64, -64:64].astype(np.float32) / 64
        d = np.sqrt(g[0] ** 2 + g[1] ** 2)
        _glow_sprite = np.clip(1 - d, 0, 1) ** 2.2
    n = int(R * 2)
    if n < 4: return
    sp = cv2.resize(_glow_sprite, (n, n), interpolation=cv2.INTER_LINEAR)
    x0, y0 = int(x - R), int(y - R)
    sx0, sy0 = max(0, -x0), max(0, -y0); x1, y1 = min(W, x0 + n), min(H, y0 + n)
    if x1 <= max(0, x0) or y1 <= max(0, y0): return
    reg = sp[sy0:sy0 + (y1 - max(0, y0)), sx0:sx0 + (x1 - max(0, x0))]
    for c in range(3):
        add[max(0, y0):y1, max(0, x0):x1, c] = np.minimum(255, add[max(0, y0):y1, max(0, x0):x1, c] + reg * col_bgr[c] * I).astype(np.uint8)


# ---------------------------------------------------------------- Nachbearbeitung
def make_grade():
    x = np.arange(256) / 255.0
    s = x * x * (3 - 2 * x)
    base = 0.55 * x + 0.45 * s
    b = np.clip(base * 1.00 + 0.045 * (1 - x) ** 2, 0, 1)   # Schatten -> Blau/Teal
    g = np.clip(base * 1.00 + 0.020 * (1 - x) ** 2, 0, 1)
    r = np.clip(base * 1.02 - 0.012 * (1 - x) ** 2, 0, 1)
    lut = np.stack([b, g, r], -1) * 255
    return np.ascontiguousarray(lut.astype(np.uint8).reshape(256, 1, 3))


GRADE = make_grade()
_vy, _vx = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = (1 - 0.62 * np.clip((np.sqrt(((_vx - W / 2) / (W * 0.62)) ** 2 + ((_vy - H * 0.47) / (H * 0.62)) ** 2)) ** 2.2, 0, 1))[..., None].astype(np.float32)
GRAIN = [(rng.standard_normal((H // 2, W // 2)) * 4.0).astype(np.float32) for _ in range(6)]


def post(frame, add, k):
    f = frame.astype(np.int16)
    f = np.minimum(f + add, 255).astype(np.uint8)
    # Bloom
    small = cv2.resize(f, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    br = cv2.subtract(small, 175)
    b1 = cv2.GaussianBlur(br, (0, 0), 7); b2 = cv2.GaussianBlur(br, (0, 0), 22)
    bloom = cv2.resize(cv2.addWeighted(b1, 0.8, b2, 0.9, 0), (W, H), interpolation=cv2.INTER_LINEAR)
    f = cv2.add(f, bloom)
    f = cv2.LUT(f, GRADE)
    f = np.clip(f.astype(np.float32) * VIG, 0, 255)
    gn = cv2.resize(GRAIN[k % 6], (W, H), interpolation=cv2.INTER_LINEAR)
    f += gn[..., None]
    return np.clip(f, 0, 255).astype(np.uint8)


# ---------------------------------------------------------------- Zeichnen: Kerze
def flame(ctx, x, y, h, w, t, seed=0.0, scale=1.0):
    fl = 1 + 0.07 * math.sin(t * 17 + seed) + 0.05 * math.sin(t * 29 + 1.3 + seed) + 0.03 * math.sin(t * 43 + seed * 2)
    sway = w * 0.28 * (math.sin(t * 7.3 + seed) * 0.6 + math.sin(t * 11.1 + 2 + seed) * 0.4)
    for k, (sc, c0, c1) in enumerate(((1.0, (255, 120, 20), (255, 190, 70)), (0.68, (255, 190, 70), (255, 235, 150)), (0.36, (255, 245, 200), (255, 255, 245)))):
        hh = h * sc * fl; ww = w * sc
        ctx.new_path()
        ctx.move_to(x, y)
        ctx.curve_to(x - ww, y - hh * 0.30, x - ww * 0.55, y - hh * 0.78, x + sway * sc, y - hh)
        ctx.curve_to(x + ww * 0.55, y - hh * 0.78, x + ww, y - hh * 0.30, x, y)
        ctx.set_source(lin(x, y, x, y - hh, [(0, c0, 0.95), (0.5, c1, 0.95), (1, c1, 0.75)]))
        ctx.fill()
    # blauer Kern unten
    ctx.new_path(); ctx.arc(x, y - h * 0.08, w * 0.2, 0, 6.3)
    ctx.set_source(rad(x, y - h * 0.08, 0, w * 0.2, [(0, (90, 120, 255), 0.7), (1, (90, 120, 255), 0)])); ctx.fill()
    return fl, sway


def candle(ctx, x, base, w, h, t, fh=None, seed=0.0, dish=True):
    fh = fh or h * 0.36
    if dish:
        ctx.new_path(); ctx.save(); ctx.translate(x, base + w * 0.08); ctx.scale(1, 0.22); ctx.arc(0, 0, w * 1.45, 0, 6.3); ctx.restore()
        ctx.set_source(lin(x - w * 1.4, 0, x + w * 1.4, 0, [(0, (50, 44, 40)), (0.5, (120, 104, 84)), (1, (40, 36, 34))])); ctx.fill()
    # Koerper
    ctx.new_path(); ctx.move_to(x - w / 2, base - h)
    ctx.line_to(x - w / 2, base); ctx.curve_to(x - w / 2, base + w * 0.12, x + w / 2, base + w * 0.12, x + w / 2, base)
    ctx.line_to(x + w / 2, base - h); ctx.close_path()
    ctx.set_source(lin(x - w / 2, 0, x + w / 2, 0, [(0, (190, 150, 105)), (0.35, (255, 238, 195)), (0.7, (250, 226, 175)), (1, (185, 145, 100))])); ctx.fill()
    # Tropfen
    for dx, dl in ((-0.32, 0.30), (0.18, 0.46), (0.36, 0.22)):
        ctx.new_path(); xx = x + dx * w
        ctx.move_to(xx - w * 0.06, base - h); ctx.line_to(xx - w * 0.06, base - h + h * dl)
        ctx.arc(xx, base - h + h * dl, w * 0.06, math.pi, 0); ctx.line_to(xx + w * 0.06, base - h)
        ctx.set_source_rgba(1, 0.96, 0.8, 0.85); ctx.fill()
    # Wachsteich oben
    ctx.new_path(); ctx.save(); ctx.translate(x, base - h); ctx.scale(1, 0.2); ctx.arc(0, 0, w / 2, 0, 6.3); ctx.restore()
    ctx.set_source(rad(x, base - h, 0, w / 2, [(0, (255, 245, 205)), (1, (240, 200, 130))])); ctx.fill()
    ctx.set_source_rgba(0.1, 0.07, 0.05, 1); ctx.set_line_width(max(2, w * 0.03))
    ctx.move_to(x, base - h + 2); ctx.line_to(x + w * 0.02, base - h - fh * 0.12); ctx.stroke()
    return flame(ctx, x + w * 0.02, base - h - fh * 0.1, fh, w * 0.34, t, seed)


# ---------------------------------------------------------------- Zeichnen: Kapelle
def chapel_bg(seed=3):
    r = np.random.default_rng(seed)
    s, c = surf(); c.translate(PX, PY)
    c.set_source(lin(0, 0, 0, H, [(0, (14, 20, 34)), (0.5, (26, 30, 42)), (0.72, (30, 24, 22)), (1, (14, 12, 12))])); c.paint()
    # Steinbloecke
    y = -20; row = 0
    while y < 1380:
        hgt = 96 + r.integers(-8, 10); x = -60 - (row % 2) * 120
        while x < W + 60:
            wd = 190 + r.integers(-30, 60); v = r.integers(-10, 12)
            c.rectangle(x + 3, y + 3, wd - 6, hgt - 6)
            c.set_source(lin(x, y, x, y + hgt, [(0, (62 + v, 68 + v, 84 + v)), (1, (44 + v, 48 + v, 62 + v))])); c.fill()
            x += wd
        y += hgt; row += 1
    c.set_source_rgba(0.04, 0.05, 0.08, 0.9); c.set_line_width(5)
    y = 0
    while y < 1400:
        c.move_to(-50, y); c.line_to(W + 50, y); c.stroke(); y += 100
    # Spitzbogenfenster
    cx, top, bot, hw = 540, 170, 760, 170
    def arch(c, cx, top, bot, hw):
        c.new_path(); c.move_to(cx - hw, bot); c.line_to(cx - hw, top + hw * 1.3)
        c.curve_to(cx - hw, top + hw * 0.6, cx - hw * 0.4, top + 40, cx, top)
        c.curve_to(cx + hw * 0.4, top + 40, cx + hw, top + hw * 0.6, cx + hw, top + hw * 1.3)
        c.line_to(cx + hw, bot); c.close_path()
    arch(c, cx, top - 26, bot + 26, hw + 26); c.set_source_rgb(0.03, 0.035, 0.05); c.fill()
    arch(c, cx, top, bot, hw)
    c.set_source(lin(0, top, 0, bot, [(0, (205, 228, 255)), (0.5, (120, 160, 215)), (1, (60, 90, 150))])); c.fill()
    c.set_source_rgb(0.04, 0.045, 0.06); c.set_line_width(14)
    c.move_to(cx, top + 60); c.line_to(cx, bot); c.stroke()
    c.move_to(cx - hw, top + 330); c.line_to(cx + hw, top + 330); c.stroke()
    c.new_path(); c.arc(cx, top + 200, 70, 0, 6.3); c.set_line_width(10); c.stroke()
    # Seitenbogen (dunkle Nischen)
    for sx in (-1, 1):
        arch(c, 540 + sx * 520, 420, 1380, 150); c.set_source_rgba(0.02, 0.025, 0.04, 0.85); c.fill()
    # Boden
    c.new_path(); c.rectangle(-60, 1380, W + 120, 700)
    c.set_source(lin(0, 1380, 0, H + 100, [(0, (36, 30, 30)), (1, (10, 9, 10))])); c.fill()
    c.set_source_rgba(0.02, 0.02, 0.03, 0.8); c.set_line_width(4)
    for k in range(-8, 9):
        c.move_to(540 + k * 70, 1380); c.line_to(540 + k * 420, H + 100); c.stroke()
    for k in range(1, 7):
        yy = 1380 + (k / 7) ** 1.9 * 560; c.move_to(-60, yy); c.line_to(W + 60, yy); c.stroke()
    return toarr(s)


def columns_layer():
    s, c = surf(); c.translate(PX, PY)
    for sx, x0 in ((-1, 0), (1, W)):
        xx = x0 + sx * 70
        c.new_path(); c.rectangle(xx - 90, -80, 180, 1700)
        c.set_source(lin(xx - 90, 0, xx + 90, 0, [(0, (10, 12, 18)), (0.5, (36, 40, 54)), (1, (10, 12, 18))])); c.fill()
        c.new_path(); c.rectangle(xx - 120, 1500, 240, 160); c.set_source_rgb(0.05, 0.055, 0.07); c.fill()
    # Rippen oben
    c.set_source_rgba(0.03, 0.035, 0.05, 1); c.set_line_width(46)
    c.move_to(-20, 560); c.curve_to(200, 80, 420, -20, 540, -120); c.stroke()
    c.move_to(W + 20, 560); c.curve_to(W - 200, 80, W - 420, -20, 540, -120); c.stroke()
    return toarr(s)


def pews_layer():
    s, c = surf(); c.translate(PX, PY)
    c.set_source_rgb(0.01, 0.012, 0.018)
    for i, (x0, wd, y0) in enumerate(((-120, 520, 1700), (640, 600, 1730))):
        c.new_path(); c.move_to(x0, H + 120); c.line_to(x0, y0); c.line_to(x0 + wd, y0 - 40 * (1 if i == 0 else -1)); c.line_to(x0 + wd, H + 120); c.close_path(); c.fill()
    c.new_path(); c.rectangle(-100, 1840, W + 200, 300); c.fill()
    return toarr(s)


def rays_layer(x0=540, y0=500, spread=(-760, 160)):
    s, c = surf(); c.translate(PX, PY)
    for k, (a, wd, al) in enumerate(((-0.34, 90, .20), (-0.18, 140, .26), (-0.02, 70, .16), (0.12, 120, .22), (0.26, 80, .15))):
        L = 1500
        xa = x0 + math.tan(a) * L
        c.new_path(); c.move_to(x0 - wd * 0.25, y0); c.line_to(x0 + wd * 0.25, y0); c.line_to(xa + wd * 1.6, y0 + L); c.line_to(xa - wd * 1.6, y0 + L); c.close_path()
        c.set_source(lin(0, y0, 0, y0 + L, [(0, (170, 205, 255), al), (1, (110, 150, 210), 0)])); c.fill()
    a = toarr(s)
    a = cv2.GaussianBlur(a, (0, 0), 14)
    return a


# ---------------------------------------------------------------- Zeichnen: Figuren (Silhouetten mit Randlicht)
def figure(ctx, x, base, Hh, lit=1, sway=0.0, kneel=0.0, hood=True, shade=0.0, rim=1.0):
    ctx.save(); ctx.translate(x, base)
    ctx.scale(1, 1 - kneel * 0.26)
    h = Hh; r = h * 0.085
    hy = -h * 0.80 + sway * 2.5
    cb = (30 + shade, 28 + shade, 42 + shade)
    # Koerper mit Schulterkante
    ctx.new_path(); ctx.move_to(-r * 0.95, hy + r * 1.5)
    ctx.curve_to(-r * 2.6, hy + r * 1.8, -r * 3.6, hy + r * 3.2, -h * 0.20, -h * 0.42)
    ctx.curve_to(-h * 0.30, -h * 0.20, -h * 0.34, -h * 0.05, -h * 0.36, 0)
    ctx.line_to(h * 0.36, 0)
    ctx.curve_to(h * 0.34, -h * 0.05, h * 0.30, -h * 0.20, h * 0.20, -h * 0.42)
    ctx.curve_to(r * 3.6, hy + r * 3.2, r * 2.6, hy + r * 1.8, r * 0.95, hy + r * 1.5)
    ctx.close_path()
    ctx.set_source(lin(0, hy, 0, 0, [(0, (cb[0] + 22, cb[1] + 18, cb[2] + 20)), (0.5, cb), (1, (cb[0] * .6, cb[1] * .6, cb[2] * .6))])); ctx.fill_preserve()
    ctx.set_source(lin(h * 0.36 * lit, 0, 0, 0, [(0, (255, 170, 90), 0.95 * rim), (0.55, (255, 130, 50), 0.0)])); ctx.fill()
    # Kapuze: Spitzkegel
    ctx.new_path(); ctx.move_to(-r * 1.55, hy + r * 1.6)
    ctx.curve_to(-r * 1.9, hy - r * 0.4, -r * 0.9, hy - r * 1.5, sway * 1.5, hy - r * 2.5)
    ctx.curve_to(r * 0.9, hy - r * 1.5, r * 1.9, hy - r * 0.4, r * 1.55, hy + r * 1.6)
    ctx.curve_to(r * 0.7, hy + r * 2.0, -r * 0.7, hy + r * 2.0, -r * 1.55, hy + r * 1.6); ctx.close_path()
    ctx.set_source_rgb(*((cb[0] + 6) / 255, (cb[1] + 5) / 255, (cb[2] + 8) / 255)); ctx.fill_preserve()
    ctx.set_source(lin(r * 1.9 * lit, 0, -r * 0.4 * lit, 0, [(0, (255, 185, 110), 1.0 * rim), (0.8, (255, 130, 50), 0)])); ctx.fill()
    # dunkles Gesichtsloch
    ctx.new_path(); ctx.save(); ctx.translate(-r * 0.15 * lit, hy + r * 0.35); ctx.scale(1, 1.25); ctx.arc(0, 0, r * 0.95, 0, 6.3); ctx.restore()
    ctx.set_source_rgba(0.02, 0.02, 0.03, 0.95); ctx.fill()
    ctx.restore()


# ---------------------------------------------------------------- Zeichnen: Gesicht
def face(ctx, cx, cy, S, p):
    """S = Kopfhoehe in px. p: skin, light(+1 rechts beleuchtet), age 0-1, gaze (gx,gy), blink, worry, beard, wear ('hood'|'coif'), hair"""
    A = p.get('age', 0.0); light = p.get('light', 1); gx, gy = p.get('gaze', (0, 0)); blink = p.get('blink', 0.0); worry = p.get('worry', 0.0)
    skin = p.get('skin', (214, 170, 140)); dark = tuple(int(c * 0.55) for c in skin)
    w = 0.40 * S; h = 0.5 * S
    # Schultern / Gewand
    robe = p.get('robe', (22, 22, 30))
    ctx.new_path(); ctx.move_to(cx - 0.34 * S, cy + 0.42 * S)
    ctx.curve_to(cx - 0.9 * S, cy + 0.62 * S, cx - 1.15 * S, cy + 1.1 * S, cx - 1.2 * S, cy + 2.0 * S)
    ctx.line_to(cx + 1.2 * S, cy + 2.0 * S)
    ctx.curve_to(cx + 1.15 * S, cy + 1.1 * S, cx + 0.9 * S, cy + 0.62 * S, cx + 0.34 * S, cy + 0.42 * S); ctx.close_path()
    ctx.set_source(lin(cx - S, 0, cx + S, 0, [(0, robe), (0.5, tuple(int(c * 1.5) for c in robe)), (1, robe)])); ctx.fill()
    # Hals
    ctx.new_path(); ctx.rectangle(cx - 0.17 * S, cy + 0.3 * S, 0.34 * S, 0.3 * S)
    ctx.set_source(lin(cx - 0.17 * S, 0, cx + 0.17 * S, 0, [(0, skin if light < 0 else dark), (1, dark if light < 0 else skin)])); ctx.fill()
    # Haar / Huelle (hinten)
    if p.get('wear') == 'coif':
        hair = p.get('hair', (90, 60, 40)); gray = (170, 165, 160)
        hc = tuple(int(hair[i] * (1 - A) + gray[i] * A) for i in range(3))
        ctx.new_path(); ctx.save(); ctx.translate(cx, cy - 0.02 * S); ctx.scale(1, 1.12); ctx.arc(0, 0, w * 1.18, 0, 6.3); ctx.restore()
        ctx.set_source_rgb(*(c / 255 for c in hc)); ctx.fill()
    def head(c):
        c.new_path(); c.move_to(cx, cy - h)
        c.curve_to(cx + w * 1.05, cy - h, cx + w * 1.0, cy + h * 0.25, cx + w * 0.55, cy + h * 0.75)
        c.curve_to(cx + w * 0.35, cy + h * 0.98, cx + w * 0.12, cy + h, cx, cy + h)
        c.curve_to(cx - w * 0.12, cy + h, cx - w * 0.35, cy + h * 0.98, cx - w * 0.55, cy + h * 0.75)
        c.curve_to(cx - w * 1.0, cy + h * 0.25, cx - w * 1.05, cy - h, cx, cy - h); c.close_path()
    head(ctx)
    ctx.set_source(lin(cx - w, 0, cx + w, 0, [(0, skin if light < 0 else dark), (0.45, skin), (1, dark if light < 0 else skin)])); ctx.fill()
    # Wangen / Tiefe
    for sx in (-1, 1):
        ctx.new_path(); ctx.arc(cx + sx * w * 0.55, cy + h * 0.25, w * 0.42, 0, 6.3)
        ctx.set_source(rad(cx + sx * w * 0.55, cy + h * 0.25, 0, w * 0.42, [(0, (230, 130, 110), 0.22 * (1 - A * 0.5)), (1, (230, 130, 110), 0)])); ctx.fill()
    # Augen
    ey = cy - 0.06 * S; ex = 0.155 * S
    for sx in (-1, 1):
        X = cx + sx * ex
        ctx.new_path(); ctx.save(); ctx.translate(X, ey - 0.012 * S); ctx.scale(1, 0.6); ctx.arc(0, 0, 0.1 * S, 0, 6.3); ctx.restore()
        ctx.set_source(rad(X, ey, 0, 0.1 * S, [(0, dark, 0.0), (0.6, dark, 0.25), (1, dark, 0)])); ctx.fill()
        ew = 0.075 * S; eh = 0.043 * S * (1 - blink * 0.95) * (1 + 0.55 * p.get('wide', 0.0))
        ctx.new_path(); ctx.move_to(X - ew, ey)
        ctx.curve_to(X - ew * 0.5, ey - eh * 1.5, X + ew * 0.5, ey - eh * 1.5, X + ew, ey)
        ctx.curve_to(X + ew * 0.5, ey + eh * 0.9, X - ew * 0.5, ey + eh * 0.9, X - ew, ey); ctx.close_path()
        ctx.save(); ctx.clip_preserve()
        ctx.set_source_rgb(0.92, 0.89, 0.84); ctx.paint()
        ix = X + gx * ew * 0.45; iy = ey + gy * eh * 0.4; ir = 0.033 * S
        ctx.new_path(); ctx.arc(ix, iy, ir, 0, 6.3)
        ctx.set_source(rad(ix, iy, 0, ir, [(0, p.get('iris', (110, 150, 120))), (0.6, tuple(int(c * 0.6) for c in p.get('iris', (110, 150, 120)))), (1, (30, 28, 24))])); ctx.fill()
        ctx.new_path(); ctx.arc(ix, iy, ir * 0.42, 0, 6.3); ctx.set_source_rgb(0.03, 0.03, 0.03); ctx.fill()
        ctx.new_path(); ctx.arc(ix + ir * 0.35 * light, iy - ir * 0.35, ir * 0.28, 0, 6.3); ctx.set_source_rgba(1, 0.93, 0.8, 0.95); ctx.fill()
        ctx.restore()
        ctx.new_path(); ctx.move_to(X - ew * 1.05, ey + 0.004 * S)
        ctx.curve_to(X - ew * 0.5, ey - eh * 1.6, X + ew * 0.5, ey - eh * 1.6, X + ew * 1.1, ey + 0.004 * S)
        ctx.set_source_rgba(0.08, 0.05, 0.04, 1); ctx.set_line_width(0.012 * S); ctx.stroke()
        # Augenbraue
        inner_y = cy - 0.15 * S - 0.035 * S * worry; outer_y = cy - 0.13 * S + 0.012 * S * worry
        ctx.new_path(); ctx.move_to(cx + sx * 0.055 * S, inner_y)
        ctx.curve_to(cx + sx * 0.11 * S, inner_y - 0.02 * S, cx + sx * 0.18 * S, outer_y - 0.025 * S, cx + sx * 0.235 * S, outer_y)
        bc = p.get('brow', (60, 45, 40)); ctx.set_source_rgb(*(c / 255 for c in bc)); ctx.set_line_width(0.026 * S * (1 + 0.5 * A)); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    # Nase
    ctx.new_path(); ctx.move_to(cx - 0.012 * S * light, cy - 0.06 * S); ctx.curve_to(cx + 0.03 * S * light, cy + 0.0, cx + 0.05 * S * light, cy + 0.05 * S, cx + 0.01 * S, cy + 0.085 * S)
    ctx.set_source_rgba(*(c / 255 for c in dark), 0.55); ctx.set_line_width(0.016 * S); ctx.stroke()
    ctx.new_path(); ctx.arc(cx - 0.03 * S, cy + 0.088 * S, 0.012 * S, 0, 6.3); ctx.arc(cx + 0.03 * S, cy + 0.088 * S, 0.012 * S, 0, 6.3); ctx.set_source_rgba(0.1, 0.05, 0.04, 0.6); ctx.fill()
    # Mund
    my = cy + 0.27 * S; mw = 0.075 * S
    sad = p.get('mouth', 0.0)
    ctx.new_path(); ctx.move_to(cx - mw, my + sad * 0.012 * S); ctx.curve_to(cx - mw * 0.3, my + 0.012 * S - sad * 0.012 * S, cx + mw * 0.3, my + 0.012 * S - sad * 0.012 * S, cx + mw, my + sad * 0.012 * S)
    ctx.set_source_rgba(0.35, 0.12, 0.1, 0.9); ctx.set_line_width(0.014 * S); ctx.stroke()
    # Falten
    if A > 0.02:
        ctx.set_source_rgba(0.12, 0.06, 0.05, min(0.75, A * 0.85)); ctx.set_line_width(0.0075 * S)
        for i, yy in enumerate((-0.30, -0.255, -0.21)):
            ctx.new_path(); ctx.move_to(cx - 0.2 * S, cy + yy * S); ctx.curve_to(cx - 0.07 * S, cy + (yy - 0.012) * S, cx + 0.07 * S, cy + (yy - 0.012) * S, cx + 0.2 * S, cy + yy * S); ctx.stroke()
        for sx in (-1, 1):
            for k in range(3):
                ctx.new_path(); ctx.move_to(cx + sx * 0.23 * S, ey + (k - 1) * 0.022 * S); ctx.line_to(cx + sx * 0.30 * S, ey + (k - 1) * 0.04 * S); ctx.stroke()
            ctx.new_path(); ctx.move_to(cx + sx * 0.085 * S, cy + 0.095 * S); ctx.curve_to(cx + sx * 0.14 * S, cy + 0.15 * S, cx + sx * 0.14 * S, cy + 0.21 * S, cx + sx * 0.11 * S, cy + 0.26 * S); ctx.stroke()
            ctx.new_path(); ctx.move_to(cx + sx * 0.08 * S, ey + 0.06 * S); ctx.curve_to(cx + sx * 0.15 * S, ey + 0.085 * S, cx + sx * 0.2 * S, ey + 0.075 * S, cx + sx * 0.23 * S, ey + 0.05 * S); ctx.stroke()
        ctx.new_path(); ctx.move_to(cx - 0.02 * S, cy - 0.17 * S); ctx.line_to(cx - 0.02 * S, cy - 0.1 * S); ctx.move_to(cx + 0.02 * S, cy - 0.17 * S); ctx.line_to(cx + 0.02 * S, cy - 0.1 * S); ctx.stroke()
    # Bart
    if p.get('beard'):
        ctx.new_path(); ctx.move_to(cx - w * 0.98, cy + h * 0.05)
        ctx.curve_to(cx - w * 0.9, cy + h * 0.9, cx - w * 0.3, cy + h * 1.55, cx, cy + h * 1.62)
        ctx.curve_to(cx + w * 0.3, cy + h * 1.55, cx + w * 0.9, cy + h * 0.9, cx + w * 0.98, cy + h * 0.05)
        ctx.curve_to(cx + w * 0.7, cy + h * 0.28, cx + w * 0.34, cy + h * 0.34, cx + mw * 1.4, cy + h * 0.42)
        ctx.curve_to(cx + mw * 0.5, cy + h * 0.5, cx - mw * 0.5, cy + h * 0.5, cx - mw * 1.4, cy + h * 0.42)
        ctx.curve_to(cx - w * 0.34, cy + h * 0.34, cx - w * 0.7, cy + h * 0.28, cx - w * 0.98, cy + h * 0.05); ctx.close_path()
        ctx.set_source(lin(cx - w, 0, cx + w, 0, [(0, (150, 150, 155) if light > 0 else (235, 232, 225)), (0.5, (240, 238, 232)), (1, (235, 232, 225) if light > 0 else (150, 150, 155))])); ctx.fill()
        ctx.set_source_rgba(0.6, 0.6, 0.62, 0.55); ctx.set_line_width(0.006 * S)
        for k in range(14):
            xx = cx + (k - 7) * w * 0.12
            ctx.new_path(); ctx.move_to(xx, cy + h * 0.55); ctx.curve_to(xx + 8, cy + h * 0.9, xx - 6, cy + h * 1.2, xx + (k - 7) * 3, cy + h * 1.5); ctx.stroke()
        # Schnurrbart
        ctx.new_path(); ctx.move_to(cx, cy + h * 0.38)
        ctx.curve_to(cx + w * 0.3, cy + h * 0.28, cx + w * 0.5, cy + h * 0.45, cx + w * 0.55, cy + h * 0.6)
        ctx.curve_to(cx + w * 0.3, cy + h * 0.5, cx + w * 0.1, cy + h * 0.5, cx, cy + h * 0.5)
        ctx.curve_to(cx - w * 0.1, cy + h * 0.5, cx - w * 0.3, cy + h * 0.5, cx - w * 0.55, cy + h * 0.6)
        ctx.curve_to(cx - w * 0.5, cy + h * 0.45, cx - w * 0.3, cy + h * 0.28, cx, cy + h * 0.38); ctx.set_source_rgb(0.93, 0.92, 0.88); ctx.fill()
    # Kurzhaar / Kappe
    wear = p.get('wear')
    if wear in ('none', 'cap'):
        hc = p.get('hair', (70, 48, 34)); gray = (185, 182, 176); hc = tuple(int(hc[i] * (1 - A * 0.8) + gray[i] * A * 0.8) for i in range(3))
        ctx.new_path(); ctx.move_to(cx - w * 1.0, cy - 0.02 * S)
        ctx.curve_to(cx - w * 1.15, cy - h * 1.05, cx + w * 1.15, cy - h * 1.05, cx + w * 1.0, cy - 0.02 * S)
        ctx.curve_to(cx + w * 0.95, cy - 0.2 * S, cx + w * 0.8, cy - 0.3 * S, cx + w * 0.45, cy - 0.33 * S)
        ctx.curve_to(cx + w * 0.2, cy - 0.37 * S, cx - w * 0.2, cy - 0.29 * S, cx - w * 0.5, cy - 0.34 * S)
        ctx.curve_to(cx - w * 0.85, cy - 0.3 * S, cx - w * 0.95, cy - 0.2 * S, cx - w * 1.0, cy - 0.02 * S); ctx.close_path()
        ctx.set_source(lin(cx - w, cy - h, cx + w, cy, [(0, tuple(int(c * 1.25) for c in hc)), (1, tuple(int(c * 0.7) for c in hc))])); ctx.fill()
        if wear == 'cap':
            cc = p.get('cloth', (70, 40, 36)); ctx.save(); ctx.translate(cx + 0.03 * S, cy - 0.46 * S); ctx.rotate(-0.12); ctx.scale(1, 0.34)
            ctx.arc(0, 0, 0.52 * S, 0, 6.3); ctx.restore()
            ctx.set_source(lin(cx - 0.5 * S, 0, cx + 0.5 * S, 0, [(0, tuple(int(c * 0.6) for c in cc)), (0.5, tuple(int(c * 1.3) for c in cc)), (1, tuple(int(c * 0.6) for c in cc))])); ctx.fill()
    # Huelle / Haube vorne (Ring mit Gesichtsoeffnung)
    if wear in ('hood', 'coif'):
        col = p.get('cloth', (24, 24, 32) if wear == 'hood' else (226, 216, 196))
        ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        ctx.new_path()
        k = 1.5 if wear == 'hood' else 1.13
        ctx.save(); ctx.translate(cx, cy - 0.06 * S); ctx.scale(1, 1.25); ctx.arc(0, 0, w * k * 1.12, 0, 6.3); ctx.restore()
        ctx.save(); ctx.translate(cx, cy + (0.05 if wear == 'hood' else 0.03) * S); ctx.scale(1, 1.0); ctx.arc(0, 0, w * (0.97 if wear == 'hood' else 1.0), 0, 6.3); ctx.restore()
        ctx.set_source(lin(cx - w * 1.5, 0, cx + w * 1.5, 0, [(0, tuple(int(c * (0.6 if light > 0 else 1.15)) for c in col)), (0.5, col), (1, tuple(int(c * (1.15 if light > 0 else 0.6)) for c in col))])); ctx.fill()
        ctx.set_fill_rule(cairo.FILL_RULE_WINDING)
        # Schatten der Huelle auf der Stirn
        ctx.new_path(); ctx.save(); ctx.translate(cx, cy - 0.06 * S); ctx.scale(1, 1.25); ctx.arc(0, 0, w * 1.02, 0, 6.3); ctx.restore()
        ctx.set_source(rad(cx, cy - 0.3 * S, 0.1 * S, 0.45 * S, [(0, (0, 0, 0), 0.55), (1, (0, 0, 0), 0)])); ctx.fill()
        if wear == 'coif' and A < 1.0:
            pass
        if wear == 'coif':
            # Haarstraehnen an der Stirn
            hair = p.get('hair', (90, 60, 40)); gray = (190, 186, 180)
            hc = tuple(int(hair[i] * (1 - A) + gray[i] * A) for i in range(3))
            ctx.set_source_rgb(*(c / 255 for c in hc)); ctx.set_line_width(0.012 * S)
            for sx in (-1, 1):
                for k in range(4):
                    ctx.new_path(); ctx.move_to(cx + sx * 0.02 * S, cy - 0.33 * S); ctx.curve_to(cx + sx * 0.12 * S, cy - 0.31 * S, cx + sx * 0.22 * S, cy - 0.25 * S + k * 0.01 * S, cx + sx * (0.33 + k * 0.012) * S, cy - 0.12 * S + k * 0.03 * S); ctx.stroke()


def bokeh(add, t, cx, cy, spread, n=22, seed=1, col=(60, 150, 255), I=0.5):
    r = np.random.default_rng(seed)
    for i in range(n):
        x = cx + (r.random() - 0.5) * spread[0] + math.sin(t * 0.4 + i) * 12
        y = cy + (r.random() - 0.5) * spread[1] + math.cos(t * 0.3 + i * 1.7) * 10
        R = 30 + r.random() * 70
        glow(add, x, y, R, col, I * (0.4 + r.random() * 0.6) * (0.8 + 0.2 * math.sin(t * 1.3 + i)))
