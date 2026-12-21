"""Umgebungen, Gegenstaende und Vordergruende fuer Engine2. Alles original mit cairo gezeichnet."""
import math, numpy as np, cv2, cairocffi as cairo
from lib2 import *

# ------------------------------------------------------------------ Hilfen
SKY = {  # (oben, mitte, unten)
    'night': ((8, 12, 26), (20, 26, 48), (34, 40, 66)),
    'dusk': ((30, 32, 62), (84, 66, 98), (160, 116, 118)),
    'dawn': ((44, 56, 96), (150, 130, 150), (240, 180, 130)),
    'day': ((90, 140, 200), (150, 190, 225), (215, 225, 230)),
}


def stone_wall(c, y0, y1, r, base=(62, 68, 84)):
    y = y0 - 20; row = 0
    while y < y1:
        hgt = 96 + int(r.integers(-8, 10)); x = -60 - (row % 2) * 120
        while x < W + 60:
            wd = 190 + int(r.integers(-30, 60)); v = int(r.integers(-10, 12))
            c.rectangle(x + 3, y + 3, wd - 6, hgt - 6)
            c.set_source(lin(x, y, x, y + hgt, [(0, (base[0] + v, base[1] + v, base[2] + v)), (1, (base[0] - 18 + v, base[1] - 20 + v, base[2] - 22 + v))])); c.fill()
            x += wd
        y += hgt; row += 1
    c.set_source_rgba(0.04, 0.05, 0.08, 0.9); c.set_line_width(5)
    y = y0
    while y < y1:
        c.move_to(-50, y); c.line_to(W + 50, y); c.stroke(); y += 100


def sky(c, time, y1=1500):
    t, m, b = SKY.get(time, SKY['night'])
    c.set_source(lin(0, 0, 0, y1, [(0, t), (0.55, m), (1, b)])); c.paint()


def moon(c, x, y, R, time):
    col = (235, 240, 255) if time in ('night', 'dawn') else (255, 225, 170)
    c.new_path(); c.arc(x, y, R * 5, 0, 6.3); c.set_source(rad(x, y, R, R * 5, [(0, col, 0.45), (1, col, 0)])); c.fill()
    c.new_path(); c.arc(x, y, R, 0, 6.3); c.set_source_rgb(*(v / 255 for v in col)); c.fill()


def fog(c, y, hgt, al=0.28, col=(120, 140, 180)):
    c.new_path(); c.rectangle(-80, y - hgt, W + 160, hgt * 2)
    c.set_source(lin(0, y - hgt, 0, y + hgt, [(0, col, 0), (0.5, col, al), (1, col, 0)])); c.fill()


def house(c, x, base, w, h, col, lit, r, roof=(40, 30, 34), beams=True):
    c.new_path(); c.rectangle(x, base - h, w, h); c.set_source(lin(0, base - h, 0, base, [(0, col), (1, tuple(int(v * 0.7) for v in col))])); c.fill()
    # Dach
    c.new_path(); c.move_to(x - w * 0.08, base - h); c.line_to(x + w / 2, base - h - w * 0.55); c.line_to(x + w * 1.08, base - h); c.close_path()
    c.set_source(lin(0, base - h - w * 0.55, 0, base - h, [(0, tuple(int(v * 1.3) for v in roof)), (1, roof)])); c.fill()
    if beams:
        c.set_source_rgba(0.1, 0.07, 0.06, 0.9); c.set_line_width(max(3, w * 0.025))
        c.move_to(x, base - h * 0.5); c.line_to(x + w, base - h * 0.5); c.stroke()
        c.move_to(x + w * 0.5, base - h); c.line_to(x + w * 0.5, base); c.stroke()
        c.move_to(x, base - h); c.line_to(x + w * 0.5, base - h * 0.5); c.stroke(); c.move_to(x + w, base - h); c.line_to(x + w * 0.5, base - h * 0.5); c.stroke()
    wins = []
    for k in range(2):
        for j in range(2):
            wx = x + w * (0.14 + 0.5 * k); wy = base - h * (0.88 - 0.42 * j); ww = w * 0.22; wh = h * 0.18
            on = r.random() < lit
            c.new_path(); c.rectangle(wx, wy, ww, wh)
            c.set_source(lin(0, wy, 0, wy + wh, [(0, (255, 205, 110) if on else (20, 24, 36)), (1, (255, 150, 60) if on else (14, 16, 26))])); c.fill()
            if on: wins.append((wx + ww / 2, wy + wh / 2))
    return wins


def street_bg(seed=3, time='night'):
    r = np.random.default_rng(seed); s, c = surf(); c.translate(PX, PY)
    sky(c, time, 1300); moon(c, 780, 330, 62, time)
    # Huegel
    c.new_path(); c.move_to(-80, 1100)
    for k in range(0, 14):
        c.line_to(-80 + k * 100, 1020 - 40 * math.sin(k * 0.9 + seed) - 20 * math.sin(k * 2.1))
    c.line_to(W + 80, 1300); c.line_to(-80, 1300); c.close_path(); c.set_source_rgb(0.05, 0.07, 0.12); c.fill()
    lights = []
    base_col = (26, 30, 46) if time == 'night' else (60, 52, 62)
    # ferne Haeuser
    x = 120
    while x < 960:
        w = 150 + int(r.integers(0, 60)); h = 170 + int(r.integers(0, 90))
        lights += house(c, x, 1180, w, h, base_col, 0.45, r); x += w + 20
    fog(c, 1180, 160, 0.34, (110, 130, 170))
    # nahe Haeuser links/rechts
    lights += house(c, -140, 1500, 470, 760, tuple(int(v * 0.85) for v in base_col), 0.6, r)
    lights += house(c, 770, 1520, 470, 700, tuple(int(v * 0.85) for v in base_col), 0.6, r)
    # Strasse
    c.new_path(); c.move_to(300, 1180); c.line_to(780, 1180); c.line_to(W + 200, H + 140); c.line_to(-200, H + 140); c.close_path()
    c.set_source(lin(0, 1180, 0, H, [(0, (64, 68, 84)), (1, (20, 20, 26))])); c.fill()
    for k in range(260):
        yy = 1190 + (r.random() ** 1.7) * 730; sc = (yy - 1150) / 760
        xx = 540 + (r.random() - 0.5) * (480 + 1500 * sc)
        c.save(); c.translate(xx, yy); c.scale(1, 0.45); c.arc(0, 0, 8 + 44 * sc * r.random() + 4, 0, 6.3); c.restore()
        c.set_source_rgba(0.05, 0.06, 0.09, 0.5); c.fill()
    fog(c, 1190, 110, 0.35, (120, 140, 180))
    return toarr(s), [(x_, y_, 240, (1.15, 0.7, 0.3), 0.55) for x_, y_ in lights[:8]] + [(780, 330, 1100, (0.35, 0.5, 0.85), 0.45)]


def pine(c, x, base, h, col):
    w = h * 0.34
    for k in range(5):
        y0 = base - h * (0.12 + 0.17 * k); wk = w * (1 - k * 0.17)
        c.new_path(); c.move_to(x - wk, y0); c.line_to(x, y0 - h * 0.30); c.line_to(x + wk, y0); c.close_path()
        c.set_source_rgb(*(v / 255 for v in col)); c.fill()
    c.new_path(); c.rectangle(x - h * 0.02, base - h * 0.14, h * 0.04, h * 0.14); c.fill()


def forest_bg(seed=3, time='night'):
    r = np.random.default_rng(seed); s, c = surf(); c.translate(PX, PY)
    sky(c, time, 1200); moon(c, 760 if seed % 2 else 320, 360, 70, time)
    layers = [(1060, 560, (30, 44, 70), 9, 0.0), (1180, 760, (18, 30, 50), 7, 0.30), (1320, 1050, (10, 18, 32), 5, 0.38)]
    for base, hh, col, n, fg in layers:
        for k in range(n + 3):
            x = -100 + k * (W + 200) / n + r.integers(-60, 60); pine(c, x, base + r.integers(-20, 30), hh * (0.8 + 0.4 * r.random()), col)
        fog(c, base - 20, 190, 0.20, (90, 110, 150))
    # Weg
    c.new_path(); c.move_to(470, 1300); c.line_to(610, 1300); c.line_to(W + 300, H + 140); c.line_to(-300, H + 140); c.close_path()
    c.set_source(lin(0, 1300, 0, H, [(0, (70, 76, 90)), (1, (16, 18, 22))])); c.fill()
    c.new_path(); c.rectangle(-100, 1500, W + 200, H); c.set_source_rgba(0.02, 0.03, 0.05, 0.0); c.fill()
    fog(c, 1340, 120, 0.14, (110, 130, 170))
    return toarr(s), [(780 if seed % 2 else 320, 360, 1200, (0.42, 0.56, 0.85), 0.65)]


def hall_bg(seed=3, time='night'):
    r = np.random.default_rng(seed); s, c = surf(); c.translate(PX, PY)
    c.set_source(lin(0, 0, 0, H, [(0, (12, 14, 22)), (0.7, (26, 24, 28)), (1, (10, 9, 10))])); c.paint()
    stone_wall(c, 0, 1400, r, (70, 62, 66))
    # Balken
    for yy in (120, 250):
        c.new_path(); c.rectangle(-80, yy, W + 160, 60); c.set_source(lin(0, yy, 0, yy + 60, [(0, (56, 38, 28)), (1, (28, 18, 14))])); c.fill()
    # Banner
    for bx, col in ((200, (120, 28, 36)), (540, (36, 58, 110)), (880, (120, 28, 36))):
        c.new_path(); c.move_to(bx - 90, 310); c.line_to(bx + 90, 310); c.line_to(bx + 90, 860); c.line_to(bx, 800); c.line_to(bx - 90, 860); c.close_path()
        c.set_source(lin(0, 310, 0, 860, [(0, tuple(int(v * 1.2) for v in col)), (1, tuple(int(v * 0.7) for v in col))])); c.fill()
        c.new_path(); c.arc(bx, 560, 48, 0, 6.3); c.set_source_rgba(0.9, 0.75, 0.3, 0.8); c.set_line_width(8); c.stroke()
    # Fackelhalter
    lights = []
    for tx in (70, 1010):
        c.new_path(); c.rectangle(tx - 10, 720, 20, 90); c.set_source_rgb(0.08, 0.07, 0.07); c.fill()
        c.new_path(); c.arc(tx, 715, 30, 0, math.pi); c.set_source_rgb(0.1, 0.09, 0.09); c.fill(); lights.append((tx, 650, 760, (1.3, 0.68, 0.28), 0.95))
    # Boden + Tisch
    c.new_path(); c.rectangle(-80, 1400, W + 160, 700); c.set_source(lin(0, 1400, 0, H + 100, [(0, (40, 30, 26)), (1, (10, 8, 8))])); c.fill()
    c.set_source_rgba(0.02, 0.02, 0.02, 0.8); c.set_line_width(4)
    for k in range(-6, 7): c.move_to(540 + k * 80, 1400); c.line_to(540 + k * 380, H + 100); c.stroke()
    c.new_path(); c.move_to(120, 1490); c.line_to(960, 1490); c.line_to(1100, 1700); c.line_to(-20, 1700); c.close_path()
    c.set_source(lin(0, 1490, 0, 1700, [(0, (88, 58, 40)), (1, (34, 22, 16))])); c.fill()
    return toarr(s), lights


ENVS = {'chapel': lambda seed, time: (chapel_bg(seed), [(540, 450, 1000, (0.30, 0.46, 0.80), 0.6)]),
        'street': street_bg, 'forest': forest_bg, 'hall': hall_bg}


def env_bg(env, seed=3, time='night'):
    f = ENVS.get(env, ENVS['chapel'])
    return f(seed, time) if env != 'chapel' else f(seed, time)


# ------------------------------------------------------------------ Vordergrund
def fg_layer(env, seed=3):
    r = np.random.default_rng(seed + 50); s, c = surf(); c.translate(PX, PY)
    if env in ('chapel', 'hall', 'castle'):
        c.set_source_rgb(0.01, 0.012, 0.018)
        c.new_path(); c.move_to(-120, H + 120); c.line_to(-120, 1700); c.line_to(400, 1690); c.line_to(400, H + 120); c.close_path(); c.fill()
        c.new_path(); c.move_to(680, H + 120); c.line_to(680, 1730); c.line_to(1240, 1760); c.line_to(1240, H + 120); c.close_path(); c.fill()
        c.new_path(); c.rectangle(-100, 1850, W + 200, 300); c.fill()
    else:
        c.set_source_rgb(0.012, 0.016, 0.022)
        c.new_path(); c.move_to(-100, H + 120); c.line_to(-100, 1760)
        for k in range(0, 13): c.line_to(-100 + k * 100, 1760 - 70 * abs(math.sin(k * 1.7 + seed)) - 20 * r.random())
        c.line_to(W + 100, 1760); c.line_to(W + 100, H + 120); c.close_path(); c.fill()
        for k in range(14):
            x = r.random() * W; hh = 90 + r.random() * 160
            c.new_path(); c.move_to(x, 1800)
            c.curve_to(x - 20, 1800 - hh * 0.5, x + 10, 1800 - hh * 0.8, x + 25 * (r.random() - 0.5), 1800 - hh); c.set_line_width(5); c.stroke()
    return toarr(s)


# ------------------------------------------------------------------ Gegenstaende
def prop_candle(c, cx, base, S, t, seed=0.0):
    return candle(c, cx, base, S * 0.30, S, t, S * 0.42, seed)


def prop_bell(c, cx, top, S, t, seed=0.0):
    c.new_path(); c.rectangle(cx - S * 0.9, top - 70, S * 1.8, 70); c.set_source(lin(0, top - 70, 0, top, [(0, (80, 54, 36)), (1, (36, 24, 16))])); c.fill()
    ang = 0.13 * math.sin(t * 2.4 + seed) + 0.04 * math.sin(t * 5.1)
    c.save(); c.translate(cx, top); c.rotate(ang)
    c.new_path(); c.rectangle(-8, 0, 16, S * 0.2); c.set_source_rgb(0.28, 0.2, 0.12); c.fill()
    y0 = S * 0.2; hh = S * 0.95; ww = S * 0.62
    c.new_path(); c.move_to(-ww * 0.30, y0)
    c.curve_to(-ww * 0.34, y0 + hh * 0.5, -ww * 0.55, y0 + hh * 0.62, -ww, y0 + hh)
    c.curve_to(-ww * 0.5, y0 + hh * 1.07, ww * 0.5, y0 + hh * 1.07, ww, y0 + hh)
    c.curve_to(ww * 0.55, y0 + hh * 0.62, ww * 0.34, y0 + hh * 0.5, ww * 0.30, y0); c.close_path()
    c.set_source(lin(-ww, 0, ww, 0, [(0, (70, 44, 22)), (0.3, (230, 176, 84)), (0.55, (150, 100, 44)), (1, (56, 34, 18))])); c.fill()
    c.new_path(); c.save(); c.translate(0, y0 + hh); c.scale(1, 0.12); c.arc(0, 0, ww, 0, 6.3); c.restore(); c.set_source_rgb(0.1, 0.06, 0.03); c.fill()
    c.new_path(); c.arc(0, y0 + hh + 6, S * 0.07, 0, 6.3); c.set_source_rgb(0.2, 0.14, 0.08); c.fill()
    c.set_source_rgba(1, 0.9, 0.6, 0.5); c.set_line_width(5)
    c.new_path(); c.move_to(-ww * 0.7, y0 + hh * 0.86); c.curve_to(-ww * 0.2, y0 + hh * 0.9, ww * 0.2, y0 + hh * 0.9, ww * 0.7, y0 + hh * 0.86); c.stroke()
    c.restore()
    return cx, top + S * 0.5


def prop_loaf(c, cx, base, S, t, seed=0.0):
    c.new_path(); c.move_to(cx - S * 1.1, base + S * 0.1); c.line_to(cx + S * 1.1, base + S * 0.1); c.line_to(cx + S * 1.3, base + S * 0.4); c.line_to(cx - S * 1.3, base + S * 0.4); c.close_path()
    c.set_source(lin(0, base, 0, base + S * 0.4, [(0, (150, 140, 120)), (1, (80, 72, 62))])); c.fill()
    c.new_path(); c.save(); c.translate(cx, base - S * 0.25); c.scale(1, 0.62); c.arc(0, 0, S * 0.9, 0, 6.3); c.restore()
    c.set_source(rad(cx - S * 0.2, base - S * 0.5, 0, S * 1.0, [(0, (235, 170, 95)), (0.6, (180, 112, 52)), (1, (96, 54, 24))])); c.fill()
    c.set_source_rgba(0.98, 0.84, 0.6, 0.85); c.set_line_width(S * 0.035); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in (-1, 0, 1):
        c.new_path(); c.move_to(cx + k * S * 0.38 - S * 0.12, base - S * 0.55); c.curve_to(cx + k * S * 0.38, base - S * 0.64, cx + k * S * 0.38 + S * 0.06, base - S * 0.5, cx + k * S * 0.38 + S * 0.16, base - S * 0.34); c.stroke()
    for j in range(3):
        ph = t * 0.9 + j * 2.1; sx = cx + (j - 1) * S * 0.38
        c.new_path(); c.move_to(sx, base - S * 0.8)
        for q in range(1, 9): c.line_to(sx + math.sin(ph + q * 0.8) * S * 0.07, base - S * 0.8 - q * S * 0.12)
        c.set_source_rgba(1, 0.95, 0.88, 0.28 - j * 0.04); c.set_line_width(S * 0.07); c.stroke()
    return cx, base - S * 0.5


def prop_letter(c, cx, cy, S, t, seed=0.0):
    c.save(); c.translate(cx, cy + math.sin(t * 1.1 + seed) * 8); c.rotate(-0.1 + 0.02 * math.sin(t * 0.8))
    w, h = S * 0.9, S * 1.2
    c.new_path(); c.rectangle(-w / 2 + 14, -h / 2 + 24, w, h); c.set_source_rgba(0, 0, 0, 0.35); c.fill()
    c.new_path(); c.rectangle(-w / 2, -h / 2, w, h); c.set_source(lin(-w / 2, -h / 2, w / 2, h / 2, [(0, (240, 224, 186)), (0.6, (222, 200, 156)), (1, (186, 156, 112))])); c.fill()
    c.set_source_rgba(0.25, 0.16, 0.1, 0.8); c.set_line_width(4)
    for k in range(9):
        yy = -h / 2 + h * (0.12 + 0.07 * k); xx = -w / 2 + w * 0.12
        c.new_path(); c.move_to(xx, yy)
        for q in range(1, 10): c.line_to(xx + q * w * 0.085, yy + math.sin(q * 2.3 + k) * 6)
        c.stroke()
    c.new_path(); c.arc(0, h * 0.30, w * 0.17, 0, 6.3); c.set_source(rad(-w * 0.04, h * 0.27, 0, w * 0.18, [(0, (210, 40, 46)), (1, (110, 12, 20))])); c.fill()
    c.new_path(); c.arc(0, h * 0.30, w * 0.11, 0, 6.3); c.set_source_rgba(0.45, 0.05, 0.08, 0.7); c.set_line_width(4); c.stroke()
    c.move_to(-w * 0.05, h * 0.30); c.line_to(w * 0.05, h * 0.30); c.move_to(0, h * 0.25); c.line_to(0, h * 0.35); c.stroke()
    c.restore()
    return cx, cy


def prop_coins(c, cx, base, S, t, seed=0.0):
    r = np.random.default_rng(int(seed * 10) + 5)
    for k in range(70):
        row = int((k ** 0.5)); xx = cx + (r.random() - 0.5) * S * (1.8 - row * 0.12); yy = base - row * S * 0.09 + r.random() * S * 0.05
        c.new_path(); c.save(); c.translate(xx, yy); c.scale(1, 0.38); c.arc(0, 0, S * 0.16, 0, 6.3); c.restore()
        c.set_source(lin(xx - S * 0.16, 0, xx + S * 0.16, 0, [(0, (150, 100, 20)), (0.4, (255, 220, 110)), (1, (120, 80, 14))])); c.fill_preserve()
        c.set_source_rgba(0.35, 0.22, 0.04, 0.9); c.set_line_width(2); c.stroke()
    for j in range(4):
        sx = cx + math.sin(j * 2.1 + seed) * S * 0.7; sy = base - S * 0.5 - (j % 2) * S * 0.2; a = 0.5 + 0.5 * math.sin(t * 3 + j * 1.7)
        c.set_source_rgba(1, 0.97, 0.8, a); c.set_line_width(4); c.new_path(); c.move_to(sx - 22, sy); c.line_to(sx + 22, sy); c.move_to(sx, sy - 22); c.line_to(sx, sy + 22); c.stroke()
    return cx, base - S * 0.3


def prop_key(c, cx, cy, S, t, seed=0.0):
    c.save(); c.translate(cx, cy + math.sin(t * 1.2 + seed) * 10); c.rotate(0.35 + 0.06 * math.sin(t * 0.9))
    col = [(0, (40, 40, 50)), (0.35, (180, 182, 196)), (0.7, (90, 92, 104)), (1, (30, 30, 38))]
    c.new_path(); c.arc(0, -S * 0.55, S * 0.26, 0, 6.3); c.new_sub_path(); c.arc(0, -S * 0.55, S * 0.13, 0, 6.3)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_source(lin(-S * 0.3, 0, S * 0.3, 0, col)); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    c.new_path(); c.rectangle(-S * 0.05, -S * 0.3, S * 0.1, S * 1.05); c.set_source(lin(-S * 0.05, 0, S * 0.05, 0, col)); c.fill()
    for k, wd in enumerate((0.26, 0.18, 0.3)):
        c.new_path(); c.rectangle(S * 0.05, S * (0.38 + k * 0.13), S * wd, S * 0.08); c.set_source(lin(0, 0, S * 0.3, 0, col)); c.fill()
    c.restore()
    return cx, cy


def prop_well(c, cx, base, S, t, seed=0.0):
    ww = S * 0.62
    # Pfosten + Dach
    for sx in (-1, 1):
        c.new_path(); c.rectangle(cx + sx * ww * 0.92 - 14, base - S * 1.25, 28, S * 1.0); c.set_source(lin(0, 0, 28, 0, [(0, (60, 40, 26)), (1, (30, 20, 14))])); c.fill()
    c.new_path(); c.move_to(cx - ww * 1.25, base - S * 1.2); c.line_to(cx, base - S * 1.6); c.line_to(cx + ww * 1.25, base - S * 1.2); c.close_path(); c.set_source(lin(0, base - S * 1.6, 0, base - S * 1.2, [(0, (90, 54, 40)), (1, (46, 28, 22))])); c.fill()
    # Korpus
    c.new_path(); c.rectangle(cx - ww, base - S * 0.5, ww * 2, S * 0.5); c.set_source(lin(cx - ww, 0, cx + ww, 0, [(0, (50, 54, 66)), (0.4, (130, 132, 140)), (1, (46, 48, 58))])); c.fill()
    c.set_source_rgba(0.04, 0.04, 0.06, 0.8); c.set_line_width(4)
    for k in range(1, 3): c.move_to(cx - ww, base - S * 0.5 + k * S * 0.17); c.line_to(cx + ww, base - S * 0.5 + k * S * 0.17); c.stroke()
    for k in range(-3, 4): c.move_to(cx + k * ww * 0.3, base - S * 0.5); c.line_to(cx + k * ww * 0.3, base - S * 0.33); c.stroke()
    c.new_path(); c.save(); c.translate(cx, base - S * 0.5); c.scale(1, 0.26); c.arc(0, 0, ww, 0, 6.3); c.restore(); c.set_source(lin(cx - ww, 0, cx + ww, 0, [(0, (80, 84, 96)), (0.5, (170, 172, 182)), (1, (76, 78, 90))])); c.fill()
    c.new_path(); c.save(); c.translate(cx, base - S * 0.5); c.scale(1, 0.22); c.arc(0, 0, ww * 0.84, 0, 6.3); c.restore()
    g = 0.5 + 0.5 * math.sin(t * 1.6 + seed); c.set_source(rad(cx, base - S * 0.5, 0, ww * 0.84, [(0, (90 + 60 * g, 190 + 40 * g, 220), 0.95), (1, (10, 30, 50))])); c.fill()
    # Seil + Eimer
    ys = base - S * 1.3; yb = base - S * 0.85 + math.sin(t * 1.3) * 6
    c.set_source_rgb(0.5, 0.4, 0.28); c.set_line_width(7); c.new_path(); c.move_to(cx, ys); c.line_to(cx, yb); c.stroke()
    c.new_path(); c.rectangle(cx - S * 0.12, yb, S * 0.24, S * 0.18); c.set_source(lin(cx - S * 0.12, 0, cx + S * 0.12, 0, [(0, (60, 40, 26)), (0.5, (120, 84, 54)), (1, (50, 34, 22))])); c.fill()
    return cx, base - S * 0.5


PROPS = {'candle': prop_candle, 'bell': prop_bell, 'loaf': prop_loaf, 'letter': prop_letter, 'coins': prop_coins, 'key': prop_key, 'well': prop_well}
# (Anker: 'floor' = base steht auf Tisch/Boden, 'hang' = haengt von oben, 'float' = schwebt)
PROP_MODE = {'candle': 'floor', 'bell': 'hang', 'loaf': 'floor', 'letter': 'float', 'coins': 'floor', 'key': 'float', 'well': 'floor'}


# ------------------------------------------------------------------ Neue Umgebungen (2026-12-21): harbor, desert, castle
def _ship(c, x, base, s, col, sail=(150, 140, 120), lit=False):
    c.new_path(); c.move_to(x - s * 0.9, base - s * 0.28); c.line_to(x + s * 1.0, base - s * 0.28); c.line_to(x + s * 0.7, base); c.line_to(x - s * 0.6, base); c.close_path()
    c.set_source(lin(0, base - s * 0.3, 0, base, [(0, col), (1, tuple(int(v * 0.6) for v in col))])); c.fill()
    for mx, mh in ((x - s * 0.35, 1.5), (x + s * 0.35, 1.25)):
        c.new_path(); c.rectangle(mx - s * 0.02, base - s * (0.28 + mh), s * 0.04, s * mh); c.set_source_rgb(*(v / 255 * 0.5 for v in col)); c.fill()
        c.new_path(); c.move_to(mx - s * 0.02, base - s * (0.3 + mh * 0.92)); c.line_to(mx + s * 0.42, base - s * (0.3 + mh * 0.5)); c.line_to(mx - s * 0.02, base - s * 0.34); c.close_path()
        c.set_source(lin(mx, 0, mx + s * 0.4, 0, [(0, sail), (1, tuple(int(v * 0.55) for v in sail))])); c.fill()
    if lit:
        c.new_path(); c.arc(x + s * 0.55, base - s * 0.34, s * 0.05, 0, 6.3); c.set_source_rgb(1, 0.78, 0.4); c.fill()


def harbor_bg(seed=3, time='night'):
    r = np.random.default_rng(seed); s, c = surf(); c.translate(PX, PY)
    sky(c, time, 1000); mx = 760 if seed % 2 else 320; moon(c, mx, 330, 64, time)
    hz = 960
    c.new_path(); c.rectangle(-100, hz, W + 200, 1200)
    top = {'night': (14, 26, 50), 'dusk': (70, 70, 110), 'dawn': (120, 120, 150), 'day': (60, 110, 160)}.get(time, (14, 26, 50))
    c.set_source(lin(0, hz, 0, 1500, [(0, top), (1, tuple(int(v * 0.35) for v in top))])); c.fill()
    for k in range(4):
        _ship(c, 160 + k * 270 + r.integers(-40, 40), hz + 6 + (k % 2) * 8, 70 + 18 * (k % 3), (34, 30, 38), (110, 104, 100), lit=bool(k % 2))
    for k in range(46):
        y = hz + 12 + (k ** 1.4) * 5; x = r.random() * W; wl = 40 + k * 3
        c.new_path(); c.move_to(x, y); c.line_to(x + wl, y); c.set_source_rgba(0.8, 0.88, 1, 0.10); c.set_line_width(3); c.stroke()
    c.new_path(); c.rectangle(mx - 22, hz, 44, 560); c.set_source(lin(0, hz, 0, hz + 560, [(0, (240, 240, 255), 0.35), (1, (240, 240, 255), 0)])); c.fill()
    fog(c, hz, 120, 0.22, (110, 130, 170))
    # Kai
    c.new_path(); c.move_to(-100, 1380); c.line_to(W + 100, 1380); c.line_to(W + 100, H + 140); c.line_to(-100, H + 140); c.close_path()
    c.set_source(lin(0, 1380, 0, H, [(0, (70, 54, 42)), (1, (16, 12, 10))])); c.fill()
    c.set_source_rgba(0.03, 0.02, 0.02, 0.85); c.set_line_width(4)
    for k in range(-6, 8): c.move_to(540 + k * 90, 1380); c.line_to(540 + k * 330, H + 140); c.stroke()
    for px_ in (90, 330, 780, 990):
        c.new_path(); c.rectangle(px_ - 18, 1290, 36, 140); c.set_source_rgb(0.12, 0.09, 0.07); c.fill()
    return toarr(s), [(mx, 330, 1100, (0.40, 0.55, 0.9), 0.55)]


def desert_bg(seed=3, time='dusk'):
    r = np.random.default_rng(seed); s, c = surf(); c.translate(PX, PY)
    sky(c, time, 1250)
    sx = 700 if seed % 2 else 380
    if time in ('night',): moon(c, sx, 320, 60, time)
    else:
        c.new_path(); c.arc(sx, 760, 380, 0, 6.3); c.set_source(rad(sx, 760, 60, 380, [(0, (255, 220, 150), 0.65), (1, (255, 170, 90), 0)])); c.fill()
        c.new_path(); c.arc(sx, 760, 70, 0, 6.3); c.set_source_rgb(1, 0.88, 0.6); c.fill()
    pal = {'night': ((26, 28, 48), (14, 16, 30)), 'dusk': ((150, 84, 76), (66, 40, 52)), 'dawn': ((190, 120, 100), (96, 70, 80)), 'day': ((214, 170, 108), (150, 110, 70))}.get(time, ((150, 84, 76), (66, 40, 52)))
    for i, (base, amp) in enumerate(((1020, 90), (1180, 130), (1360, 170), (1560, 200))):
        k = i / 3.0; col = tuple(int(pal[0][j] * (1 - k) + pal[1][j] * k) for j in range(3))
        c.new_path(); c.move_to(-100, H + 140)
        for x in range(-100, W + 140, 40):
            c.line_to(x, base - amp * (0.5 + 0.5 * math.sin(x * 0.004 + seed + i * 1.9)) - 30 * math.sin(x * 0.011 + i))
        c.line_to(W + 100, H + 140); c.close_path(); c.set_source(lin(0, base - amp, 0, base + 200, [(0, tuple(int(v * 1.25) for v in col)), (1, col)])); c.fill()
    fog(c, 1060, 100, 0.18, (200, 150, 120) if time != 'night' else (80, 90, 130))
    # Karawane-Silhouetten
    for k in range(4):
        x = 180 + k * 190; y = 1010
        c.new_path(); c.rectangle(x, y - 40, 52, 22); c.rectangle(x + 4, y - 18, 6, 30); c.rectangle(x + 40, y - 18, 6, 30); c.rectangle(x + 40, y - 70, 8, 36)
        c.set_source_rgba(0.05, 0.04, 0.06, 0.9); c.fill()
    return toarr(s), [(sx, 760, 1100, (1.2, 0.72, 0.4), 0.6)] if time != 'night' else [(sx, 320, 1100, (0.4, 0.55, 0.9), 0.5)]


def castle_bg(seed=3, time='night'):
    r = np.random.default_rng(seed); s, c = surf(); c.translate(PX, PY)
    sky(c, time, 1250); mx = 330 if seed % 2 else 760; moon(c, mx, 300, 62, time)
    # Berge
    c.new_path(); c.move_to(-100, 1100)
    for x in range(-100, W + 140, 60): c.line_to(x, 820 - 150 * abs(math.sin(x * 0.0035 + seed)) - 40 * math.sin(x * 0.02))
    c.line_to(W + 100, 1100); c.close_path(); c.set_source_rgb(0.07, 0.09, 0.15); c.fill()
    fog(c, 980, 140, 0.25, (100, 120, 160))
    # Burgmauer + Tuerme
    c.new_path(); c.rectangle(-100, 940, W + 200, 520); c.set_source(lin(0, 940, 0, 1460, [(0, (58, 60, 76)), (1, (22, 22, 30))])); c.fill()
    for k in range(-1, 14):
        c.new_path(); c.rectangle(k * 90 - 10, 900, 56, 50); c.set_source_rgb(0.2, 0.21, 0.27); c.fill()
    for tx in (140, 940):
        c.new_path(); c.rectangle(tx - 100, 640, 200, 820); c.set_source(lin(tx - 100, 0, tx + 100, 0, [(0, (40, 42, 56)), (0.5, (78, 80, 96)), (1, (36, 38, 50))])); c.fill()
        for k in range(4):
            c.new_path(); c.rectangle(tx - 104 + k * 56, 596, 40, 50); c.set_source_rgb(0.2, 0.21, 0.27); c.fill()
        c.new_path(); c.rectangle(tx - 14, 780, 28, 84); c.set_source_rgb(1, 0.75, 0.38); c.fill()
    # Tor
    c.new_path(); c.rectangle(440, 1040, 200, 420); c.arc(540, 1040, 100, math.pi, 0); c.set_source(lin(0, 940, 0, 1460, [(0, (8, 8, 12)), (1, (24, 18, 14))])); c.fill()
    c.set_source_rgba(0.1, 0.07, 0.05, 0.9); c.set_line_width(6)
    for k in range(-3, 4): c.move_to(540 + k * 28, 960); c.line_to(540 + k * 28, 1460); c.stroke()
    # Boden
    c.new_path(); c.rectangle(-100, 1460, W + 200, 700); c.set_source(lin(0, 1460, 0, H, [(0, (52, 46, 44)), (1, (10, 9, 9))])); c.fill()
    return toarr(s), [(mx, 300, 1000, (0.38, 0.52, 0.88), 0.55), (140, 820, 700, (1.3, 0.68, 0.28), 0.8), (940, 820, 700, (1.3, 0.68, 0.28), 0.8)]


ENVS['harbor'] = harbor_bg; ENVS['desert'] = desert_bg; ENVS['castle'] = castle_bg


# ------------------------------------------------------------------ Neue Gegenstaende: ship, hourglass, crown, anchor, compass
def prop_ship(c, cx, base, S, t, seed=0.0):
    bob = math.sin(t * 1.1 + seed) * 8; c.save(); c.translate(cx, base + bob); c.rotate(math.sin(t * 0.8 + seed) * 0.025)
    _ship(c, 0, 0, S * 0.9, (74, 50, 36), (214, 200, 168), lit=True); c.restore()
    for k in range(4):
        y = base + 14 + k * 20; c.new_path(); c.move_to(cx - S * 1.0, y); c.line_to(cx + S * 1.0, y); c.set_source_rgba(0.7, 0.85, 1, 0.22 - k * 0.04); c.set_line_width(5); c.stroke()
    return cx, base - S * 0.5


def prop_hourglass(c, cx, cy, S, t, seed=0.0):
    cy += math.sin(t * 1.2 + seed) * 10; w = S * 0.3; h = S * 0.55; fall = (t * 0.12) % 1.0
    for sy in (-1, 1):
        c.new_path(); c.rectangle(cx - w * 1.2, cy + sy * h - (S * 0.05 if sy > 0 else 0), w * 2.4, S * 0.05); c.set_source(lin(0, 0, w * 2.4, 0, [(0, (70, 44, 28)), (0.5, (150, 100, 60)), (1, (60, 38, 24))])); c.fill()
    c.new_path(); c.move_to(cx - w, cy - h); c.line_to(cx + w, cy - h); c.line_to(cx + S * 0.03, cy); c.line_to(cx + w, cy + h); c.line_to(cx - w, cy + h); c.line_to(cx - S * 0.03, cy); c.close_path()
    c.set_source_rgba(0.6, 0.75, 0.85, 0.28); c.fill_preserve(); c.set_source_rgba(0.85, 0.92, 1, 0.8); c.set_line_width(5); c.stroke()
    sand = (230, 190, 110)
    top = (1 - fall) * h * 0.8; c.new_path(); c.move_to(cx - w * 0.9 * (top / (h * 0.8) + 0.1), cy - 2); c.line_to(cx + w * 0.9 * (top / (h * 0.8) + 0.1), cy - 2); c.line_to(cx, cy - 2 - top * 0.9); c.close_path(); c.set_source_rgb(*(v / 255 for v in sand)); c.fill()
    bot = fall * h * 0.8; c.new_path(); c.move_to(cx - w * 0.9, cy + h - 4); c.line_to(cx + w * 0.9, cy + h - 4); c.line_to(cx, cy + h - 4 - bot); c.close_path(); c.set_source_rgb(*(v / 255 for v in sand)); c.fill()
    c.new_path(); c.rectangle(cx - 2, cy, 4, h - bot * 0.9); c.set_source_rgb(*(v / 255 for v in sand)); c.fill()
    return cx, cy


def prop_crown(c, cx, cy, S, t, seed=0.0):
    cy += math.sin(t * 1.1 + seed) * 10; w = S * 0.6; h = S * 0.4
    c.new_path(); c.move_to(cx - w, cy + h * 0.5); c.line_to(cx - w, cy - h * 0.3); c.line_to(cx - w * 0.5, cy + h * 0.05); c.line_to(cx, cy - h * 0.7); c.line_to(cx + w * 0.5, cy + h * 0.05); c.line_to(cx + w, cy - h * 0.3); c.line_to(cx + w, cy + h * 0.5); c.close_path()
    c.set_source(lin(cx - w, 0, cx + w, 0, [(0, (130, 86, 16)), (0.4, (255, 220, 110)), (1, (110, 72, 12))])); c.fill_preserve(); c.set_source_rgba(0.3, 0.2, 0.04, 0.9); c.set_line_width(4); c.stroke()
    for k, col in enumerate(((200, 30, 50), (40, 90, 200), (200, 30, 50))):
        x = cx + (k - 1) * w * 0.6; c.new_path(); c.arc(x, cy + h * 0.22, S * 0.06, 0, 6.3); c.set_source_rgb(*(v / 255 for v in col)); c.fill()
    for j in range(3):
        sx = cx + math.sin(j * 2.3 + seed) * w; sy = cy - h * 0.8 - j * 20; a = 0.5 + 0.5 * math.sin(t * 3 + j * 1.9)
        c.set_source_rgba(1, 0.97, 0.8, a); c.set_line_width(4); c.new_path(); c.move_to(sx - 20, sy); c.line_to(sx + 20, sy); c.move_to(sx, sy - 20); c.line_to(sx, sy + 20); c.stroke()
    return cx, cy


def prop_anchor(c, cx, cy, S, t, seed=0.0):
    c.save(); c.translate(cx, cy + math.sin(t * 1.1 + seed) * 10); c.rotate(math.sin(t * 0.8 + seed) * 0.06)
    col = [(0, (36, 38, 48)), (0.4, (150, 154, 170)), (1, (30, 32, 40))]
    c.set_source(lin(-S * 0.1, 0, S * 0.1, 0, col)); c.set_line_width(S * 0.07)
    c.new_path(); c.arc(0, -S * 0.55, S * 0.09, 0, 6.3); c.stroke()
    c.new_path(); c.move_to(0, -S * 0.46); c.line_to(0, S * 0.5); c.stroke()
    c.new_path(); c.move_to(-S * 0.24, -S * 0.3); c.line_to(S * 0.24, -S * 0.3); c.stroke()
    c.new_path(); c.arc(0, S * 0.12, S * 0.42, 0.15 * math.pi, 0.85 * math.pi); c.stroke()
    c.restore(); return cx, cy


def prop_compass(c, cx, cy, S, t, seed=0.0):
    cy += math.sin(t * 1.0 + seed) * 8; R = S * 0.5
    c.new_path(); c.arc(cx, cy, R, 0, 6.3); c.set_source(rad(cx, cy, R * 0.2, R, [(0, (210, 170, 90)), (1, (120, 80, 30))])); c.fill()
    c.new_path(); c.arc(cx, cy, R * 0.86, 0, 6.3); c.set_source(rad(cx, cy, 0, R * 0.86, [(0, (240, 228, 196)), (1, (196, 178, 140))])); c.fill()
    c.set_source_rgba(0.2, 0.14, 0.08, 0.9); c.set_line_width(3)
    for k in range(16):
        a = k * math.pi / 8; r0 = R * (0.7 if k % 2 == 0 else 0.78); c.move_to(cx + math.cos(a) * r0, cy + math.sin(a) * r0); c.line_to(cx + math.cos(a) * R * 0.84, cy + math.sin(a) * R * 0.84); c.stroke()
    a = -math.pi / 2 + math.sin(t * 1.4 + seed) * 0.5 + math.sin(t * 3.1) * 0.06
    c.new_path(); c.move_to(cx + math.cos(a) * R * 0.7, cy + math.sin(a) * R * 0.7); c.line_to(cx + math.cos(a + 1.6) * R * 0.08, cy + math.sin(a + 1.6) * R * 0.08); c.line_to(cx - math.cos(a) * R * 0.5, cy - math.sin(a) * R * 0.5); c.line_to(cx + math.cos(a - 1.6) * R * 0.08, cy + math.sin(a - 1.6) * R * 0.08); c.close_path()
    c.set_source_rgb(0.7, 0.12, 0.12); c.fill(); c.new_path(); c.arc(cx, cy, R * 0.05, 0, 6.3); c.set_source_rgb(0.15, 0.1, 0.06); c.fill()
    return cx, cy


PROPS.update({'ship': prop_ship, 'hourglass': prop_hourglass, 'crown': prop_crown, 'anchor': prop_anchor, 'compass': prop_compass})
PROP_MODE.update({'ship': 'floor', 'hourglass': 'float', 'crown': 'float', 'anchor': 'float', 'compass': 'float'})
