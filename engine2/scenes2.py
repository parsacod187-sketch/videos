"""Szenenbibliothek Engine2: wide / prop / crowd / face / choice + Untertitel, Banner, Titel."""
import json, math, os, numpy as np, cv2, cairocffi as cairo
from lib2 import *
from art import *

FPS = 30
XF = 0.28
LIGHTCOL = {'candle': (1.25, 0.62, 0.26), 'torch': (1.30, 0.70, 0.30), 'fire': (1.35, 0.60, 0.22), 'moon': (0.45, 0.60, 0.95), 'dawn': (0.95, 0.80, 0.58), 'day': (0.9, 0.88, 0.8)}
GLOWCOL = {'candle': (60, 150, 255), 'torch': (70, 160, 255), 'fire': (50, 130, 255), 'moon': (255, 200, 150), 'dawn': (170, 210, 255), 'day': (220, 235, 255)}  # BGR
AMBIENT = {'night': (0.14, 0.18, 0.28), 'dusk': (0.30, 0.26, 0.34), 'dawn': (0.30, 0.32, 0.42), 'day': (0.60, 0.62, 0.68)}
EMO = {'calm': (0.0, 0.0, 0.0), 'worry': (0.7, 0.5, 0.0), 'fear': (1.0, 0.8, 0.9), 'sad': (0.9, 1.0, 0.0), 'angry': (-0.9, 0.9, 0.0), 'awe': (0.45, -0.3, 0.7), 'smile': (0.1, -1.0, 0.0), 'stern': (-0.4, 0.5, 0.0)}
GAZE = {'left': (-1, 0), 'right': (1, 0), 'center': (0, 0.05), 'down': (0, 1), 'up': (0, -1)}
CHARS = {
    'priest': dict(skin=(214, 172, 142), age=0.85, beard=True, wear='hood', cloth=(78, 46, 48), robe=(62, 40, 46), brow=(200, 200, 205), iris=(95, 130, 150)),
    'monk': dict(skin=(220, 178, 148), age=0.45, beard=False, wear='hood', cloth=(70, 54, 40), robe=(60, 46, 34), brow=(70, 50, 40), iris=(100, 90, 70)),
    'elder': dict(skin=(205, 160, 130), age=0.9, beard=True, wear='cap', cloth=(58, 52, 62), robe=(70, 56, 44), hair=(200, 200, 200), brow=(190, 190, 190), iris=(110, 100, 70)),
    'woman': dict(skin=(236, 196, 172), age=0.1, beard=False, wear='coif', cloth=(196, 186, 170), robe=(88, 70, 64), hair=(98, 62, 40), brow=(70, 48, 36), iris=(90, 120, 90)),
    'old_woman': dict(skin=(226, 186, 160), age=0.9, beard=False, wear='coif', cloth=(190, 180, 164), robe=(70, 60, 64), hair=(190, 188, 182), brow=(150, 150, 150), iris=(120, 140, 150)),
    'man': dict(skin=(222, 180, 150), age=0.25, beard=False, wear='none', robe=(70, 56, 44), hair=(70, 48, 34), brow=(60, 44, 36), iris=(100, 90, 70)),
    'farmer': dict(skin=(214, 168, 138), age=0.45, beard=False, wear='cap', cloth=(88, 56, 36), robe=(84, 68, 50), hair=(110, 80, 50), brow=(80, 58, 40), iris=(110, 120, 90)),
    'stranger': dict(skin=(190, 156, 140), age=0.35, beard=True, wear='hood', cloth=(30, 32, 44), robe=(26, 28, 38), brow=(40, 36, 34), iris=(170, 170, 200)),
}
_cache = {}


def cached(key, fn):
    if key not in _cache:
        if len(_cache) > 8: _cache.pop(next(iter(_cache)))
        _cache[key] = fn()
    return _cache[key]


SUN = ('day', 'dawn')   # Tageslicht: kein Feuer, kein Flackern


def scene_time(P):
    """Tageszeit: explizit, sonst passend zum Licht (day/dawn), sonst Nacht. Verhindert Nacht-Hintergrund bei Tageslicht."""
    return P.get('time') or {'day': 'day', 'dawn': 'dawn'}.get(P.get('light'), 'night')


def flick(t, s=0.0):
    return 0.92 + 0.05 * math.sin(t * 17 + s) + 0.035 * math.sin(t * 29 + s * 1.7 + 1) + 0.02 * math.sin(t * 53)


_r = np.random.default_rng(5)
DUST = _r.random((90, 6))


def dust(add, t, cam, mx=1.0):
    for x0, y0, dp, vx, vy, ph in DUST:
        d = 0.4 + dp * 1.2
        X = (x0 * LW - PX + vx * 14 * t * 8 + math.sin(t * 0.7 + ph * 9) * 20) % W
        Y = (y0 * LH - PY - (vy * 0.5 + 0.2) * t * 22) % H
        px, py = cam.pt(X, Y, d)
        b = 0.35 + 0.65 * (0.5 + 0.5 * math.sin(t * 1.5 + ph * 12)); v = int(170 * b * mx)
        cv2.circle(add, (int(px), int(py)), int(math.ceil(1 + dp * 2.6)), (v, int(v * 0.88), int(v * 0.7)), -1, cv2.LINE_AA)


def make_cam(P, D, fx, fy, default='push'):
    kind = P.get('cam', default)
    z = {'push': (1.0, 1.22, (0, 0), (-24, -30)), 'pull': (1.22, 1.0, (-24, -30), (0, 0)), 'still': (1.0, 1.04, (0, 0), (0, 0)),
         'left': (1.04, 1.08, (60, 0), (-60, 0)), 'right': (1.04, 1.08, (-60, 0), (60, 0)), 'slow': (1.0, 1.1, (0, 0), (-16, -10))}[kind]
    return Cam(z[0], z[1], fx, fy, z[2], z[3], D)


def prop_pos(name, size):
    m = PROP_MODE[name]
    return m


# ------------------------------------------------------------------ Szenen
FIRE_Y = {'harbor': 1500, 'fjord': 1500, 'snow': 1480, 'pyramids': 1480, 'railway': 1480, 'mine': 1480}


class Wide:
    def __init__(s, P, D, seed):
        s.P = P; s.D = D; env = P.get('env', 'chapel'); s.time = scene_time(P); s.light = P.get('light', 'candle'); sd = P.get('seed', seed)
        s.bg, s.elights = cached(('env', env, sd, s.time), lambda: env_bg(env, sd, s.time))
        s.cols = cached(('cols',), columns_layer) if env == 'chapel' else None
        s.fg = cached(('fg', env, sd), lambda: fg_layer(env, sd))
        s.rays = cached(('rays',), lambda: rays_layer(540, 430)) if env == 'chapel' and s.time == 'night' else None
        s.env = env; s.obj = P.get('obj', 'candle' if s.light == 'candle' else None)
        ground = FIRE_Y.get(env) if s.light in ('torch', 'fire') and not s.obj else None   # Lagerfeuer auf den Boden, nicht auf Wasser/Gleise
        s.fx, s.fy = P.get('focus', [540, ground or 1120])
        s.cam = make_cam(P, D, s.fx, s.fy)

    def frame(s, t):
        cam = s.cam.at(t); fl = flick(t); k = cam.s(1.0)
        f = np.zeros((H, W, 3), np.uint8); over(f, warp(s.bg, cam, 0.25))
        if s.cols is not None: over(f, warp(s.cols, cam, 0.6))
        lx, ly = cam.pt(s.fx, s.fy - 10, 1.0)
        src = [(lx, ly, 780 * k, LIGHTCOL[s.light], (0.42 if s.light == 'day' else 0.45 if s.light == 'dawn' else 1.35 if s.time == 'night' else 0.55) * (1.0 if s.light in SUN else fl))]
        ek = 0.35 if s.light == 'day' else 0.9 if s.light == 'dawn' else 1.0   # Himmelslicht bei Tag daempfen (sonst weiss ausgefressen)
        for (x, y, R, col, I) in s.elights:
            X, Y = cam.pt(x, y, 0.25); src.append((X, Y, R, col, I * ek * (fl if col[0] > 1 else 1.0)))
        apply_light(f, lightmap(src, AMBIENT[s.time]))
        sf_, c = surf(W, H); c.save(); cam.apply(c, 1.0)
        if s.obj:
            if s.env in ('chapel', 'hall') and PROP_MODE[s.obj] == 'floor':
                c.new_path(); c.rectangle(s.fx - 240, s.fy + 76, 480, 170); c.set_source(lin(0, s.fy + 76, 0, s.fy + 246, [(0, (70, 62, 62)), (1, (18, 16, 18))])); c.fill()
                c.new_path(); c.save(); c.translate(s.fx, s.fy + 76); c.scale(1, 0.14); c.arc(0, 0, 240, 0, 6.3); c.restore()
                c.set_source(rad(s.fx, s.fy + 76, 0, 240, [(0, (255, 200, 140)), (0.4, (150, 110, 80)), (1, (50, 44, 44))])); c.fill()
            m = PROP_MODE[s.obj]; S = 150 if s.obj == 'candle' else 230
            if m == 'floor': PROPS[s.obj](c, s.fx, s.fy + 70, S, t)
            elif m == 'hang': PROPS[s.obj](c, s.fx, s.fy - 420, S * 1.2, t)
            else: PROPS[s.obj](c, s.fx, s.fy - 40, S * 1.2, t)
        elif s.light in ('torch', 'fire'):
            for dx, hh in ((-30, 120), (20, 170), (60, 100)): flame(c, s.fx + dx, s.fy + 60, hh, 38, t, dx * 0.1)
        c.restore(); over(f, toarr(sf_))
        over(f, warp(s.fg, cam, 1.5))
        add = np.zeros((H, W, 3), np.uint8)
        if s.rays is not None: add[:] = cv2.convertScaleAbs(warp(s.rays, cam, 0.5)[..., :3], alpha=0.75 + 0.25 * math.sin(t * 0.9))
        gc = GLOWCOL[s.light]
        if s.light in ('candle', 'torch', 'fire'):
            fx_, fy_ = cam.pt(s.fx, s.fy - 10, 1.0)
            glow(add, fx_, fy_, 300 * k, gc, 0.85 * fl); glow(add, fx_, fy_, 120 * k, (140, 210, 255), 0.9 * fl)
        for (x, y, R, col, I) in s.elights:
            if col[0] > 1:
                X, Y = cam.pt(x, y, 0.25); glow(add, X, Y, 90, (70, 160, 255), 0.35 * (0.9 + 0.1 * math.sin(t * 3 + x)))
        dust(add, t, cam, 0.3 if s.time == 'day' else 1.0)
        return f, add


GROUND = ('well', 'ship', 'longship', 'locomotive')   # gross, stehen auf Boden/Wasser statt auf dem Tisch
ON_WATER = ('ship', 'longship')


class Prop:
    def __init__(s, P, D, seed):
        s.P = P; s.D = D; env = P.get('env', 'chapel'); s.time = scene_time(P); s.light = P.get('light', 'candle'); s.name = P['prop']; sd = P.get('seed', seed)
        bg, _ = cached(('env', env, sd, s.time), lambda: env_bg(env, sd, s.time)); s.bg = cached(('blur', env, sd, s.time, 22), lambda: cv2.GaussianBlur(bg, (0, 0), 22))
        s.mode = PROP_MODE[s.name]; s.cx = P.get('x', 700 if P.get('tally') else 540); s.size = P.get('size', 590 if s.name == 'candle' else 420)
        s.base = {'floor': 1340, 'hang': 0, 'float': 0}[s.mode]; s.cy = P.get('y', 900)
        if s.name in GROUND: s.base = 1480
        s.cam = make_cam(P, D, s.cx, 800, 'slow')

    def frame(s, t):
        cam = s.cam.at(t); fl = flick(t, 2.0); n = s.name
        f = np.zeros((H, W, 3), np.uint8); over(f, warp(s.bg, cam, 0.3))
        # Licht
        if n == 'candle': lpt = (s.cx, s.base - s.size - 110)
        elif s.mode == 'hang': lpt = (s.cx - 330, 520)
        else: lpt = (s.cx - 300, 560)
        lx, ly = cam.pt(lpt[0], lpt[1], 1.0); k = cam.s(1.0)
        apply_light(f, lightmap([(lx, ly, 900 * k, LIGHTCOL[s.light], {'day': 0.50, 'dawn': 0.85}.get(s.light, 1.15 * fl)), (300, 300, 800, (0.25, 0.4, 0.7), 0.10 if s.light == 'day' else 0.35)], AMBIENT[s.time]))
        sf_, c = surf(W, H); c.save(); cam.apply(c, 1.0)
        if s.mode == 'floor' and n not in GROUND:
            c.new_path(); c.rectangle(-100, 1340, W + 200, 700); c.set_source(lin(0, 1340, 0, 1920, [(0, (96, 78, 66)), (1, (22, 18, 18))])); c.fill()
            c.new_path(); c.rectangle(-100, 1336, W + 200, 10); c.set_source_rgba(1, 0.8, 0.5, 0.5); c.fill()
            c.new_path(); c.save(); c.translate(s.cx, 1350); c.scale(1, 0.18); c.arc(0, 0, 520, 0, 6.3); c.restore()
            c.set_source(rad(s.cx, 1350, 0, 520, [(0, (255, 190, 120), 0.55), (1, (255, 150, 80), 0)])); c.fill()
        tally = P_get(s.P, 'tally', 0)
        if tally:
            nn = int(np.clip((t - 0.5) / max(1.0, s.D - 1.5), 0, 1) * tally + 0.001)
            c.set_source_rgba(0.95, 0.92, 0.82, 0.88); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
            for i in range(nn):
                g, kk = divmod(i, 5); gx = 70 + (g % 4) * 165; gy = 330 + (g // 4) * 190
                if kk < 4: x = gx + kk * 28; c.move_to(x, gy); c.line_to(x + 2, gy + 120); c.stroke()
                else: c.move_to(gx - 16, gy + 96); c.line_to(gx + 116, gy + 22); c.stroke()
        if n in ON_WATER:
            c.new_path(); c.rectangle(-100, 1380, W + 200, 700); c.set_source(lin(0, 1380, 0, 1920, [(0, (30, 52, 86)), (1, (6, 12, 24))])); c.fill()
        if n == 'candle': PROPS[n](c, s.cx, s.base, s.size, t, 2.0)
        elif s.mode == 'hang': PROPS[n](c, s.cx, 380, s.size * 1.35, t)
        elif s.mode == 'float': PROPS[n](c, s.cx, s.cy, s.size * 1.9, t)
        else: PROPS[n](c, s.cx, s.base, s.size * (1.0 if n not in GROUND else 1.5), t)
        c.restore(); over(f, toarr(sf_))
        add = np.zeros((H, W, 3), np.uint8)
        if n == 'candle':
            fx_, fy_ = cam.pt(s.cx, s.base - s.size - 110, 1.0)
            glow(add, fx_, fy_, 520 * k, (60, 140, 255), 0.55 * fl); glow(add, fx_, fy_, 200 * k, (120, 200, 255), 0.85 * fl)
        bokeh(add, t, s.cx + 60, 560, (900, 700), 16, 3, GLOWCOL[s.light], 0.35)
        dust(add, t, cam, 1.2)
        return f, add


def P_get(P, k, d): return P.get(k, d)


class Crowd:
    def __init__(s, P, D, seed):
        s.P = P; s.D = D; env = P.get('env', 'chapel'); s.time = scene_time(P); s.light = P.get('light', 'candle'); sd = P.get('seed', seed)
        bg, _ = cached(('env', env, sd, s.time), lambda: env_bg(env, sd, s.time)); s.bg = cached(('blur', env, sd, s.time, 9), lambda: cv2.GaussianBlur(bg, (0, 0), 9))
        s.cam = make_cam(P, D, 540, 1100, 'left'); dens = P.get('density', 1.0); s.rows = []
        for d, n, Hh, base, kn, sh in ((0.85, 8, 440, 1450, 0.6, 14), (1.15, 5, 700, 1690, 0.3, 8), (1.7, 3, 1050, 2040, 0.0, 0)):
            n = max(2, int(n * dens)); rr = np.random.default_rng(int(d * 10) + sd)
            xs = np.linspace(-60, 1140, n) + (rr.random(n) - 0.5) * 60; s.rows.append((d, xs, Hh, base, kn, sh))

    def frame(s, t):
        cam = s.cam.at(t); fl = flick(t, 4.0)
        f = np.zeros((H, W, 3), np.uint8); over(f, warp(s.bg, cam, 0.3))
        cx, cy = cam.pt(540, 1080, 0.9)
        fire = s.light not in SUN; sky_ = {'day': 0.10, 'dawn': 0.25}.get(s.light, 0.6)
        apply_light(f, lightmap([(cx, cy, 820, LIGHTCOL[s.light], 1.3 * fl if fire else 0.45), (540, 420, 1000, (0.30, 0.46, 0.80), sky_)], (0.16, 0.21, 0.32) if s.time == 'night' else AMBIENT[s.time]))
        sf_, c = surf(W, H)
        c.save(); cam.apply(c, 0.9)
        if s.light == 'candle':
            c.new_path(); c.rectangle(380, 1126, 320, 120); c.set_source(lin(0, 1126, 0, 1246, [(0, (60, 52, 52)), (1, (14, 12, 14))])); c.fill(); candle(c, 540, 1122, 28, 120, t, 50, 4.0)
        elif fire:
            for dx, hh in ((-40, 140), (10, 200), (60, 120)): flame(c, 540 + dx, 1120, hh, 42, t, dx * 0.1)
        c.restore()
        for (d, xs, Hh, base, kn, sh) in s.rows:
            c.save(); cam.apply(c, d)
            for i, x in enumerate(xs): figure(c, x, base, Hh, lit=1 if x < 540 else -1, sway=math.sin(t * 1.3 + i * 1.7), kneel=kn if i % 2 else 0, shade=sh + (0 if fire else 34 if s.light == 'day' else 16), rim=1.0 if fire else 0.12)
            c.restore()
        over(f, toarr(sf_))
        add = np.zeros((H, W, 3), np.uint8); fx, fy = cam.pt(540, 1100, 0.9); k = cam.s(0.9)
        if fire: glow(add, fx, fy, 320 * k, GLOWCOL[s.light], 0.8 * fl); glow(add, fx, fy, 110 * k, (140, 210, 255), 0.9 * fl)
        dust(add, t, cam)
        return f, add


class Face:
    def __init__(s, P, D, seed):
        s.P = P; s.D = D; ch = dict(CHARS[P.get('char', 'man')]); s.light = P.get('light', 'candle'); s.time = scene_time(P)
        s.side = P.get('side', 'right' if s.light != 'dawn' else 'left'); ch['light'] = 1 if s.side == 'right' else -1
        if 'age' in P and not isinstance(P['age'], list): ch['age'] = P['age']
        s.ch = ch; env = P.get('env', 'chapel'); sd = P.get('seed', seed)
        bg, _ = cached(('env', env, sd, s.time), lambda: env_bg(env, sd, s.time)); s.bg = cached(('blur', env, sd, s.time, 26), lambda: cv2.GaussianBlur(bg, (0, 0), 26))
        s.cam = Cam(1.0, 1.15, 540, 880, (0, 0), (0, -16), D)
        s.emo = EMO[P.get('emotion', 'calm')]; g = P.get('gaze', 'center'); s.g = [GAZE[x] for x in (g if isinstance(g, list) else [g, g])]
        s.agev = P.get('age') if isinstance(P.get('age'), list) else None
        if s.light == 'dawn' or s.light == 'day': s.ls = (-200 if s.side == 'left' else 1280, 760, 900, LIGHTCOL[s.light], 0.60 if s.light == 'day' else 1.0)
        else: s.ls = (1180 if s.side == 'right' else -100, 860, 820, LIGHTCOL[s.light], 1.2)
        s.amb = AMBIENT[s.time] if s.time != 'night' else (0.20, 0.25, 0.36)

    def params(s, t):
        D = s.D; u = min(max((t - 0.15 * D) / (0.35 * D), 0), 1); u = u * u * (3 - 2 * u)
        g0, g1 = s.g; gz = (g0[0] + (g1[0] - g0[0]) * u, g0[1] + (g1[1] - g0[1]) * u)
        e = min(1, t / 1.0); w, m, wd = s.emo
        blink = 1.0 if abs((t % 3.3) - 2.7) < 0.07 else 0.0
        p = dict(gaze=gz, worry=w * e, mouth=m * e, wide=wd * e, blink=blink)
        if s.agev: a = min(max((t - 0.12 * D) / (0.7 * D), 0), 1); a = a * a * (3 - 2 * a); p['age'] = s.agev[0] + (s.agev[1] - s.agev[0]) * a
        return p

    def frame(s, t):
        cam = s.cam.at(t); fl = flick(t, 6.0)
        f = np.zeros((H, W, 3), np.uint8); over(f, warp(s.bg, cam, 0.3))
        sf_, c = surf(W, H); c.save(); cam.apply(c, 1.0)
        p = dict(s.ch); p.update(s.params(t)); face(c, 540, 880, 980, p); c.restore(); over(f, toarr(sf_))
        lx, ly = cam.pt(s.ls[0], s.ls[1], 1.0)
        apply_light(f, lightmap([(lx, ly, s.ls[2], s.ls[3], s.ls[4] * fl), (200 if s.side == 'right' else 900, 300, 900, (0.25, 0.42, 0.75), 0.30)], s.amb))
        add = np.zeros((H, W, 3), np.uint8)
        bokeh(add, t, 800 if s.side == 'right' else 300, 700, (700, 900), 18, 9, GLOWCOL[s.light], 0.30)
        dust(add, t, cam)
        return f, add


def wrap_text(c, text, maxw):
    lines = [[]]; wid = 0; sp = c.text_extents(' ')[4]
    for w_ in text.split():
        ww = c.text_extents(w_)[4]
        if wid + ww > maxw and lines[-1]: lines.append([]); wid = 0
        lines[-1].append(w_); wid += ww + sp
    return [' '.join(l) for l in lines]


class Choice:
    def __init__(s, P, D, seed):
        s.P = P; s.D = D; env = P.get('env', 'chapel'); sd = P.get('seed', seed); s.time = P.get('time', 'night')
        bg, _ = cached(('env', env, sd, s.time), lambda: env_bg(env, sd, s.time)); s.bg = cached(('blur', env, sd, s.time, 14), lambda: cv2.GaussianBlur(bg, (0, 0), 14))
        s.cam = Cam(1.0, 1.05, 540, 900, (0, 0), (0, 0), D)

    def frame(s, t):
        cam = s.cam.at(t); P = s.P
        f = np.zeros((H, W, 3), np.uint8); over(f, warp(s.bg, cam, 0.3)); apply_light(f, lightmap([(540, 900, 1000, (0.9, 0.5, 0.3), 0.5)], (0.12, 0.16, 0.26)))
        sf_, c = surf(W, H)
        setfont(c, 92); q = wrap_text(c, P.get('question', 'WHAT WOULD YOU DO?').upper(), 940)
        u = min(t / 0.3, 1); sc = 0.8 + 0.2 * (1 - (1 - u) ** 3)
        for i, ln in enumerate(q):
            tw = c.text_extents(ln)[4]; c.save(); c.translate(540, 470 + i * 112); c.scale(sc, sc); c.new_path(); c.move_to(-tw / 2, 0); c.text_path(ln)
            c.set_source_rgba(0, 0, 0, 0.85); c.set_line_width(14); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgba(1, 0.69, 0.16, 1); c.fill(); c.restore()
        for i, (key, col) in enumerate((('a', (235, 90, 70)), ('b', (70, 190, 235)))):
            tt = min(max((t - 0.4 - i * 0.25) / 0.35, 0), 1); e = 1 - (1 - tt) ** 3
            if e <= 0: continue
            x = 60 + i * 510; y = 800; w_, h_ = 450, 420; yy = y + (1 - e) * 60
            c.save(); c.new_path(); r_ = 36
            c.arc(x + r_, yy + r_, r_, math.pi, 1.5 * math.pi); c.arc(x + w_ - r_, yy + r_, r_, 1.5 * math.pi, 2 * math.pi); c.arc(x + w_ - r_, yy + h_ - r_, r_, 0, 0.5 * math.pi); c.arc(x + r_, yy + h_ - r_, r_, 0.5 * math.pi, math.pi); c.close_path()
            pulse = 0.5 + 0.5 * math.sin(t * 3 + i * 2)
            c.set_source_rgba(0.04, 0.05, 0.09, 0.72 * e); c.fill_preserve(); c.set_source_rgba(col[0] / 255, col[1] / 255, col[2] / 255, e * (0.7 + 0.3 * pulse)); c.set_line_width(8); c.stroke()
            ti, su = P[key][0].upper(), P[key][1]
            setfont(c, 84); sw_ = c.text_extents(ti)[4]
            if sw_ > w_ - 40: setfont(c, 84 * (w_ - 40) / sw_); sw_ = c.text_extents(ti)[4]
            c.set_source_rgba(1, 1, 1, e); c.move_to(x + w_ / 2 - sw_ / 2, yy + 200); c.show_text(ti)
            setfont(c, 40, cairo.FONT_WEIGHT_NORMAL)
            for j, ln in enumerate(wrap_text(c, su, w_ - 60)[:3]):
                lw = c.text_extents(ln)[4]; c.set_source_rgba(0.85, 0.88, 0.95, e); c.move_to(x + w_ / 2 - lw / 2, yy + 275 + j * 52); c.show_text(ln)
            c.restore()
        tt = min(max((t - 1.2) / 0.3, 0), 1)
        if tt > 0:
            setfont(c, 50); tx = 'COMMENT BELOW'; tw = c.text_extents(tx)[4]; c.new_path(); c.rectangle(540 - tw / 2 - 40, 1330, tw + 80, 96)
            c.set_source_rgba(0.75, 0.16, 0.24, tt); c.fill(); c.set_source_rgba(1, 1, 1, tt); c.move_to(540 - tw / 2, 1395); c.show_text(tx)
        over(f, toarr(sf_))
        add = np.zeros((H, W, 3), np.uint8); bokeh(add, t, 540, 700, (900, 1000), 14, 5, (60, 150, 255), 0.25); dust(add, t, cam)
        return f, add


KINDS = {'wide': Wide, 'prop': Prop, 'crowd': Crowd, 'face': Face, 'choice': Choice}

# ------------------------------------------------------------------ Text / Overlay
_scr = cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10); _sc = cairo.Context(_scr)


def setfont(c, size, weight=cairo.FONT_WEIGHT_BOLD):
    c.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, weight); c.set_font_size(size)


HI = (255, 176, 40)


def layout_caption(line, keys, st, en):
    setfont(_sc, 74); words = line.split(); lines = [[]]; wid = 0; maxw = 950; sp = _sc.text_extents(' ')[4]
    for w_ in words:
        ww = _sc.text_extents(w_)[4]
        if wid + ww > maxw and lines[-1]: lines.append([]); wid = 0
        lines[-1].append((w_, ww)); wid += ww + sp
    wts = np.array([len(w_) + 2.0 + (2.5 if w_[-1] in ',.?!' else 0) for w_ in words]); cum = np.concatenate([[0], np.cumsum(wts)]); cum /= cum[-1]
    times = [st + (en - st) * 0.96 * cum[k] - 0.04 for k in range(len(words))]
    out = []; k = 0; y = 0; keyset = {x.lower() for x in keys}
    for ln in lines:
        tot = sum(w for _, w in ln) + sp * (len(ln) - 1); x = (W - tot) / 2
        for w_, ww in ln:
            out.append(dict(w=w_, x=x, y=y, ww=ww, t=times[k], hi=w_.strip('.,?!:;"').lower() in keyset)); x += ww + sp; k += 1
        y += 92
    return out


def draw_caption(frame, caps, t):
    s, c = surf(W, H); setfont(c, 74); y0 = 1330 - 46 * (caps[-1]['y'] / 92)
    for wd in caps:
        dt = t - wd['t']
        if dt < 0: continue
        u = min(dt / 0.16, 1); sc = 0.7 + 0.3 * (1 - (1 - u) ** 3) + 0.08 * math.sin(u * math.pi); al = min(1, dt / 0.08)
        c.save(); c.translate(wd['x'] + wd['ww'] / 2, y0 + wd['y']); c.scale(sc, sc); c.translate(-wd['ww'] / 2, 0)
        c.move_to(0, 0); c.text_path(wd['w']); c.set_source_rgba(0, 0, 0, 0.9 * al); c.set_line_width(14); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
        col = HI if wd['hi'] else (255, 255, 255); c.set_source_rgba(col[0] / 255, col[1] / 255, col[2] / 255, al); c.fill(); c.restore()
    over(frame, toarr(s))


def pill(frame, text, cx, cy, t0, t, fg=(255, 255, 255), bg=(190, 40, 60), size=54, sub=None):
    dt = t - t0
    if dt < 0: return
    u = min(dt / 0.25, 1); sc = 0.6 + 0.4 * (1 - (1 - u) ** 3) + 0.06 * math.sin(u * math.pi)
    s, c = surf(W, H); setfont(c, size)
    tw = c.text_extents(text)[4]
    if tw > W - 160: size = size * (W - 160) / tw; setfont(c, size); tw = c.text_extents(text)[4]
    ph = size * 1.55; pw = tw + size * 1.2; c.translate(cx, cy); c.scale(sc, sc); r_ = ph * 0.28
    c.new_path(); c.arc(-pw / 2 + r_, -ph / 2 + r_, r_, math.pi, 1.5 * math.pi); c.arc(pw / 2 - r_, -ph / 2 + r_, r_, 1.5 * math.pi, 2 * math.pi)
    c.arc(pw / 2 - r_, ph / 2 - r_, r_, 0, 0.5 * math.pi); c.arc(-pw / 2 + r_, ph / 2 - r_, r_, 0.5 * math.pi, math.pi); c.close_path()
    c.set_source_rgba(0, 0, 0, 0.4); c.save(); c.translate(0, 8); c.fill_preserve(); c.restore()
    c.set_source_rgb(*(v / 255 for v in bg)); c.fill(); c.set_source_rgb(*(v / 255 for v in fg)); c.move_to(-tw / 2, size * 0.36); c.show_text(text)
    if sub:
        setfont(c, size * 0.52); sw = c.text_extents(sub)[4]; c.new_path(); c.rectangle(-sw / 2 - 18, ph / 2 + 10, sw + 36, size * 0.95); c.set_source_rgba(1, 1, 1, 0.94); c.fill()
        c.set_source_rgb(0.05, 0.05, 0.05); c.move_to(-sw / 2, ph / 2 + 10 + size * 0.68); c.show_text(sub)
    over(frame, toarr(s))


BANNER_COL = {'blue': (30, 120, 220), 'red': (190, 40, 60), 'amber': (200, 120, 20), 'green': (40, 140, 90), 'purple': (120, 60, 160)}


class Movie:
    """Zeitleiste + Shots; render_at(T) liefert fertiges Einzelbild."""

    def __init__(s, story, tl):
        s.story = story; s.tl = tl; s.total = tl['total']; s.starts = tl['starts']; s.ends = tl['ends']
        s.spans = []; s.beat_spans = []
        n = len(s.starts)
        for i in range(n):
            cuts = tl.get('cuts'); P = tl.get('beat') if cuts else None
            a = 0.0 if i == 0 else (cuts[i] if cuts else s.starts[i] - 0.55); b = s.total if i == n - 1 else (cuts[i + 1] if cuts else s.starts[i + 1] - 0.55)
            s.beat_spans.append((a, b)); shots = story['beats'][i]['shots']; ws = [x.get('w', 1.0) for x in shots]; tot = sum(ws); acc = 0; prev = a
            for j, (sh, w) in enumerate(zip(shots, ws)):
                acc += w; sb = b if j == len(shots) - 1 else a + (b - a) * acc / tot
                if P and j < len(shots) - 1: sb = round(sb / P) * P   # Schnitte auf den Beat
                s.spans.append((prev, sb, i, sh)); prev = sb
        s.objs = {}
        s.caps = [layout_caption(story['beats'][i]['line'], story['beats'][i].get('keys', []), s.starts[i], s.ends[i]) for i in range(n)]
        s.seed = story.get('seed', 3)

    def shot(s, idx):
        if idx not in s.objs:
            for k in [k for k in s.objs if k < idx - 1]: del s.objs[k]
            a, b, bi, P = s.spans[idx]; s.objs[idx] = KINDS[P['type']](P, b - a, s.seed + idx * 7 % 11)
        return s.objs[idx]

    def idx_at(s, T):
        idx = 0
        for i, (a, b, bi, P) in enumerate(s.spans):
            if a <= T < b: idx = i
        return idx

    def pulse(s, img, T):
        fx = s.tl.get('fx')
        if not fx: return img
        P = fx['P']; ph = (T / P) % 1.0; bi_ = int(T / P); z = 0.0; fl = 0.0; dy = 0.0
        down = 1.0 if bi_ % 4 == 0 else 0.45
        en = (fx['energy'][bi_] if bi_ < len(fx['energy']) else 0.0) * 1.0
        z += (0.016 + 0.020 * en) * down * math.exp(-ph * 6.0)              # deutlicher Bounce auf jedem Beat
        dy = -(10 + 16 * en) * down * math.exp(-ph * 7.0)
        for hb, nm, lead in fx['hits']:
            d = T - hb
            if -lead <= d < 0:   # Aufbau: Bild zieht sich langsam zusammen, Helligkeit steigt
                u = (d + lead) / lead; z += 0.05 * u * u; fl += 0.12 * u * u; dy += math.sin(u * 40) * 5 * u
            elif 0 <= d < 1.2:   # Drop: Zoom-Schlag + Lichtblitz
                big = 1.0 if nm in ('turn', 'climax') else 0.7
                z += 0.09 * big * math.exp(-d * 4.0); fl += 0.6 * big * math.exp(-d * 7.0); dy += -40 * big * math.exp(-d * 6.0)
        if z > 1e-4 or abs(dy) > 0.5:
            h, w = img.shape[:2]; M = cv2.getRotationMatrix2D((w / 2, h * 0.45), 0, 1 + z); M[1, 2] += dy
            img = cv2.warpAffine(img, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        if fl > 0.01: img = cv2.addWeighted(img, 1.0, np.full_like(img, (235, 235, 255)), min(fl, 0.6), 0)
        return img

    def render(s, T, k):
        idx = s.idx_at(T); a, b, bi, P = s.spans[idx]
        f, add = s.shot(idx).frame(T - a)
        if idx + 1 < len(s.spans) and T > b - XF:
            u = (T - (b - XF)) / XF; u = u * u * (3 - 2 * u)
            f2, add2 = s.shot(idx + 1).frame((T - (b - XF)) * 0.5)
            f = cv2.addWeighted(f, 1 - u, f2, u, 0); add = cv2.addWeighted(add, 1 - u, add2, u, 0)
        img = post(f, add, k); st = s.story
        img = s.pulse(img, T)
        if T < 5.2:
            fade = 1.0 if T < 4.6 else max(0, (5.2 - T) / 0.6); tmp = img.copy()
            pill(tmp, st.get('pill', st['title'].split('(')[0].replace('#shorts', '').strip()).upper(), 540, 250, 0.5, T, size=50, sub=st.get('pill_sub', 'a medieval legend (fiction)'))
            img = cv2.addWeighted(img, 1 - fade, tmp, fade, 0)
        beat = st['beats'][bi]
        if beat.get('banner') and T > s.beat_spans[bi][0] + 0.7 and T < s.beat_spans[bi][1] - 0.2 and T > 5.2:
            pill(img, beat['banner'].upper(), 540, 250, s.beat_spans[bi][0] + 0.7, T, bg=BANNER_COL.get(beat.get('banner_color', 'blue'), BANNER_COL['blue']), size=50)
        for i in range(len(s.starts)):
            a0 = s.starts[i] - 0.1; b0 = s.starts[i + 1] - 0.1 if i + 1 < len(s.starts) else s.total
            if a0 <= T < b0 and st['beats'][i]['shots'][0]['type'] != 'choice': draw_caption(img, s.caps[i], T)
        return img
