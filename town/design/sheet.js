// node sheet.js <outdir> [styles...]  rendert Vergleichsbilder der Figuren
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..'), outd = process.argv[2], styles = process.argv.slice(3).length ? process.argv.slice(3) : ['K1','K2','K3','K4','K5','K6','K7','K8','K9','K10'];
fs.mkdirSync(outd, { recursive: true });
const cast = JSON.parse(fs.readFileSync(root + '/cast.json'));
const list = [['me', { shirt: '#ffcf3f', logo: 'S', hair: 'spiky', hairColor: '#3a2415', skin: 'tan', pants: '#2f6fd6', shoes: '#ffffff' }], ...Object.entries(cast).filter(([k]) => k !== 'mom'),
  ['grandpa', { shirt: '#8a6a4a', pants: '#4a4a5a', hair: 'bald', beard: '#dcdcdc', stache: '#dcdcdc', glasses: 1, skin: 'light' }], ['mom', cast.mom]];
const srv = http.createServer((q, r) => { const u = q.url.split('?')[0]; if (u === '/') { r.writeHead(200, { 'content-type': 'text/html' }); return r.end('<script type=importmap>{"imports":{"three":"/vendor/three.module.min.js"}}</script><script type=module src=/dtown.js></script>'); }
  const p = path.join(root, path.normalize(u)); if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': p.endsWith('.js') ? 'text/javascript' : 'font/woff2' }); r.end(fs.readFileSync(p)); });
srv.listen(0, async () => {
  const br = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), g = await br.newPage();
  g.on('pageerror', e => console.log('SEITENFEHLER', e.message)); g.on('console', m => { if (m.type() === 'error') console.log('KONSOLE', m.text()); });
  await g.goto(`http://localhost:${srv.address().port}/`); await g.waitForFunction('window.ready', null, { timeout: 20000 });
  await g.evaluate(c => { window.__cast = c; }, list);
  for (const s of styles) for (const shot of ['line', 'one']) { const url = await g.evaluate(([s, shot]) => window.__sheet(s, shot === 'line' ? 2400 : 900, shot === 'line' ? 900 : 1000, shot), [s, shot]); fs.writeFileSync(`${outd}/${s}_${shot}.png`, Buffer.from(url.split(',')[1], 'base64')); console.log(s, shot); }
  await br.close(); process.exit(0);
});
