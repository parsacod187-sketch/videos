"""Engine2: Sprecher (Kokoro) + synthetische Dark-Ambient-Musik + Zeitleiste aus einer Story-JSON."""
import os, json, math, numpy as np, soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt, resample_poly

SR = 44100
ROOTS = {'Bm': 59, 'Dm': 50, 'Am': 57, 'Em': 52, 'F#m': 54, 'Gm': 55, 'Cm': 48, 'Fm': 53}
HERE = os.path.dirname(os.path.abspath(__file__))
# Musikbetten aus den Referenz-Videos (Stimme per KI-Trennung entfernt, Erlaubnis des Creators liegt dem Besitzer vor).
# period/t0 = Puls-Raster in Sekunden; start = fruehester Loop-Start; beats = Loop-Laenge, xf = Ueberblendung in Pulsen.
REF = {'ref_a': dict(file='ref_a.m4a', period=0.41966, t0=0.2779, start=1.0, beats=118, xf=8),
       'ref_b': dict(file='ref_b.m4a', period=0.44234, t0=0.3104, start=5.3, beats=120, xf=8)}


def ref_bed(name, total, n):
    import subprocess
    m = REF[name]; p = os.path.join(HERE, 'music', m['file'])
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    src = np.frombuffer(raw, np.float32); P = m['period']
    s0 = m['t0'] + math.ceil((m['start'] - m['t0']) / P) * P
    Ls = int(round(m['beats'] * P * SR)); Xs = int(round(m['xf'] * P * SR))
    assert s0 * SR + Ls + Xs < len(src) - 2 * SR, 'Loop zu lang fuer Quelle'
    out = np.zeros(n + Ls + Xs, np.float32); u = np.linspace(0, 1, Xs); fin = np.sin(0.5 * np.pi * u); fout = np.cos(0.5 * np.pi * u)
    k = 0; i0 = int(round(s0 * SR))
    while k * Ls < n:
        seg = src[i0:i0 + Ls + Xs].copy()
        if k > 0: seg[:Xs] *= fin
        seg[-Xs:] *= fout
        out[k * Ls:k * Ls + len(seg)] += seg; k += 1
    return out[:n]


def build(story, outdir, min_s=60, max_s=150):
    from kokoro_onnx import Kokoro
    beats = story['beats']; LINES = [b['line'] for b in beats]
    base = os.path.join(HERE, '..', 'engine', 'models')
    k = Kokoro(os.environ.get('KOKORO', os.path.join(base, 'kokoro.onnx')), os.environ.get('VOICES', os.path.join(base, 'voices.bin')))
    voice_id = story.get('voice', 'am_michael'); rng = np.random.default_rng(story.get('seed', 7))
    auds = []
    for t in LINES:
        a, sr0 = k.create(t, voice=voice_id, speed=story.get('speed', 0.93), lang='en-us')
        auds.append(resample_poly(np.asarray(a, np.float32), SR, sr0).astype(np.float32))
    t = 1.2; starts = []; ends = []
    for i, a in enumerate(auds):
        d = len(a) / SR; starts.append(t); ends.append(t + d)
        last_choice = beats[i]['shots'][0].get('type') == 'choice'
        t += d + (0.55 if i + 1 < len(auds) else 0)
    total = ends[-1] + (3.6 if beats[-1]['shots'][0].get('type') == 'choice' else 1.2)
    if not (min_s <= total <= max_s):
        raise SystemExit(f'LAENGE {total:.0f}s ausserhalb {min_s}-{max_s}s: ' + ('Beats ergaenzen (je ca. 4,5 s)' if total < min_s else 'Beats kuerzen'))
    n = int(total * SR); tt = np.arange(n) / SR
    voice = np.zeros(n, np.float32)
    for a, s in zip(auds, starts): i = int(s * SR); voice[i:i + len(a)] += a[:max(0, n - i)]

    def reverb(sig, decay=2.4, mix=0.3, hp=150):
        L = int(decay * SR); ir = rng.standard_normal(L) * np.exp(-np.arange(L) / SR * (6.0 / decay)); ir = sosfilt(butter(2, hp, 'highpass', fs=SR, output='sos'), ir)
        ir /= np.sqrt((ir ** 2).sum()); return sig * (1 - mix) + fftconvolve(sig, ir)[:len(sig)] * mix * 2.0
    voice_fx = reverb(voice, 1.1, 0.12); voice_fx = voice_fx / (np.abs(voice_fx).max() + 1e-9) * 0.85

    R = ROOTS.get(story.get('music', 'Bm'), 59); mid = lambda m: 440 * 2 ** ((m - 69) / 12); BEAT = 0.43
    def saw(f, x, detune=(0.994, 1.0, 1.006)):
        y = 0
        for d in detune: y = y + (2 * ((f * d * x + rng.random()) % 1.0) - 1)
        return y / len(detune)
    f0 = mid(R - 24)
    drone = (np.sin(2 * np.pi * f0 * tt) * 0.9 + np.sin(2 * np.pi * f0 * 2 * tt) * 0.18 + np.sin(2 * np.pi * mid(R - 24 - 5) * tt) * (0.45 + 0.35 * np.sin(2 * np.pi * tt / 9.0)))
    drone *= (0.85 + 0.15 * np.sin(2 * np.pi * tt / 5.3))
    pad = sum(saw(mid(m), tt) for m in (R, R + 7, R + 3 + 12, R + 7 + 12, R + 10 + 12 - 12 + 12)) / 5
    out = np.zeros_like(pad); blk = int(0.05 * SR)
    for i in range(0, n, blk):
        cut = 300 + 800 * (0.5 + 0.5 * math.sin(2 * math.pi * (i / SR) / 16.0 - 1.2)); sos = butter(2, cut, 'lowpass', fs=SR, output='sos')
        seg = pad[max(0, i - blk):i + blk]; y = sosfilt(sos, seg); o = min(blk, i); out[i:i + blk] = y[o:o + len(out[i:i + blk])]
    pad = out * (0.6 + 0.4 * np.sin(2 * np.pi * tt / 11.0 + 0.5) ** 2); pad = reverb(pad, 4.0, 0.55, 200)
    pulse = np.zeros(n); nb = int(total / BEAT); L = int(0.35 * SR); x = np.arange(L) / SR
    thump = np.sin(2 * np.pi * (52 * x + 26 * (1 - np.exp(-30 * x)) / 30)) * np.exp(-x * 11)
    for b in range(nb):
        i = int(b * BEAT * SR)
        if i + L < n: pulse[i:i + L] += thump * (0.55 if b % 4 == 0 else 0.22)
    tick = np.zeros(n); hp = butter(2, 5500, 'highpass', fs=SR, output='sos'); Lt = int(0.05 * SR)
    for b in range(nb):
        i = int((b * BEAT + BEAT / 2) * SR)
        if i + Lt < n: tick[i:i + Lt] += sosfilt(hp, rng.standard_normal(Lt)) * np.exp(-np.arange(Lt) / SR * 90) * 0.05
    shim = np.zeros(n); Ls = int(3.5 * SR); xs = np.arange(Ls) / SR; degs = (24 + 7, 24 + 10, 24 + 5, 24 + 3, 24 + 12)
    for j, s in enumerate(starts):
        if j % 2: continue
        f = mid(R + degs[(j // 2) % len(degs)]); i = int((s - 0.25) * SR)
        y = sum(np.sin(2 * np.pi * f * r_ * xs) * a * np.exp(-xs * d) for r_, a, d in ((1, 1, 1.1), (2.76, 0.35, 2.0), (5.4, 0.15, 3.2))) * np.minimum(xs / 0.01, 1) * 0.05
        if i + Ls < n and i >= 0: shim[i:i + Ls] += y
    shim = reverb(shim, 3.5, 0.6, 400)
    whoosh = np.zeros(n); Lw = int(0.6 * SR); xw = np.arange(Lw) / SR
    for si in range(1, len(starts)):
        if si % 2: continue
        y = sosfilt(butter(2, [300, 3500], 'bandpass', fs=SR, output='sos'), rng.standard_normal(Lw)) * np.sin(np.pi * np.clip(xw / 0.6, 0, 1)) ** 2 * 0.10
        i = int((starts[si] - 0.45) * SR)
        if 0 < i and i + Lw < n: whoosh[i:i + Lw] += y
    if story.get('music') in REF: music = ref_bed(story['music'], total, n).astype(np.float64)
    else: music = drone * 0.30 + pad * 0.75 + pulse * 0.60 + tick + shim + whoosh
    music *= np.minimum(1, tt / 1.2) * np.minimum(1, (total - tt) / 2.2)
    env = np.abs(voice); env = sosfilt(butter(2, 6, 'lowpass', fs=SR, output='sos'), env); env = np.clip(env / (env.max() + 1e-9) * 3.0, 0, 1)
    music *= (1 - (0.55 if story.get('music') in REF else 0.42) * env); music = music / (np.abs(music).max() + 1e-9) * 0.62
    if story.get('music') in REF:  # Pegel: Musik ca. 10 dB unter der Stimme, solange gesprochen wird
        sp = env > 0.5
        if sp.sum() > SR: music *= 0.33 * np.sqrt((voice_fx[sp] ** 2).mean()) / (np.sqrt((music[sp] ** 2).mean()) + 1e-9) / 0.9
    mix = music * 0.9 + voice_fx; mix = np.tanh(mix * 1.15) / np.tanh(1.15); mix = mix / np.abs(mix).max() * 0.92
    sf.write(os.path.join(outdir, 'mix.wav'), mix.astype(np.float32), SR)
    json.dump(dict(starts=starts, ends=ends, lines=LINES, total=total, beat=BEAT), open(os.path.join(outdir, 'timeline.json'), 'w'))
    return total
