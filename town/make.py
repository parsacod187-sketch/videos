"""Video aus einer Story bauen:
  python3 town/make.py town/stories/<slug>.json --preview   -> Pruefung + Ton + Vorschaubild out/<slug>_town/preview.jpg
  python3 town/make.py town/stories/<slug>.json             -> out/<slug>.mp4 (1080x1920, 30 fps)"""
import json, os, re, subprocess, sys, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import audio as A
FPS = 30; NAR = {'voice': 'af_heart', 'pitch': 1.04, 'speed': 1.12}
COL = {'me': '#ffffff'}; PALC = ['#ffe14a', '#7de3ff', '#ff9ec4', '#9dff8a']
def models():
    d = os.path.join(HERE, '..', 'engine', 'models'); os.makedirs(d, exist_ok=True)
    for f, u in (('kokoro.onnx', 'kokoro-v1.0.onnx'), ('voices.bin', 'voices-v1.0.bin')):
        p = os.path.join(d, f)
        if not os.path.exists(p) or os.path.getsize(p) < 1e6: subprocess.run(['curl', '-sL', '-o', p, 'https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/' + u], check=True)
def check(st, names):
    e, h = [], []; L = st['lines']; cast = st['cast']
    for k in ('title', 'description', 'tags', 'caption', 'topic', 'mood', 'twist'):
        if k not in st: e.append(f'Feld {k} fehlt')
    town = st.get('series', 'town') == 'town'
    if town and st.get('format') != 'long' and 'in this town' not in ' '.join(l['say'].lower() for l in L[:3]): e.append('"In this town" muss in den ersten drei Zeilen vorkommen')
    long = st.get('format') == 'long'
    if town and not long and not L[0]['say'].lower().startswith('in this town'): e.append('Zeile 0 muss mit "In this town," beginnen')
    if not (70 if long else 8) <= len(L) <= (260 if long else 32): e.append(f'{len(L)} Zeilen (kurz 8-32, lang 70-260)')
    if not long and not .4 <= st.get('twist', 0) / len(L) <= .9: h.append('twist (Zeilen-Index) sollte in der zweiten Haelfte liegen')
    if re.search(r'roblox|minecraft|fortnite|lego', json.dumps(st), re.I): e.append('Fremder Markenname in Story, Titel oder Tags')
    prev = None
    for i, l in enumerate(L):
        n = len(l['say'].split())
        if n > 16: h.append(f'Zeile {i}: {n} Woerter, besser teilen')
        if l.get('who', 'me') not in cast: e.append(f'Zeile {i}: who "{l["who"]}" nicht in cast')
        if not l.get('shots'): e.append(f'Zeile {i}: keine shots'); continue
        for s in l['shots']:
            c = s.get('cam', 'full'); c = c if isinstance(c, str) else c.get('p', 'full')
            for v, ok, nm in ((s.get('set', 'street'), names['sets'], 'set'), (c, names['cams'], 'cam'), (s.get('time'), names['times'], 'time'), *((q, names['fx'], 'fx') for q in (s['fx'] if isinstance(s.get('fx'), list) else [s.get('fx')]))):
                if v is not None and v not in ok: e.append(f'Zeile {i}: {nm} "{v}" unbekannt, moeglich: {ok}')
            for a in s.get('actors', []):
                if a['c'] not in cast: e.append(f'Zeile {i}: Figur "{a["c"]}" nicht in cast')
                for f in (a['face'] if isinstance(a.get('face'), list) else [a.get('face', 'happy')]):
                    if f not in names['faces']: e.append(f'Zeile {i}: face "{f}" unbekannt, moeglich: {names["faces"]}')
            for o in s.get('objs', []) + [a['hold'] if isinstance(a['hold'], dict) else {'o': a['hold']} for a in s.get('actors', []) if a.get('hold')]:
                if o['o'] not in names['objs']: e.append(f'Zeile {i}: Objekt "{o["o"]}" unbekannt, moeglich: {names["objs"]}')
            for x in s.get('sfx', []):
                if (x if isinstance(x, str) else x[0]) not in A.SFX: e.append(f'Zeile {i}: sfx {x} unbekannt, moeglich: {list(A.SFX)}')
            k = json.dumps([s.get('set'), s.get('cam'), [a['c'] for a in s.get('actors', [])]])
            if k == prev: h.append(f'Zeile {i}: gleiche Einstellung wie davor, Kamera oder Ort wechseln')
            prev = k
    return e, h
def build(st, work):
    t = .12; parts = []; shots = []; words = []; fx = []; cols = {'me': '#ffffff'}
    V = None if os.environ.get('TOWN_VOICE') == 'alt' else __import__('voice')
    for li, l in enumerate(st['lines']):
        who = l.get('who', 'me'); v = {**NAR, **st.get('narrator', {})} if who == 'me' else {'voice': 'am_michael', 'pitch': 1, 'speed': 1.1, **st['cast'][who].get('voice', {})}
        cols.setdefault(who, PALC[(len(cols) - 1) % 4]); tx = l.get('spoken', l['say']); sp_ = l.get('speed', v['speed']); x, sen = V.say(tx, v['voice'], sp_, v['pitch'], V.mood_of(l, li, len(st['lines']))) if V else A.say(tx, v['voice'], sp_, v['pitch']); x = x * l.get('gain', 1); pre = l.get('pre', 0); d = len(x) / A.SR; t0 = t; ts = t + pre; parts.append((ts, x)); end = ts + d + l.get('post', .1)
        sp = [q.strip() for q in re.findall(r'[^.!?]+[.!?]+["\']?|[^.!?]+$', l['say']) if re.search(r'\w', q)]; seg = [(a, b, q) for (a, b, _), q in zip(sen, sp)] if len(sp) == len(sen) else [(0, d, l['say'])]
        for a, b, q in seg: # Untertitel je Satz genau auf den Ton gelegt
            ws = A.split_words(q.upper()); wt = np.array([len(w) + 1.5 + (1 if w[-1] in '.,!?' else 0) for w in ws], float); c = np.concatenate([[0], np.cumsum(wt)]) / wt.sum()
            words += [dict(w=re.sub(r'[",]', '', w), t0=ts + a + (b - a) * c[i], t1=ts + a + (b - a) * c[i + 1] + (.05 if i == len(ws) - 1 else 0), col=cols[who]) for i, w in enumerate(ws)]
        W = [s.get('w', 1) for s in l['shots']]; a = t0
        for s, w in zip(l['shots'], W):
            b = a + (end - t0) * w / sum(W); shots.append(dict(t0=a, t1=b, shot=s, who=who, talkEnd=ts + d)); fx += [(a + (0 if isinstance(q, str) else q[1]), q if isinstance(q, str) else q[0], 1 if isinstance(q, str) or len(q) < 3 else q[2]) for q in s.get('sfx', [])]; a = b
        l['_t'] = (t0, end); t = end
    total = t + .55; shots[0]['t0'] = 0; shots[-1]['t1'] = total; n = int(total * A.SR); vo = np.zeros(n + A.SR * 3); se = np.zeros_like(vo)
    for ts, x in parts: i = int(ts * A.SR); vo[i:i + len(x)] += x
    for ts, nm, g in fx: x = A.SFX[nm](); i = int(ts * A.SR); x = x[:max(0, len(se) - i)]; se[i:i + len(x)] += x * g
    L = st['lines']; mu = A.music(total, st['mood'], [(L[i]['_t'][0], m) for i, m in st.get('music_changes', [])], [(L[i]['_t'][0] - .05, L[i]['_t'][1]) for i in st.get('silence', [])]); mu = np.concatenate([mu, np.zeros(A.SR * 3)])[:len(vo)]
    e = np.convolve(np.abs(vo), np.ones(2400) / 2400, 'same'); duck = 1 / (1 + 6 * e); mix = (vo + .20 * se + .24 * mu * duck)[:n]; f = int(.35 * A.SR); mix[-f:] *= np.linspace(1, 0, f)
    mix = np.tanh(mix * 1.5) / np.tanh(1.5); mix *= .89 / np.abs(mix).max(); sf.write(work + '/mix.wav', mix.astype(np.float32), A.SR); q = int(A.SR / 30); ev = np.abs(vo[:n // q * q]).reshape(-1, q).mean(1); mouth = [round(float(z), 2) for z in np.clip(ev / max(1e-6, np.percentile(ev[ev > .004], 70)), 0, 1)]; json.dump(dict(total=total, shots=shots, words=words, mouth=mouth), open(work + '/timeline.json', 'w')); return total
def main():
    p = os.path.abspath(sys.argv[1]); st = json.load(open(p)); st['cast'] = {**json.load(open(HERE + '/cast.json')), **st.get('cast', {})}; slug = os.path.splitext(os.path.basename(p))[0]; out = os.path.abspath(os.environ.get('OUT', 'out')); work = f'{out}/{slug}_town'; os.makedirs(work, exist_ok=True); models()
    json.dump(st, open(work + '/story.json', 'w')); tlp = work + '/timeline.json'
    if not os.path.exists(tlp): json.dump({}, open(tlp, 'w'))
    node = ['node', HERE + '/render.js', work]; names = json.loads(subprocess.run(node + ['names'], capture_output=True, text=True, check=True).stdout.strip().splitlines()[-1]); err, hint = check(st, names)
    for x in hint: print('HINWEIS', x)
    if err: sys.exit('STORY FEHLER\n' + '\n'.join(err))
    total = build(st, work); print(f'STORY OK, {total:.1f} s, {len(st["lines"])} Zeilen')
    if '{CHAPTERS}' in st['description']: # Kapitelmarken aus den echten Zeiten
        M = [(0, st.get('chapter0', 'The rule I broke'))] + [(l['_t'][0], l['say'].rstrip('.')) for l in st['lines'] if re.match(r'(Night|Stop|Day|Year|Level|Week|Month|Round|Part) \w+\.$', l['say'])]; raw = json.load(open(p)); raw['description'] = st['description'].replace('{CHAPTERS}', 'Chapters\n' + '\n'.join(f'{int(t) // 60}:{int(t) % 60:02d} {n}' for t, n in M)); json.dump(raw, open(p, 'w'), indent=1, ensure_ascii=False)
    lo, hi = {'long': (300, 1400), 'meme': (18, 58)}.get(st.get('format'), (20, 75))
    if not lo <= total <= hi: sys.exit(f'LAENGE {total:.0f}s (Ziel {lo}-{hi}): Zeilen ergaenzen oder kuerzen')
    au = json.loads(subprocess.run(node + ['audit'], capture_output=True, text=True, check=True).stdout.strip().splitlines()[-1]); ln = []; [ln.extend([i] * len(l['shots'])) for i, l in enumerate(st['lines'])]
    for i, b in au: print(f'BILDFEHLER Zeile {ln[i]} (Einstellung {i}): ' + '; '.join(b) + f'  | "{st["lines"][ln[i]]["say"][:50]}"')
    print('BILD OK' if not au else f'{len(au)} Einstellungen mit Bildfehlern')
    if au and '--preview' not in sys.argv: sys.exit('Erst Bildfehler beheben')
    if '--preview' in sys.argv:
        subprocess.run(['rm', '-rf', work + '/pv']); subprocess.run(node + ['preview'], check=True); subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', work + '/pv/%03d.jpg', '-vf', 'scale=480:-1,tile=5x8' if st.get('format') == 'long' else 'scale=240:-1,tile=8x5', work + '/preview%d.jpg'], check=True); return print(work + '/preview1.jpg')
    FPS = 24 if st.get('format') == 'long' else 30; nf = int(total * FPS); import hashlib, concurrent.futures as cf # in Stuecken, nach Abbruch einfach denselben Befehl noch einmal starten
    sig = hashlib.md5(json.dumps([st['cast'], st.get('format')]).encode() + b''.join(open(x, 'rb').read() for x in (tlp, HERE + ('/flat.js' if st.get('engine') == 'flat' else '/town.js')))).hexdigest()[:10]; C = [(a, min(a + 360, nf)) for a in range(0, nf, 360)]
    def part(c):
        o = f'{work}/c_{sig}_{c[0]:06d}.mp4'
        if not os.path.exists(o): 
            if subprocess.run(node + [str(c[0]), str(c[1]), o + '.tmp.mp4'], stdout=subprocess.DEVNULL).returncode: return None
            os.rename(o + '.tmp.mp4', o); print('Stueck', c, 'fertig', flush=True)
        return o
    with cf.ThreadPoolExecutor(2) as ex: P = list(ex.map(part, C))
    if None in P: sys.exit('Render fehlgeschlagen')
    open(work + '/l.txt', 'w').write(''.join(f'file {os.path.basename(q)}\n' for q in P)); subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-i', work + '/l.txt', '-i', work + '/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', f'{out}/{slug}.mp4'], check=True)
    f = f'{out}/{slug}.mp4'
    if os.path.getsize(f) > 90e6: # GitHub nimmt hoechstens 100 MB: mit passender Datenrate neu packen
        br = int(86e6 * 8 / total / 1000) - 170; subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', f, '-c:v', 'libx264', '-preset', 'veryfast', '-tune', 'animation', '-crf', '21', '-maxrate', f'{br}k', '-bufsize', f'{br * 3}k', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', f + '.klein.mp4'], check=True); os.rename(f + '.klein.mp4', f); print('neu gepackt auf', os.path.getsize(f) // 1000000, 'MB')
    tp = HERE + '/topics.json'; T = json.load(open(tp)) if os.path.exists(tp) else []
    if slug not in [x['slug'] for x in T]: T.append(dict(slug=slug, title=st['title'], topic=st['topic'])); json.dump(T, open(tp, 'w'), indent=1, ensure_ascii=False)
    print('fertig', f'{out}/{slug}.mp4')
if __name__ == '__main__': main()
