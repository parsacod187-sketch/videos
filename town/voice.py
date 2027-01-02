"""Erzaehlstimme mit Stimmung (Pocket TTS, lokal, kostenlos, Gewichte CC-BY-4.0 Kyutai). NOCH NICHT in make.py aktiv, wartet auf Auswahl des Besitzers.
perform(text, voice, mood): Stimmung kommt ueber eine passend gespielte Referenz; jede Aufnahme wird per Spracherkennung geprueft und bei Fehlern wiederholt."""
import os, re, sys, glob, difflib, subprocess, tarfile, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import audio as A, check as C
SR = 24000; N = 'sherpa-onnx-pocket-tts-int8-2026-01-26'; _T = _R = None; _REF = {}
MOOD = {  # Referenztext, Tempo, Tonhoehe der Referenz, Lautstaerke
 'joy': ("Oh my gosh, you will not believe this! It was amazing! Everybody was dancing, and laughing, and I just started screaming! Yes! Yes! Best day ever!", 1.12, 1.06, 1.1),
 'fear': ("Shh. Listen to me. I think something is out there, and it is coming closer. Please stay quiet, and do not move at all.", .9, .97, .74),
 'sad': ("I miss him. I really do. I should have called. I should have said something. And now the house is so quiet.", .84, .97, .84),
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
    return difflib.SequenceMatcher(None, C.norm(text), C.norm(st.result.text), autojunk=False).ratio()
def perform(text, voice, mood, takes=5):
    import sherpa_onnx as s; rt, sp, pi, gain = MOOD[mood]; ref = _REF.setdefault((voice, mood), A._tts(rt, voice, sp, pi)); best = (-1, None)
    for k in range(takes):
        g = s.GenerationConfig(); g.reference_audio = ref; g.reference_sample_rate = SR; g.num_steps = 8
        r = engine().generate(text if k < 2 else text.replace('...', ','), g); y = np.array(r.samples, np.float32); i = np.where(np.abs(y) > .01)[0]
        if not len(i): continue
        y = y[max(0, i[0] - 1200):i[-1] + 2400]; q = heard(y, text)
        if q > best[0]: best = (q, y)
        if q >= .93: break
    q, y = best; return y / np.sqrt((y[np.abs(y) > .02] ** 2).mean()) * .13 * gain, q, k + 1
