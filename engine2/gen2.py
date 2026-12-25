"""Engine2 (neuer Stil). Aufruf:
  OUT=/home/claude/out python3 engine2/gen2.py stories/<slug>.json          -> out/<slug>.mp4 (60-150 s, 1080x1920)
  python3 engine2/gen2.py __preview__ stories/<slug>.json [out]           -> out/<slug>_work/preview.png (ein Bild je Beat)
Bricht VOR dem Rendern ab, wenn die Sprechzeit ausserhalb 60-150 s liegt."""
import json, os, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
FPS = 30


def ensure_models():
    base = os.path.join(HERE, '..', 'engine', 'models'); os.makedirs(base, exist_ok=True)
    for f, u in (('kokoro.onnx', 'https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx'),
                 ('voices.bin', 'https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin')):
        p = os.path.join(base, f)
        if not os.path.exists(p) or os.path.getsize(p) < 1e6: subprocess.run(['curl', '-sL', '-o', p, u], check=True)
        os.environ['KOKORO' if f == 'kokoro.onnx' else 'VOICES'] = p


def load(work, story_path):
    import scenes2
    story = json.load(open(story_path)); tl = json.load(open(os.path.join(work, 'timeline.json')))
    return scenes2.Movie(story, tl)


def render_part(work, story_path, a, b, outp):
    m = load(work, story_path)
    ff = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast',
                           '-crf', '23', '-maxrate', '3800k', '-bufsize', '7600k', '-g', '60', '-pix_fmt', 'yuv420p', outp], stdin=subprocess.PIPE)
    t0 = time.time()
    for k in range(a, b):
        ff.stdin.write(m.render(k / FPS, k).tobytes())
        if (k - a) % 150 == 0: print(f'[{a}-{b}] {k - a}/{b - a} {time.time() - t0:.0f}s', flush=True)
    ff.stdin.close(); ff.wait()


def main():
    story_path = os.path.abspath(sys.argv[1]); story = json.load(open(story_path)); name = os.path.splitext(os.path.basename(story_path))[0]
    out = os.path.abspath(os.environ.get('OUT', 'out')); work = os.path.join(out, name + '_work'); os.makedirs(work, exist_ok=True)
    if not os.environ.get('SKIP_CHECK') and subprocess.run([sys.executable, os.path.join(HERE, '..', 'tools', 'check_story.py'), story_path]).returncode: sys.exit('Story-Fehler, nicht gerendert (SKIP_CHECK=1 umgeht die Pruefung)')
    ensure_models(); import audio2
    total = audio2.build(story, work); print(f'Audio ok: {total:.1f} s, {len(story["beats"])} Beats', flush=True)
    if os.environ.get('SKIP_RENDER'): return
    nf = int(total * FPS); half = nf // 2
    ps = [subprocess.Popen([sys.executable, __file__, '__render__', work, story_path, str(a), str(b), os.path.join(work, f'p{i}.mp4')]) for i, (a, b) in enumerate([(0, half), (half, nf)])]
    for p in ps:
        if p.wait() != 0: sys.exit('Render fehlgeschlagen')
    open(os.path.join(work, 'l.txt'), 'w').write('file p0.mp4\nfile p1.mp4\n'); final = os.path.join(out, name + '.mp4')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-i', os.path.join(work, 'l.txt'), '-i', os.path.join(work, 'mix.wav'), '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', final], check=True)
    print('fertig', final, flush=True)


if __name__ == '__main__':
    if sys.argv[1] == '__render__': render_part(sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), sys.argv[6])
    elif sys.argv[1] == '__preview__':
        import cv2, numpy as np
        story_path = os.path.abspath(sys.argv[2]); name = os.path.splitext(os.path.basename(story_path))[0]
        out = os.path.abspath(sys.argv[3] if len(sys.argv) > 3 else os.environ.get('OUT', 'out')); work = os.path.join(out, name + '_work'); os.makedirs(work, exist_ok=True)
        tlp = os.path.join(work, 'timeline.json')
        if not os.path.exists(tlp) or os.path.getmtime(tlp) < os.path.getmtime(story_path):   # geaenderte Story -> Zeitleiste neu
            ensure_models(); import audio2; os.environ['SKIP_RENDER'] = '1'; audio2.build(json.load(open(story_path)), work, 0, 999)
        m = load(work, story_path); ims = []
        for idx, (a, b, bi, P) in enumerate(m.spans):
            T = a + (b - a) * 0.55; ims.append(cv2.resize(m.render(T, int(T * 30)), (216, 384)))
        while len(ims) % 7: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(os.path.join(work, 'preview.png'), np.vstack([np.hstack(ims[i:i + 7]) for i in range(0, len(ims), 7)])); print('preview ok', os.path.join(work, 'preview.png'))
    else: main()
