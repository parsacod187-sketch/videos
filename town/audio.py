"""Erzaehler (Kokoro, lokal), selbst synthetisierte Musik und Soundeffekte. Keine fremden Aufnahmen."""
import os, re, numpy as np
SR = 24000
_K = None
def tts(text, voice, speed, pitch):
    import hashlib; d = os.path.join(os.environ.get('TTS_CACHE', '/tmp/tts_cache')); os.makedirs(d, exist_ok=True); p = f"{d}/{hashlib.md5(repr((text, voice, round(speed, 4), round(pitch, 4))).encode()).hexdigest()}.npy"
    if os.path.exists(p): return np.load(p)
    x = _tts(text, voice, speed, pitch); np.save(p, x); return x
def _tts(text, voice, speed, pitch):
    global _K
    if _K is None:
        from kokoro_onnx import Kokoro
        m = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine', 'models'); _K = Kokoro(os.path.join(m, 'kokoro.onnx'), os.path.join(m, 'voices.bin'))
    x, _ = _K.create(text, voice=voice, speed=speed / pitch, lang='en-us'); x = np.asarray(x, np.float32)
    if abs(pitch - 1) > .01: n = int(len(x) / pitch); x = np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x).astype(np.float32)
    e = np.abs(x) > .012 * max(1e-6, np.abs(x).max()) * 1.5; i = np.where(e)[0]
    if len(i): x = x[max(0, i[0] - 480):i[-1] + 1200]
    return x / max(1e-6, np.sqrt((x[np.abs(x) > .02] ** 2).mean())) * .13
def polish(x):
    """Praesenz und Druck: Mumpf bei 250 Hz raus, 3-5 kHz dazu, sanfte Kompression."""
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR) + 1; b = lambda c, w, g: 10 ** (g / 20 * np.exp(-(np.log2(f / c) / w) ** 2)); X *= b(260, .7, -2.5) * b(3600, .9, 3.5) * b(8000, .8, 2) / (1 + (70 / f) ** 4); y = np.fft.irfft(X, len(x))
    e = np.sqrt(np.convolve(y ** 2, np.ones(360) / 360, 'same')) + 1e-5; r = np.sqrt((y ** 2).mean()); y = y * np.clip((r / e) ** .35, .5, 1.7); return (y / max(1e-6, np.sqrt((y[np.abs(y) > .02] ** 2).mean())) * .13).astype(np.float32)
def say(text, voice, speed, pitch):
    """Satz fuer Satz sprechen (lebendigere Betonung: Ausruf schneller/hoeher, kurze Saetze mit Gewicht). -> Ton, [(von, bis, Satz)]"""
    S = [q for q in re.findall(r'[^.!?]+[.!?]+["\']?|[^.!?]+$', text) if re.search(r'\w', q)]; out = []; T = []; t = 0
    for i, q in enumerate(S):
        q = q.strip(); n = len(q.split()); k, h = (1.05, 1.035) if q.endswith('!') else (1.0, 1.02) if q.endswith('?') else (.95, 1.0) if n <= 2 else (1.03, 1.0) if n > 8 else (1, 1)
        x = tts(q, voice, speed * k, pitch * h); out.append(x); T.append((t, t + len(x) / SR, q)); t += len(x) / SR
        if i < len(S) - 1: g = int((.05 if n > 2 else .09) * SR); out.append(np.zeros(g, np.float32)); t += g / SR
    return polish(np.concatenate(out)), T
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
    'silly': (60, [(0, 4, 7), (9, 12, 16), (5, 9, 12), (7, 11, 14)], 112, 'marimba'), 'spooky': (57, [(0, 3, 7), (0, 3, 8), (-2, 2, 5), (-1, 3, 6)], 84, 'bell'), 'chase': (62, [(0, 3, 7), (0, 3, 7), (-4, 0, 3), (-2, 2, 5)], 138, 'marimba'), 'sweet': (65, [(0, 4, 7), (-3, 0, 4), (5, 9, 12), (7, 11, 14)], 96, 'bell'),
}
def snare(): n = int(.18 * SR); return noise(.18, 900, 7000) * env(n, .001, .05) * .7 + tone(190, .18, .05) * .5
def hat(o=False): d = .16 if o else .05; return noise(d, 6000, 11500) * env(int(d * SR), .001, .05 if o else .012)
def bass808(m, d): n = int(d * SR); u = np.arange(n) / SR; x = np.sin(2 * np.pi * hz(m) * u + 1.2 * np.exp(-u * 30)); return np.tanh(x * 2.2) * .6 * np.minimum(1, u / .004) * np.clip((d - u) / .05, 0, 1)
def cow(m, d=.16): t = np.arange(int(d * SR)) / SR; f = hz(m); return np.tanh((np.sign(np.sin(2 * np.pi * f * t)) + .6 * np.sign(np.sin(2 * np.pi * f * 1.48 * t))) * .7) * np.exp(-t / .07) * .5
# eigene Melodien (Halbtoene ueber Grundton, None = Pause), je 16 Achtel, zwei Teile
RIFF = {'silly': [[0, None, 7, 4, None, 7, 9, None, 7, None, 4, 2, None, 4, 0, None], [5, None, 9, 7, None, 5, 4, None, 2, None, 4, 5, None, 2, 0, None]],
 'chase': [[0, 0, None, 3, 0, None, 7, 5, 0, 0, None, 3, 8, 7, 5, 3], [0, 0, None, 3, 0, None, 10, 8, 7, None, 5, None, 3, 5, 2, 0]],
 'spooky': [[0, None, None, 3, None, None, 8, 7, None, None, 3, None, 2, None, None, None], [0, None, None, 3, None, None, 11, 12, None, None, 7, None, 6, None, None, None]],
 'sweet': [[4, None, 7, None, 12, None, 11, 7, 9, None, 7, None, 4, None, 2, None], [5, None, 9, None, 12, None, 14, 12, 11, None, 7, None, 4, None, None, None]]}
def music(total, mood, sections, stops):
    """Eigene Beats mit Kick, Snare, 808-Bass, Hook-Melodie; sections: [(ab_sekunde, mood)], stops: [(von, bis)] = Musik aus (Wirkungspausen)."""
    n = int(total * SR) + SR * 3; y = np.zeros(n); dr = np.zeros(n); secs = [(0, mood)] + sections; C = {}
    def put(buf, x, t, g=1):
        i = int(t * SR)
        if 0 <= i < n: q = x[:n - i]; buf[i:i + len(q)] += q * g
    def mk(k, f): return C.setdefault(k, f()) if k not in C else C[k]
    K, SN, HC, HO = sweep(150, 44, .28, .09) * 1.15, snare(), hat(), hat(True)
    for (t0, md), (t1, _) in zip(secs, secs[1:] + [(total, None)]):
        root, ch, bpm, k = MOODS[md]; st = 60 / bpm / 2; t = t0; i = 0
        while t < t1 - .04:
            c = ch[(i // 16) % len(ch)] if md != 'chase' else ch[(i // 8) % len(ch)]; h = i % 16; rf = RIFF[md][(i // 16) % 2][h]; fill = (i // 16) % 4 == 3 and h >= 12
            if md in ('silly', 'chase'):
                if h in ((0, 6, 8, 14) if md == 'silly' else (0, 3, 6, 8, 11, 14)): put(dr, K, t, .95)
                if h in (4, 12): put(dr, SN, t, .55)
                put(dr, HO if h == 14 else HC, t, .30 if h % 2 else .18)
                if fill: put(dr, SN, t, .22); put(dr, SN, t + st / 2, .28)
                if h in ((0, 6, 8, 14) if md == 'silly' else (0, 3, 6, 8, 11, 14)): put(y, mk(('b', root - 24 + c[0], st), lambda: bass808(root - 24 + c[0], st * 1.9)), t, .5)
                if h % 4 == 2: [put(y, mk(('p', root + q, k), lambda q=q: pluck(root + q, .3, .14, k)), t) for q in c]
                if rf is not None: put(y, mk(('c', root + 12 + rf), lambda: cow(root + 12 + rf)) if md == 'chase' else mk(('m', root + 12 + rf), lambda: pluck(root + 12 + rf, .45, .42, 'marimba') + .12 * pluck(root + 24 + rf, .45, .8, 'bell')), t, .26 if md == 'chase' else 1)
            elif md == 'spooky':
                if h in (0, 10): put(dr, K, t, .7)
                if h == 8: put(dr, SN, t, .28)
                if h % 2: put(dr, HC, t, .13)
                if h == 0: put(y, mk(('s', root - 12 + c[0], root + c[1]), lambda: hump(tone(hz(root - 12 + c[0]), st * 17, 9, (1, .4, .2), .5) + .7 * tone(hz(root + c[1] - 12) * 1.004, st * 17, 9, (1, .3), .5))), t, .2); put(y, bass808(root - 24 + c[0], st * 5), t, .35)
                if rf is not None: put(y, mk(('m', root + 12 + rf), lambda: pluck(root + 12 + rf, 1.2, .3, 'bell')), t)
            else:
                if h in (0, 8): put(dr, K, t, .45); put(y, mk(('p', root - 24 + c[0], 'b'), lambda: pluck(root - 24 + c[0], .9, .5, 'bass')), t)
                if h in (4, 12): put(dr, HO, t, .2)
                put(y, mk(('p', root + c[h % 3], k), lambda: pluck(root + c[h % 3], .8, .15, 'bell')), t)
                if rf is not None: put(y, mk(('m', root + 12 + rf), lambda: pluck(root + 12 + rf, .8, .3, 'bell')), t)
            t += st * (1.12 if i % 2 == 0 else .88) if md == 'silly' else st; i += 1
    d = int(.19 * SR); w = y.copy(); w[d:] += .22 * y[:-d]; w[2 * d:] += .1 * y[:-2 * d]; e = np.convolve(np.abs(dr), np.ones(1200) / 1200, 'same'); y = (w / (1 + 2.2 * e) + dr)[:int(total * SR)]
    g = np.ones(len(y))
    for a, z in stops: g[int(a * SR):int(z * SR)] = 0
    w = int(.03 * SR); g = np.convolve(g, np.ones(w) / w, 'same'); y = np.tanh(y * 1.3 / max(1e-6, np.percentile(np.abs(y), 99.7))) * g; return y / max(1e-6, np.abs(y).max())
def split_words(text):
    """1-2 Woerter je Einblendung."""
    w = re.sub(r'\s+', ' ', text).strip().split(' '); out = []; i = 0
    while i < len(w):
        a = w[i]
        if i + 1 < len(w) and len(a) + len(w[i + 1]) <= 10 and a[-1] not in '.,!?': out.append(a + ' ' + w[i + 1]); i += 2
        else: out.append(a); i += 1
    return out
