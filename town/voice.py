"""Erzaehlstimme mit Stimmung (Pocket TTS, lokal, kostenlos, Gewichte CC-BY-4.0 Kyutai). Aktiv in make.py seit 2027-01-02 (TOWN_VOICE=alt schaltet auf die alte Stimme zurueck).
perform(text, voice, mood): Stimmung kommt ueber eine passend gespielte Referenz; jede Aufnahme wird per Spracherkennung geprueft und bei Fehlern wiederholt."""
import os, re, sys, glob, difflib, subprocess, tarfile, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import audio as A, check as C
SR = 24000; N = 'sherpa-onnx-pocket-tts-int8-2026-01-26'; _T = _R = None; _REF = {}
MOOD = {  # Referenztext, Tempo, Tonhoehe der Referenz, Lautstaerke
 'joy': ("Oh my gosh, you will not believe this! It was amazing! Everybody was dancing, and laughing, and I just started screaming! Yes! Yes! Best day ever!", 1.12, 1.06, 1.1),
 'fear': ("Shh. Listen to me. I think something is out there, and it is coming closer. Please stay quiet, and do not move at all.", .9, .97, .74),
 'sad': ("I miss him. I really do. I should have called. I should have said something. And now the house is so quiet.", .84, .97, .84),
 'tell': ("So, let me tell you what happened next. It was a normal day, or so I thought. And then, well, things got a little strange.", 1.02, 1.0, 1.0),
 'wow': ("Wait, what? No way! You have got to see this! I am not even kidding! This is the craziest thing I have ever seen!", 1.1, 1.05, 1.08),
 'sly': ("Oh, I had a plan. A very good plan. Nobody was going to stop me this time. Trust me.", .98, .99, .98),
 'angry': ("Are you serious right now? I told you to stop it! That is mine! Give it back, right now!", 1.06, 1.02, 1.08),
 'warm': ("Hey, it's okay. Come here. I'm so happy you came. Sit down with me, and tell me everything.", .92, .99, .94)}
def engine():
    global _T
    if _T: return _T
    import sherpa_onnx as s; m = os.path.join(H, '..', 'engine', 'models'); d = os.path.join(m, N) + '/'
    if not os.path.exists(d + 'vocab.json'):
        f = d[:-1] + '.tar.bz2'; subprocess.run(['curl', '-sfL', '-o', f, f'https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/{N}.tar.bz2'], check=True); tarfile.open(f).extractall(m, filter='data'); os.remove(f)
    p = s.OfflineTtsPocketModelConfig(lm_flow=d + 'lm_flow.int8.onnx', lm_main=d + 'lm_main.int8.onnx', encoder=d + 'encoder.onnx', decoder=d + 'decoder.int8.onnx', text_conditioner=d + 'text_conditioner.onnx', vocab_json=d + 'vocab.json', token_scores_json=d + 'token_scores.json')
    _T = s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(pocket=p, num_threads=2))); return _T
def heard(x, text):
    global _R; import librosa; _R = _R or C.model(); st = _R.create_stream(); st.accept_waveform(16000, librosa.resample(x, orig_sr=SR, target_sr=16000)); _R.decode_stream(st)
    a, b = C.norm(text), C.norm(st.result.text)
    if len(a) <= 3: return 1.0 if difflib.SequenceMatcher(None, ''.join(a), ''.join(b)).ratio() >= .6 and len(x) / SR < .5 + .45 * len(a) else 0.0 # kurze Ausrufe: lautlich vergleichen
    return difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()
FACE = dict(happy='joy', laugh='joy', love='warm', sad='sad', cry='sad', scared='fear', frozen='fear', evil='fear', smug='sly', angry='angry', neutral='tell', sleepy='tell')
def mood_of(l, i, n):
    """Stimmung einer Zeile: Feld mood in der Zeile, sonst aus Gesicht und Szene der ersten Einstellung."""
    if l.get('mood'): return l['mood']
    s = l['shots'][0]; a = s.get('actors') or [{}]; f = next((x.get('face') for x in a if x.get('c') == l.get('who', 'me')), a[0].get('face')) or 'neutral'; f = f[-1] if isinstance(f, list) else f; dark = s.get('time') in ('night', 'spooky')
    if i == 0: return 'wow'
    if f == 'shock': return 'fear' if dark else 'wow'
    return FACE.get(f, 'tell')
def split(y, sents):
    """Satzgrenzen an den Atempausen finden -> [(von, bis, Satz)]"""
    h = 240; e = np.sqrt(np.convolve(y ** 2, np.ones(480) / 480, 'same'))[::h]; q = e < .012; gaps = []; i = 0; D = len(y) / SR
    while i < len(q):
        if q[i]:
            j = i
            while j < len(q) and q[j]: j += 1
            if j - i >= 6 and i > 3 and j < len(q) - 3: gaps.append((i * h / SR, j * h / SR))
            i = j
        else: i += 1
    w = np.cumsum([len(x) + 4 for x in sents]); B = [0.]; out = []; 
    for k in range(len(sents) - 1):
        ex = D * w[k] / w[-1]; g = [x for x in gaps if x[0] > B[-1] + .15]; b = min(g, key=lambda x: abs((x[0] + x[1]) / 2 - ex) - 1.2 * (x[1] - x[0])) if g else None
        if b and abs((b[0] + b[1]) / 2 - ex) < 1.2: out.append((B[-1], b[0], sents[k])); B.append(b[1])
        else: ex = max(ex, B[-1] + .2); out.append((B[-1], ex, sents[k])); B.append(ex)
    return out + [(B[-1], max(D, B[-1] + .1), sents[-1])]
def perform(text, voice, mood, pitch=1.0, takes=5):
    import sherpa_onnx as s, hashlib; d = os.environ.get('TTS_CACHE', '/tmp/tts_cache'); os.makedirs(d, exist_ok=True); rt, sp, pi, gain = MOOD[mood]; key = f"{d}/v2_{hashlib.md5(repr((text, voice, pitch, MOOD[mood])).encode()).hexdigest()}.npy"
    if os.path.exists(key): return np.load(key), 1.0, 0
    rk = (voice, mood, pitch)
    if rk not in _REF: _REF[rk] = A._tts(rt, voice, sp, pi * pitch)
    best = (-1, None); lim = 1.6 + len(text) * .105
    for k in range(takes):
        g = s.GenerationConfig(); g.reference_audio = _REF[rk]; g.reference_sample_rate = SR; g.num_steps = 8
        r = engine().generate(text if k < 2 else text.replace('...', ','), g); y = np.array(r.samples, np.float32); i = np.where(np.abs(y) > .01)[0]
        if not len(i): continue
        y = y[max(0, i[0] - 720):i[-1] + 1200]; q = heard(y, text) - (.3 if len(y) / SR > lim else 0)
        if q > best[0]: best = (q, y)
        if q >= .93: break
    q, y = best
    if y is None or q < .75: return None, q, k + 1
    y = y / np.sqrt((y[np.abs(y) > .02] ** 2).mean()) * .13 * gain; y[:240] *= np.linspace(0, 1, 240); y[-480:] *= np.linspace(1, 0, 480); np.save(key, y); return y, q, k + 1
def say(text, voice, speed, pitch, mood):
    """Wie audio.say, aber die ganze Zeile am Stueck und in der Stimmung der Szene. Notfalls alte Stimme."""
    import hashlib; mk = f"{os.environ.get('TTS_CACHE', '/tmp/tts_cache')}/alt_{hashlib.md5(repr((text, voice, mood, pitch)).encode()).hexdigest()}"
    if os.path.exists(mk): return A.say(text, voice, speed, pitch)
    y, q, k = perform(text, voice, mood, pitch)
    if y is None: # einmal gescheitert: Entscheidung merken, sonst aendert sich der Ton bei jedem Neustart und alles rendert neu
        import hashlib; open(f"{os.environ.get('TTS_CACHE', '/tmp/tts_cache')}/alt_{hashlib.md5(repr((text, voice, mood, pitch)).encode()).hexdigest()}", 'w').close(); print('HINWEIS alte Stimme fuer:', text[:50]); return A.say(text, voice, speed, pitch)
    return y, split(y, [x.strip() for x in re.findall(r'[^.!?]+[.!?]+["\']?|[^.!?]+$', text) if re.search(r'\w', x)])
