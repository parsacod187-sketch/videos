// node render.js <work> preview|<von> <bis> <out.mp4>  (liest work/story.json + work/timeline.json)
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const [, , work, a, b, outp] = process.argv, FPS = JSON.parse(fs.readFileSync(work + '/story.json')).format === 'long' ? 24 : 30; ENG = JSON.parse(fs.readFileSync(work + '/story.json')).engine === 'flat' ? 'flat' : 'town'; let sink = null;
const srv = http.createServer((q, r) => {
  if (q.method === 'POST') { const c = []; q.on('data', d => c.push(d)); q.on('end', async () => { await sink(Buffer.concat(c), q.url); r.end('ok'); }); return; }
  const p = path.join(__dirname, path.normalize(q.url.split('?')[0]));
  if (q.url === '/') { r.writeHead(200, { 'content-type': 'text/html' }); return r.end('<script type=importmap>{"imports":{"three":"/vendor/three.module.min.js"}}</script><script type=module src=/' + ENG + '.js></script>'); }
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': p.endsWith('.js') ? 'text/javascript' : 'font/woff2' }); r.end(fs.readFileSync(p));
});
srv.listen(0, async () => {
  const br = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), g = await br.newPage(); let bad = 0;
  g.on('pageerror', e => { console.log('SEITENFEHLER', e.message); bad = 1; }); g.on('console', m => { if (m.type() === 'error') console.log('KONSOLE', m.text()); });
  await g.goto(`http://localhost:${srv.address().port}/`); await g.waitForFunction('window.ready', null, { timeout: 20000 });
  const st = JSON.parse(fs.readFileSync(work + '/story.json')), tl = JSON.parse(fs.readFileSync(work + '/timeline.json'));
  if (a === 'names') { console.log(JSON.stringify(await g.evaluate(() => window.NAMES))); await br.close(); process.exit(0); }
  await g.evaluate(([s, t]) => window.init(s, t), [st, tl]);
  if (a === 'audit') { console.log(JSON.stringify(await g.evaluate(() => window.audit()))); await br.close(); process.exit(bad); }
  if (a === 'preview') { fs.mkdirSync(work + '/pv', { recursive: true }); sink = async (d, u) => fs.writeFileSync(`${work}/pv/${u.slice(1)}.jpg`, d); for (let i = 0; i < tl.shots.length; i++) { const s = tl.shots[i]; await g.evaluate(([t, u]) => window.shoot(t, u), [s.t0 + (s.t1 - s.t0) * .62, '/' + String(i).padStart(3, '0')]); } }
  else {
    const ff = spawn('ffmpeg', ['-loglevel', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', FPS, '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-maxrate', '6000k', '-bufsize', '12000k', '-g', '60', '-pix_fmt', 'yuv420p', outp], { stdio: ['pipe', 'inherit', 'inherit'] });
    sink = d => new Promise(r => ff.stdin.write(d) ? r() : ff.stdin.once('drain', r)); const t0 = Date.now();
    for (let k = +a; k < +b; k++) { await g.evaluate(([t, u]) => window.shoot(t, u), [k / FPS, '/f']); if ((k - a) % 150 === 0) console.log(`[${a}-${b}] ${k - a} ${((Date.now() - t0) / 1000).toFixed(0)}s`); }
    ff.stdin.end(); await new Promise(r => ff.on('close', c => { if (c) bad = 1; r(); }));
  }
  await br.close(); process.exit(bad);
});
