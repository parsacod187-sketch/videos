"""Engine2: Sprecher (Kokoro) + synthetische Dark-Ambient-Musik + Zeitleiste aus einer Story-JSON."""
import os, json, math, numpy as np, soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt, resample_poly

SR = 44100
ROOTS = {'Bm': 59, 'Dm': 50, 'Am': 57, 'Em': 52, 'F#m': 54, 'Gm': 55, 'Cm': 48, 'Fm': 53}
HERE = os.path.dirname(os.path.abspath(__file__))
# Musikbetten aus den Referenz-Videos (Stimme per KI-Trennung entfernt, Erlaubnis des Creators liegt dem Besitzer vor).
# period/t0 = Puls-Raster in Sekunden; start = fruehester Loop-Start; beats = Loop-Laenge, xf = Ueberblendung in Pulsen.
REF = {
    # period/t0: Puls-Raster (s). Beat b der Quelle liegt bei t0 + b*period.
    # open/turn/climax/final: Abschnitte der Quelle (in Beats). lead = Aufbau vor dem Treffer, hit = Beat des Drops, after = danach einmal spielen, loop = danach wiederholen.
    'ref_b': dict(file='ref_b.m4a', period=0.44234, t0=0.3104,
                  filler=(0, 6), open=dict(lead=(6, 11), hit=11, after=(11, 72), loop=(11, 72)),
                  turn=dict(lead=(72, 80), hit=80, after=(80, 108), loop=(80, 108)),
                  climax=dict(lead=(108, 120), hit=120, after=(120, 143), loop=(120, 143)),
                  final=dict(lead=(143, 148), hit=148, after=(148, 154), loop=None)),
    'ref_a': dict(file='ref_a.m4a', period=0.41966, t0=0.2779,
                  filler=(4, 52), open=dict(lead=(4, 4), hit=4, after=(4, 52), loop=(8, 52)),
                  turn=dict(lead=(52, 64), hit=64, after=(64, 126), loop=(64, 126)),
                  climax=dict(lead=(126, 144), hit=144, after=(144, 156), loop=(64, 126)),
                  final=dict(lead=(148, 156), hit=156, after=(156, 162), loop=None)),
}
XB = 2  # Ueberblendung bei Loops in Beats
PRE = 0.03  # Vorlauf in s vor jedem Schnitt (Klickschutz)


def load_ref(name):
    import subprocess
    p = os.path.join(HERE, 'music', REF[name]['file'])
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)


def arrange(name, ev_beats, total_beats):
    """Baut das Musikbett so, dass die Drops der Quelle auf den Beats ev_beats (Dict open/turn/climax/final -> Ausgabe-Beat) liegen.
    Rueckgabe: Audio (mono), Energie je Ausgabe-Beat (0..1), Liste der Treffer [(beat, name, lead_beats)]."""
    m = REF[name]; P = m['period']; t0 = m['t0']; src = load_ref(name)
    bs = lambda b: int(round((t0 + b * P) * SR))            # Quellen-Sample von Beat b
    rms_b = np.array([np.sqrt((src[bs(b):bs(b + 1)] ** 2).mean() + 1e-12) for b in range(0, int((len(src) / SR - t0) / P) - 1)])
    n_out = int(round((total_beats + 8) * P * SR)); out = np.zeros(n_out + SR * 20, np.float32)
    energy = np.zeros(total_beats + 8)
    pieces = []   # (out_beat, a_beat, b_beat, fin_samples)
    fin_short = int(0.06 * SR); fin_loop = int(XB * P * SR)
    def add(out_beat, a, b, fin):
        if b > a: pieces.append([out_beat, a, b, fin])
    names = [k for k in ('open', 'turn', 'climax', 'final') if k in ev_beats]
    prev_end = None  # Ausgabe-Beat, an dem der letzte Block endet
    loop_region = None
    for idx, k in enumerate(names):
        e = m[k]; nE = ev_beats[k]; la, lb = e['lead']; lead_len = lb - la
        start = nE - lead_len
        if k == 'open' and lead_len == 0:
            add(0, e['after'][0], e['after'][1], 0); prev_end = e['after'][1] - e['after'][0]; loop_region = e['loop']; continue
        if k == 'open':
            start = max(start, 0)
            # Fueller vor dem Aufbau (leise Einleitung), falls der erste Treffer spaet kommt
            fa, fb = m['filler']; pos = 0
            while pos < start and fb > fa:
                add(pos, fa, fb, 0 if pos == 0 else fin_loop); pos += (fb - fa) - XB
        else:
            # vorherigen Abschnitt bis zum Aufbau-Start wiederholen
            if loop_region is not None and prev_end is not None:
                ra, rb = loop_region; pos = prev_end - XB
                while pos < start - 0 and (rb - ra) > XB:
                    add(pos, ra, rb, fin_loop); pos += (rb - ra) - XB
        add(start, la, e['after'][1], fin_short if idx else 0)
        prev_end = start + (e['after'][1] - la); loop_region = e['loop']
    # Ausgabe zusammensetzen (Overlap-Add, naechstes Stueck blendet das vorige aus)
    pieces.sort(key=lambda p: p[0])
    for j, (ob, a, b, fin) in enumerate(pieces):
        seg = src[bs(a) - int(PRE * SR):bs(b)].copy(); start_s = int(round(ob * P * SR)) - int(PRE * SR)
        if start_s < 0: seg = seg[-start_s:]; start_s = 0
        end_s = start_s + len(seg)
        if j + 1 < len(pieces):
            nob, na, nb, nfin = pieces[j + 1]; nstart = int(round(nob * P * SR)) - int(PRE * SR)
            cut = min(end_s, nstart + nfin)
            if cut < end_s: seg = seg[:cut - start_s]
            if nfin > 0 and cut - nfin > start_s:
                u = np.linspace(0, 1, nfin); seg[-nfin:] *= np.cos(0.5 * np.pi * u)
        if fin > 0 and j > 0 and len(seg) > fin:
            u = np.linspace(0, 1, fin); seg[:fin] *= np.sin(0.5 * np.pi * u)
        seg = seg[:max(0, len(out) - start_s)]
        out[start_s:start_s + len(seg)] += seg
        for q in range(int(ob), int(ob) + (b - a)):
            if q < len(energy) and a + (q - int(ob)) < len(rms_b): energy[q] = rms_b[a + (q - int(ob))]
    energy = np.clip((energy - 0.03) / 0.09, 0, 1)
    hits = [(ev_beats[k], k, m[k]['lead'][1] - m[k]['lead'][0]) for k in names if m[k]['lead'][1] > m[k]['lead'][0]]
    return out, energy, hits


def build(story, outdir, min_s=60, max_s=150):
    from kokoro_onnx import Kokoro
    beats = story['beats']; LINES = [b['line'] for b in beats]; nB = len(beats)
    base = os.path.join(HERE, '..', 'engine', 'models')
    k = Kokoro(os.environ.get('KOKORO', os.path.join(base, 'kokoro.onnx')), os.environ.get('VOICES', os.path.join(base, 'voices.bin')))
    voice_id = story.get('voice', 'am_michael'); rng = np.random.default_rng(story.get('seed', 7)); bed = story.get('music')
    grid = bed in REF; P = REF[bed]['period'] if grid else 0.43; sp0 = story.get('speed', 0.93)
    synth = lambda t, sp: resample_poly(np.asarray(k.create(t, voice=voice_id, speed=sp, lang='en-us')[0], np.float32), SR, 24000).astype(np.float32)
    auds = []; slots = []
    for t in LINES:
        a = synth(t, sp0); d = len(a) / SR
        if grid:   # Zeile auf ein 2-Beat-Raster einpassen (Tempo der Story = Tempo der Musik)
            slot = max(2, round((d + 0.45) / (2 * P))) * 2 * P; tgt = slot - 0.45
            sp = float(np.clip(sp0 * d / tgt, 0.88, 1.08))
            if abs(sp - sp0) > 0.012:
                a2 = synth(t, sp)
                if len(a2) / SR <= slot - 0.2: a = a2
            d = len(a) / SR
            while d > slot - 0.2: slot += 2 * P
        else:
            slot = d + 0.55
        auds.append(a); slots.append(slot)
    t = (3 * P) if grid else 1.2; starts = []; ends = []
    for i, a in enumerate(auds):
        d = len(a) / SR; starts.append(t); ends.append(t + d); t += slots[i]
    last_choice = beats[-1]['shots'][0].get('type') == 'choice'
    total = ends[-1] + (3.6 if last_choice else 1.2)
    if not (min_s <= total <= max_s):
        raise SystemExit(f'LAENGE {total:.0f}s ausserhalb {min_s}-{max_s}s: ' + ('Beats ergaenzen (je ca. 4,5 s)' if total < min_s else 'Beats kuerzen'))
    n = int(total * SR); tt = np.arange(n) / SR
    voice = np.zeros(n, np.float32)
    for a, s in zip(auds, starts): i = int(s * SR); voice[i:i + len(a)] += a[:max(0, n - i)]
    # Schnitte: genau 1 Beat vor dem Sprechbeginn (bei ref-Betten auf dem Raster)
    cuts = [0.0] + [starts[i] - (P if grid else 0.55) for i in range(1, nB)]
    if grid: cuts = [round(c / P) * P for c in cuts]

    def reverb(sig, decay=2.4, mix=0.3, hp=150):
        L = int(decay * SR); ir = rng.standard_normal(L) * np.exp(-np.arange(L) / SR * (6.0 / decay)); ir = sosfilt(butter(2, hp, 'highpass', fs=SR, output='sos'), ir)
        ir /= np.sqrt((ir ** 2).sum()); return sig * (1 - mix) + fftconvolve(sig, ir)[:len(sig)] * mix * 2.0
    voice_fx = reverb(voice, 1.1, 0.12); voice_fx = voice_fx / (np.abs(voice_fx).max() + 1e-9) * 0.85
    env = np.abs(voice); env = sosfilt(butter(2, 6, 'lowpass', fs=SR, output='sos'), env); env = np.clip(env / (env.max() + 1e-9) * 3.0, 0, 1)
    fx = None
    if grid:
        # Dramaturgie: Wendepunkt (turn) und Hoehepunkt (climax) der Story -> Drops der Musik, Schlussfrage -> Schluss-Treffer
        turn = int(story.get('turn', round(0.42 * nB))); climax = int(story.get('climax', max(turn + 2, nB - 6))); fin_i = nB - 1 if last_choice else nB - 1
        nb = lambda i: int(round(cuts[i] / P))
        ev = {'open': nb(1) if nB > 1 else 8}; last = ev['open']
        for k_, b_, gap in (('turn', nb(min(turn, nB - 1)), 8), ('climax', nb(min(climax, nB - 1)), 14)):
            if b_ >= last + gap: ev[k_] = b_; last = b_
        ev['final'] = max(nb(fin_i), last + 8)
        arr, energy, hits = arrange(bed, ev, int(total / P) + 2)
        music = np.zeros(n); m_ = arr[:n]; music[:len(m_)] = m_
        fx = dict(P=P, hits=[[b_ * P, nm, ld * P] for b_, nm, ld in hits], energy=[float(v) for v in energy])
    else:
        R = ROOTS.get(bed, 59); mid = lambda m: 440 * 2 ** ((m - 69) / 12); BEAT = 0.43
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
        pulse = np.zeros(n); nb_ = int(total / BEAT); L = int(0.35 * SR); x = np.arange(L) / SR
        thump = np.sin(2 * np.pi * (52 * x + 26 * (1 - np.exp(-30 * x)) / 30)) * np.exp(-x * 11)
        for b in range(nb_):
            i = int(b * BEAT * SR)
            if i + L < n: pulse[i:i + L] += thump * (0.55 if b % 4 == 0 else 0.22)
        music = drone * 0.30 + pad * 0.75 + pulse * 0.60
    music *= np.minimum(1, tt / 0.3) * np.minimum(1, (total - tt) / (1.0 if grid else 2.2))
    duck = 0.40 if grid else 0.42
    music *= (1 - duck * env); music = music / (np.abs(music).max() + 1e-9) * 0.62
    if grid:  # Musik ca. 6 dB unter der Stimme (vorher 10 dB), solange gesprochen wird
        sp = env > 0.5
        if sp.sum() > SR: music *= 0.50 * np.sqrt((voice_fx[sp] ** 2).mean()) / (np.sqrt((music[sp] ** 2).mean()) + 1e-9)
    mix = music * (1.0 if grid else 0.9) + voice_fx; mix = np.tanh(mix * 1.15) / np.tanh(1.15); mix = mix / np.abs(mix).max() * 0.92
    sf.write(os.path.join(outdir, 'mix.wav'), mix.astype(np.float32), SR)
    json.dump(dict(starts=starts, ends=ends, lines=LINES, total=total, beat=P, cuts=cuts, fx=fx), open(os.path.join(outdir, 'timeline.json'), 'w'))
    return total
