"""Erzaehler (Kokoro, lokal), selbst synthetisierte Musik und Soundeffekte. Keine fremden Aufnahmen."""
import os, re, numpy as np
SR = 24000
_K = None
def tts(text, voice, speed, pitch):
    global _K
    if _K is None:
        from kokoro_onnx import Kokoro
        m = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine', 'models'); _K = Kokoro(os.path.join(m, 'kokoro.onnx'), os.path.join(m, 'voices.bin'))
    x, _ = _K.create(text, voice=voice, speed=speed / pitch, lang='en-us'); x = np.asarray(x, np.float32)
    if abs(pitch - 1) > .01: n = int(len(x) / pitch); x = np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x).astype(np.float32)
    e = np.abs(x) > .012 * max(1e-6, np.abs(x).max()) * 1.5; i = np.where(e)[0]
    if len(i): x = x[max(0, i[0] - 480):i[-1] + 1200]
    return x / max(1e-6, np.sqrt((x[np.abs(x) > .02] ** 2).mean())) * .13
def env(n, a=.005, d=.2): t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
def tone(f, dur, d=.2, h=(1,), a=.005): t = np.arange(int(dur * SR)) / SR; return sum(k * np.sin(2 * np.pi * f * (i + 1) * t) for i, k in enumerate(h)) * env(len(t), a, d)
def sweep(f0, f1, dur, d=.3, p=1): u = np.linspace(0, 1, int(dur * SR)); return np.sin(2 * np.pi * np.cumsum(f0 + (f1 - f0) * u ** p) / SR) * env(len(u), .005, d)
_r = np.random.default_rng(3)
def noise(dur, lo, hi):
    n = int(dur * SR); X = np.fft.rfft(_r.standard_normal(n)); f = np.fft.rfftfreq(n, 1 / SR); X *= np.exp(-((np.log(f + 1) - np.log((lo * hi) ** .5)) / (np.log(hi / lo) / 2 + .2)) ** 2); y = np.fft.irfft(X, n); return y / np.abs(y).max()
def hump(x, k=.5): u = np.linspace(0, 1, len(x)); return x * np.where(u < k, u / k, (1 - u) / (1 - k)) ** 1.5
SFX = {
    'pop': lambda: sweep(260, 950, .12, .05) * .8, 'whoosh': lambda: hump(noise(.5, 400, 3000)) * .6, 'boing': lambda: sweep(150, 520, .5, .16, .4) * (1 + .5 * np.sin(np.arange(int(.5 * SR)) / SR * 2 * np.pi * 19)) * .5,
    'thud': lambda: sweep(130, 42, .35, .1) + .3 * noise(.35, 80, 900) * env(int(.35 * SR), .002, .04), 'boom': lambda: sweep(90, 28, 1.4, .45) + .4 * noise(1.4, 40, 400) * env(int(1.4 * SR), .004, .3), 'ding': lambda: tone(1320, .9, .28, (1, .4, .25)) * .5,
    'tick': lambda: tone(2100, .06, .012) * .7, 'sparkle': lambda: np.concatenate([tone(f, .09, .06, (1, .3)) for f in (1047, 1319, 1568, 2093, 2637)]) * .35, 'riser': lambda: sweep(120, 900, 1.3, 9, 2) * np.linspace(0, 1, int(1.3 * SR)) ** 2 * .35 + noise(1.3, 500, 5000) * np.linspace(0, 1, int(1.3 * SR)) ** 3 * .3,
    'freeze': lambda: sweep(900, 60, .55, .3, .5) * .5 + noise(.55, 1500, 6000) * env(int(.55 * SR), .002, .1) * .4, 'siren': lambda: np.sin(2 * np.pi * np.cumsum(760 + 240 * np.sin(np.arange(int(1.3 * SR)) / SR * 2 * np.pi * 1.6)) / SR) * .22, 'cheer': lambda: hump(noise(1.2, 500, 2600) * (1 + .4 * np.sin(np.arange(int(1.2 * SR)) / SR * 40)), .25) * .4,
    'sneeze': lambda: np.concatenate([hump(noise(.16, 900, 4500), .8) * .35, noise(.3, 700, 6000) * env(int(.3 * SR), .002, .07) * .9]), 'fart': lambda: np.sign(np.sin(2 * np.pi * np.cumsum(85 + 25 * np.sin(np.arange(int(.5 * SR)) / SR * 30)) / SR)) * hump(np.ones(int(.5 * SR)), .2) * .25,
    'click': lambda: tone(700, .08, .02, (1, .6, .4)), 'door': lambda: noise(.5, 100, 700) * env(int(.5 * SR), .01, .1) * .8, 'wah': lambda: np.concatenate([sweep(f, f * .93, .26 if f > 240 else .7, .4) * .5 for f in (330, 311, 294, 233)]), 'bark': lambda: np.concatenate([sweep(520, 230, .13, .06) + .4 * noise(.13, 400, 1800) * env(int(.13 * SR), .002, .04), np.zeros(2000), sweep(480, 210, .14, .06)]) * .7, 'heartbeat': lambda: np.concatenate([sweep(75, 45, .16, .06), np.zeros(2600), sweep(68, 40, .2, .07)]) * 1.2,
}
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def pluck(m, dur=.5, v=1.0, kind='marimba'):
    if kind == 'marimba': return tone(hz(m), dur, .16, (1, .05, .02, .22)) * v
    if kind == 'bass': return tone(hz(m), dur, .22, (1, .5, .2)) * v
    if kind == 'bell': return tone(hz(m), dur, .6, (1, 0, .35, 0, .12)) * v
    return tone(hz(m), dur, .3, (1, .4, .2, .1), .01) * v
MOODS = {  # Grundton, Akkorde (Halbtoene), Tempo, Klang
    'silly': (60, [(0, 4, 7), (9, 12, 16), (5, 9, 12), (7, 11, 14)], 118, 'marimba'), 'spooky': (57, [(0, 3, 7), (0, 3, 8), (-2, 2, 5), (-1, 3, 6)], 84, 'bell'), 'chase': (62, [(0, 3, 7), (0, 3, 7), (-4, 0, 3), (-2, 2, 5)], 138, 'marimba'), 'sweet': (65, [(0, 4, 7), (-3, 0, 4), (5, 9, 12), (7, 11, 14)], 96, 'bell'),
}
def music(total, mood, sections, stops):
    """sections: [(ab_sekunde, mood)], stops: [(von, bis)] = Musik aus (Wirkungspausen)."""
    n = int(total * SR) + SR * 2; y = np.zeros(n); r = np.random.default_rng(7); secs = [(0, mood)] + sections
    def put(x, t):
        i = int(t * SR)
        if 0 <= i < n: q = x[:n - i]; y[i:i + len(q)] += q
    for (t0, md), (t1, _) in zip(secs, secs[1:] + [(total, None)]):
        root, ch, bpm, k = MOODS[md]; b = 60 / bpm; t = t0; i = 0
        while t < t1 - .05:
            c = ch[(i // 8) % len(ch)]; h = i % 8
            if h % 4 == 0: put(pluck(root - 24 + c[0], .6, .5, 'bass'), t)
            if h % 4 == 2: put(pluck(root - 24 + c[2], .5, .32, 'bass'), t)
            if md == 'spooky':
                if h in (0, 3, 6): put(pluck(root + 12 + c[(i // 3) % 3], 1.4, .16, 'bell'), t)
                if h == 0: put(hump(tone(hz(root - 12 + c[1]), b * 4, 9, (1, .3), .4)) * .16, t)
            else:
                if h % 2: [put(pluck(root + q, .3, .13, k), t) for q in c]
                if r.random() < .55: put(pluck(root + 12 + c[int(r.integers(0, 3))], .4, .2, k), t)
                put(noise(.05, 5000, 11000) * env(int(.05 * SR), .001, .012) * (.09 if h % 2 else .05), t)
                if md == 'chase' and h % 2 == 0: put(sweep(140, 48, .16, .05) * .5, t)
            t += b / 2 if md != 'spooky' else b; i += 1
    y = y[:int(total * SR)]; g = np.ones(len(y))
    for a, z in stops: g[int(a * SR):int(z * SR)] = 0
    w = int(.03 * SR); g = np.convolve(g, np.ones(w) / w, 'same'); y *= g; return y / max(1e-6, np.abs(y).max())
def split_words(text):
    """1-2 Woerter je Einblendung."""
    w = re.sub(r'\s+', ' ', text).strip().split(' '); out = []; i = 0
    while i < len(w):
        a = w[i]
        if i + 1 < len(w) and len(a) + len(w[i + 1]) <= 10 and a[-1] not in '.,!?': out.append(a + ' ' + w[i + 1]); i += 2
        else: out.append(a); i += 1
    return out
