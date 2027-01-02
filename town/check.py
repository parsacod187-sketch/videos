"""Endpruefung: python3 town/check.py town/stories/<slug>.json out/<slug>.mp4
Laenge, Bildformat, Lautheit, Stille-Luecken und per lokaler Spracherkennung (Whisper base.en), ob jede Zeile ueber Musik und Effekten verstaendlich ist. Exit 0 = OK."""
import difflib, json, os, re, subprocess, sys, tarfile, urllib.request, numpy as np
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine', 'models', 'asr'); N = 'sherpa-onnx-whisper-base.en'
def model():
    p = os.path.join(D, N)
    if not os.path.exists(p + '/base.en-tokens.txt'):
        os.makedirs(D, exist_ok=True); f = p + '.tar.bz2'; subprocess.run(['curl', '-sL', '-o', f, f'https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/{N}.tar.bz2'], check=True); tarfile.open(f).extractall(D, filter='data'); os.remove(f)
    import sherpa_onnx
    return sherpa_onnx.OfflineRecognizer.from_whisper(encoder=p + '/base.en-encoder.int8.onnx', decoder=p + '/base.en-decoder.int8.onnx', tokens=p + '/base.en-tokens.txt', num_threads=2)
_E = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(); _Z = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
def words(n): # Ziffern der Spracherkennung als Woerter vergleichen ("14" = "fourteen")
    n = int(n); return _E[n] if n < 20 else (_Z[n // 10] + (' ' + _E[n % 10] if n % 10 else '')) if n < 100 else (_E[n // 100] + ' hundred' + (' ' + words(n % 100) if n % 100 else '')) if n < 1000 else str(n)
norm = lambda s: re.sub(r"[^a-z0-9 ]", '', re.sub(r'\d+', lambda m: words(m.group()), s.lower().replace('-', ' ').replace(',', ' '))).split()
def main():
    st = json.load(open(sys.argv[1])); v = os.path.abspath(sys.argv[2]); slug = os.path.splitext(os.path.basename(v))[0]; tl = json.load(open(os.path.join(os.path.dirname(v), slug + '_town', 'timeline.json'))); bad = []; warn = []
    i = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,width,height,nb_frames:format=duration', '-of', 'json', v], capture_output=True, text=True, check=True).stdout); s = [x for x in i['streams'] if x['codec_type'] == 'video'][0]; dur = float(i['format']['duration'])
    F = st.get('format'); lo, hi = {'long': (300, 1400), 'meme': (18, 60)}.get(F, (20, 76))
    if (s['width'], s['height']) != ((1920, 1080) if F == 'long' else (1080, 1920)): bad.append('Bildformat')
    if not lo <= dur <= hi: bad.append(f'Laenge {dur:.1f}s')
    if abs(dur - tl['total']) > .3: bad.append(f'Bild/Ton-Laenge {dur:.1f} statt {tl["total"]:.1f}')
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', v, '-vn', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32); w = 800; r = np.sqrt((x[:len(x) // w * w].reshape(-1, w) ** 2).mean(1)); run = 0
    for k, q in enumerate(r[:-14]):
        run = run + 1 if q < .002 else 0
        if run == 24: bad.append(f'ueber 1,2 s Stille bei {k * .05:.1f}s')
    m = re.search(r'I:\s+(-?[\d.]+) LUFS', subprocess.run(['ffmpeg', '-nostats', '-i', v, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr.split('Summary')[-1]); lufs = float(m.group(1))
    if not -18 <= lufs <= -11: bad.append(f'Lautheit {lufs} LUFS')
    rec = model(); ends = []; t = {}
    for q in tl['shots']: t.setdefault(q['talkEnd'], [q['t0'], q['talkEnd']])
    L = list(t.values()); score = []
    for l, (a, b) in zip(st['lines'], L):
        z = rec.create_stream(); z.accept_waveform(16000, np.concatenate([np.zeros(4000, np.float32), x[int(a * 16000):int((b + .12) * 16000)], np.zeros(8000, np.float32)])); rec.decode_stream(z); h = norm(z.result.text); g = norm(l['say']); q = difflib.SequenceMatcher(None, ''.join(g), ''.join(h)).ratio(); score.append(q)
        if q < .7: warn.append(f'schlecht verstaendlich ({q:.2f}): "{l["say"]}" -> gehoert: "{z.result.text.strip()}"')
    if len(L) != len(st['lines']): bad.append('Zeilen und Zeitleiste passen nicht zusammen')
    if np.mean(score) < .85: bad.append(f'Sprache insgesamt schlecht verstaendlich ({np.mean(score):.2f})')
    [print('HINWEIS', q) for q in warn]; print('FEHLER: ' + '; '.join(bad) if bad else f'TOWN OK ({dur:.1f}s, {lufs} LUFS, Verstaendlichkeit {np.mean(score):.2f})'); sys.exit(bool(bad))
if __name__ == '__main__': main()
