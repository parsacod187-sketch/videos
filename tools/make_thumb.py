"""Vorschaubild fuer ein langes Video (1280x720 JPG, unter 2 MB), vollautomatisch.
Aufruf: python3 tools/make_thumb.py town/stories/<slug>.json <video.mp4> <work-ordner> [Ausgabe.jpg]
Story-Feld thumb=dict(line='Anfang der Zeile', text='MAX 3 WOERTER', dt=0.6, color='#ffd23f'); ohne Feld: letzte Zeile mit Ausruf/Wendung wird nicht geraten,
sondern die Zeile twist=Index genommen. Wirkung: grosses Gesicht, dicker Text oben, gelbe Schrift mit schwarzem Rand."""
import json, subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
story, mp4, work = sys.argv[1:4]; st = json.load(open(story)); tl = json.load(open(work + '/timeline.json'))
cfg = st.get('thumb', {}); lines = st['lines']
idx = next((i for i, l in enumerate(lines) if cfg.get('line') and l['say'].startswith(cfg['line'])), st.get('twist', 0))
first = sum(len(l['shots']) for l in lines[:idx]); sh = tl['shots'][first]; t = sh['t0'] + cfg.get('dt', .5)
out = sys.argv[4] if len(sys.argv) > 4 else os.path.join(os.path.dirname(__file__), '..', 'town', 'thumbs', os.path.basename(story).replace('.json', '.jpg'))
if st.get('engine') == 'flat': # eigenes Standbild ohne Untertitel und Zaehler; thumb['shot'] = eigens gebaute Einstellung
    import tempfile; w = tempfile.mkdtemp(); q = dict(cfg.get('shot') or sh['shot']); [q.pop(k, None) for k in ('hud', 'big', 'flash', 'shake', 'vignette')]; q['cam'] = {**(q['cam'] if isinstance(q.get('cam'), dict) else {'p': q.get('cam', 'mid')}), 'move': 'none'}
    json.dump(json.load(open(work + '/story.json')), open(w + '/story.json', 'w')); json.dump(dict(total=3, shots=[dict(t0=0, t1=3, shot={**q, 'big': {'text': '', 't': 99}}, who='-', talkEnd=0)], words=[], mouth=[]), open(w + '/timeline.json', 'w'))
    subprocess.run(['node', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'town', 'render.js'), w, 'preview'], check=True); Image.open(w + '/pv/000.jpg').save('/tmp/_thumb.png'); cfg['zoom'] = cfg.get('zoom', 1.0)
else: subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', f'{t:.2f}', '-i', mp4, '-frames:v', '1', '/tmp/_thumb.png'], check=True)
im = Image.open('/tmp/_thumb.png').convert('RGB'); W, H = im.size; z = cfg.get('zoom', 1.22)  # Zoom schneidet die Untertitel unten weg
cw, ch = W / z, H / z; x0 = (W - cw) / 2 + cfg.get('dx', 0) * W; y0 = H * .02 if z > 1.02 else 0; im = im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((1280, 720), Image.LANCZOS)
im = ImageEnhance.Color(im).enhance(1.25); im = ImageEnhance.Contrast(im).enhance(1.08)
text = cfg.get('text', 'WHAT HAPPENED?').upper(); words = text.split(); assert len(words) <= 4, 'hoechstens 3-4 Woerter'
d = ImageDraw.Draw(im); fp = os.path.join(os.path.dirname(__file__), '..', 'town', 'vendor', 'lilita-one.ttf')
size = 190
while True:
    f = ImageFont.truetype(fp, size); w = d.textlength(text, font=f)
    if w <= 1180 or size < 80: break
    size -= 6
d.text((640, 20 + size * .05), text, font=f, fill=cfg.get('color', '#ffd23f'), anchor='ma', stroke_width=max(8, size // 14), stroke_fill='#111111')
im.save(out, quality=88); print(out, os.path.getsize(out) // 1024, 'KB', f'Bild bei {t:.1f}s (Zeile {idx})')
