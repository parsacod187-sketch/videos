"""Prueft Story-JSONs VOR dem Rendern: python3 tools/check_story.py stories/a.json [b.json c.json]
FEHLER = Exit 1 (gen2.py bricht damit ab), HINWEIS = verbesserungswuerdig. Mehrere Dateien = zusaetzlich Vergleich der Tagesmischung."""
import json, os, re, subprocess, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'engine2'))
SUN = ('day', 'dawn')


def words(s): return re.findall(r"[\w'’-]+", s.lower())


def check(path):
    import scenes2 as S, art
    st = json.load(open(path)); err, hint = [], []; beats = st.get('beats', [])
    for k in ('title', 'description', 'tags', 'ig_caption', 'topic', 'pill', 'pill_sub'):
        if not st.get(k): err.append(f'Feld "{k}" fehlt')
    if not st.get('title', '').endswith('#shorts') or len(st.get('title', '')) > 100: err.append('title muss auf #shorts enden und hoechstens 100 Zeichen haben')
    if (len(beats), st.get('turn'), st.get('climax'), st.get('music')) != (15, 6, 11, 'ref_b'): err.append('Format: 15 Beats, turn 6, climax 11, music ref_b')
    kinds = []; props = {}
    for i, b in enumerate(beats):
        n = len(b['line'].split()); w = words(b['line'])
        if i == 0 and n > 12: err.append(f'Hook hat {n} Woerter (max. 12)')
        if 0 < i < 14 and n > 10: hint.append(f'Beat {i}: {n} Woerter (Ziel max. 10)')
        for k in b.get('keys', []):
            if k.lower() not in [x.strip('.,?!:;"').lower() for x in b['line'].split()]: hint.append(f'Beat {i}: Schluesselwort "{k}" steht so nicht im Satz, wird nicht gelb')
        for sh in b['shots']:
            t = sh.get('type'); kinds.append((i, t))
            for key, ok in (('type', S.KINDS), ('env', art.ENVS), ('light', S.LIGHTCOL), ('time', S.AMBIENT), ('char', S.CHARS), ('emotion', S.EMO), ('prop', art.PROPS), ('obj', art.PROPS)):
                v = sh.get(key)
                if v is not None and v not in ok: err.append(f'Beat {i}: {key} "{v}" gibt es nicht. Moeglich: {", ".join(ok)}')
            for g in (lambda x: x if isinstance(x, list) else [x])(sh.get('gaze', 'center')):
                if g not in S.GAZE: err.append(f'Beat {i}: gaze "{g}" gibt es nicht')
            if t == 'prop':
                if not sh.get('prop'): err.append(f'Beat {i}: prop-Shot ohne prop')
                else: props[sh['prop']] = props.get(sh['prop'], 0) + 1
            if t == 'face' and 'env' not in sh: hint.append(f'Beat {i}: face ohne env, Hintergrund ist dann die Kapelle')
            if sh.get('light') in SUN and sh.get('time') and sh['time'] != sh['light']: hint.append(f'Beat {i}: light {sh["light"]} passt nicht zu time {sh["time"]}')
            if sh.get('time') == 'day' and sh.get('light') in ('moon', None) and t != 'choice': hint.append(f'Beat {i}: Tagesszene ohne light "day"')
    for (i, a), (j, b) in zip(kinds, kinds[1:]):
        if a == b and i != j: hint.append(f'Beat {i} und {j}: zweimal "{a}" hintereinander')
    f = [i for i, t in kinds if t == 'face']
    hint += [f'Gesichter in Beat {a} und {b} zu dicht (hoechstens jeder 3. Beat)' for a, b in zip(f, f[1:]) if b - a < 3]
    hint += [f'Gegenstand "{p}" kommt {n}x vor (max. 2)' for p, n in props.items() if n > 2]
    if beats:
        last = beats[-1]['shots'][0]
        if last.get('type') != 'choice' or not all(len(last.get(k, [])) == 2 for k in 'ab'): err.append('Letzter Beat muss ein choice-Shot mit a und b [Titel, Untertitel] sein')
        elif not all(last[k][0].lower() in st.get('ig_caption', '').lower() and last[k][0].lower() in st.get('description', '').lower() for k in 'ab'): hint.append('Die beiden Antworten der choice-Karte stehen nicht beide in description und ig_caption')
        if len(beats[0]['shots']) < 2: hint.append('Hook hat nur ein Bild: 2-3 Shots in Beat 0 halten Zuschauer besser (Hook steht 6-9 s)')
    vf = st.get('voice_files', {}).get('0')
    if not vf: hint.append('keine voice_files, Hook wird mit Kokoro gesprochen')
    else:
        p = os.path.join(ROOT, 'engine2', vf); r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True)
        if r.returncode: err.append(f'Hook-Stimme {vf} fehlt oder ist kaputt')
        elif float(r.stdout) > 6.5: hint.append(f'Hook-Stimme ist {float(r.stdout):.1f} s lang (Ziel unter 6,5 s)')
    me = os.path.basename(path)[:10]; w = set(words(st.get('topic', ''))) - set('a an the of to and is in on by for fictional moral choice inspired real history characters'.split())
    for t in json.load(open(os.path.join(ROOT, 'system', 'topics.json'))):
        o = set(words(t['topic']))
        if t['date'] != me and w and len(w & o) / len(w) > 0.45: hint.append(f'Thema aehnelt {t["date"]}: {t["topic"]}')
    return st, err, hint, props


if __name__ == '__main__':
    bad = 0; day = []
    for p in sys.argv[1:]:
        st, err, hint, props = check(p); bad += bool(err); day.append((os.path.basename(p), {s['env'] for b in st['beats'] for s in b['shots'] if 'env' in s}, set(props)))
        print(f'{"STORY FEHLER" if err else "STORY OK"}: {p}'); [print('  FEHLER ', e) for e in err]; [print('  HINWEIS', h) for h in hint]
    for i, (a, ea, pa) in enumerate(day):
        for b, eb, pb in day[i + 1:]:
            if ea & eb: print(f'  HINWEIS {a} und {b}: gleiche Umgebung {", ".join(sorted(ea & eb))}')
            if len(pa & pb) > 1: print(f'  HINWEIS {a} und {b}: gleiche Gegenstaende {", ".join(sorted(pa & pb))}')
    sys.exit(1 if bad else 0)
