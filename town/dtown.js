// "In this town..."-Engine: eigene Kloetzchenfiguren und Stadt, komplett prozedural (three.js, keine fremden Modelle/Texturen).
import * as T from 'three';
import { RoundedBoxGeometry } from './vendor/RoundedBoxGeometry.js';
let W = 1080, H = 1920, LONG = false;
let S, TL, R, scene, cam, out, octx, gl;

// ------------------------------------------------------------ Helfer
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, u) => a + (b - a) * u;
const ease = u => { u = clamp(u); return u * u * (3 - 2 * u); };
const backOut = u => { u = clamp(u); const c = 1.9; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2; };
function rng(seed) { let s = seed >>> 0 || 1; return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; }
const mats = {}, geos = {};
const mat = (c, o = {}) => { const k = c + JSON.stringify(o); return mats[k] ||= new T.MeshLambertMaterial({ color: c, ...o }); };
const glow = (c, i = 1) => mat(c, { emissive: c, emissiveIntensity: i });
const box = (w, h, d, c, r = 0.08, m) => { const q = Math.min(r, w / 2.01, h / 2.01, d / 2.01), k = [w, h, d, q].map(v => v.toFixed(3)).join(); const g = geos[k] ||= q > 0.005 ? new RoundedBoxGeometry(w, h, d, 2, q) : new T.BoxGeometry(w, h, d); const x = new T.Mesh(g, m || mat(c)); x.castShadow = x.receiveShadow = true; return x; };
const cyl = (r1, r2, h, c, n = 16, m) => { const k = 'c' + [r1, r2, h, n].join(); const x = new T.Mesh(geos[k] ||= new T.CylinderGeometry(r1, r2, h, n), m || mat(c)); x.castShadow = x.receiveShadow = true; return x; };
const ball = (r, c, m) => { const k = 's' + r; const x = new T.Mesh(geos[k] ||= new T.IcosahedronGeometry(r, 2), m || mat(c)); x.castShadow = x.receiveShadow = true; return x; };
const at = (o, x, y, z) => { o.position.set(x, y, z); return o; };
const grp = (...c) => { const g = new T.Group(); g.add(...c); return g; };
function tex(w, h, draw) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 4; return t; }
const textCache = {};
function textPlane(txt, h, { fg = '#fff', bg = null, stroke = '#111', pad = 30, lit = false } = {}) {
  const k = [txt, h, fg, bg, stroke].join('|');
  const { t, a } = textCache[k] ||= (() => {
    const lines = String(txt).split('\n'), m = document.createElement('canvas').getContext('2d'); m.font = '120px Lilita'; const tw = Math.max(...lines.map(l => m.measureText(l).width)) + pad * 2, th = 140 * lines.length + pad;
    return { a: tw / th, t: tex(Math.ceil(tw), th, (c, w, hh) => { if (bg) { c.fillStyle = bg; c.beginPath(); c.roundRect(0, 0, w, hh, 26); c.fill(); } c.font = '120px Lilita'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round'; lines.forEach((l, i) => { const y = pad / 2 + 74 + i * 140; if (stroke) { c.lineWidth = 22; c.strokeStyle = stroke; c.strokeText(l, w / 2, y); } c.fillStyle = fg; c.fillText(l, w / 2, y); }); }) };
  })();
  return new T.Mesh(new T.PlaneGeometry(h * a, h), new T.MeshBasicMaterial({ map: t, transparent: true, side: T.DoubleSide, toneMapped: false }));
}

// ------------------------------------------------------------ Gesicht
const faceCache = {};
const FACES = { // brow: Winkel, eye: Groesse, mouth: Form
  happy: { b: 0, e: 1, m: 'smile' }, laugh: { b: .1, e: 0, m: 'laugh' }, shock: { b: .35, e: 1.3, m: 'o' }, scared: { b: .5, e: 1.2, m: 'wavy' }, sad: { b: .5, e: .95, m: 'frown' }, cry: { b: .6, e: .9, m: 'frown', tears: 1 },
  angry: { b: -.5, e: .9, m: 'frown' }, smug: { b: -.2, e: .6, m: 'smirk' }, neutral: { b: 0, e: 1, m: 'flat' }, sleepy: { b: .1, e: .35, m: 'flat' }, evil: { b: -.55, e: .85, m: 'grin' }, love: { b: .1, e: 1, m: 'smile', heart: 1 }, frozen: { b: 0, e: 1, m: 'smile', dead: 1 },
};
function faceTex(f, open, blink, opt, gz = 0) {
  const k = [gz, f, open, blink, opt.lash, opt.beard, opt.stache, opt.glasses, opt.mask, opt.brow, opt.skin, opt.bird].join();
  return faceCache[k] ||= tex(256, 256, c => {
    const F = FACES[f] || FACES.neutral; c.lineCap = 'round'; c.lineJoin = 'round';
    if (opt.mask) { c.fillStyle = '#16181f'; c.beginPath(); c.roundRect(14, 66, 228, 84, 40); c.fill(); }
    for (const s of [-1, 1]) {
      const x = 128 + s * 52, y = 108, r = 27 * F.e;
      if (blink || F.e === 0) { c.strokeStyle = opt.mask ? '#fff' : '#22181c'; c.lineWidth = 9; c.beginPath(); F.e === 0 ? c.arc(x, y + 8, 22, Math.PI * 1.1, Math.PI * 1.9) : (c.moveTo(x - 20, y), c.lineTo(x + 20, y)); c.stroke(); }
      else {
        c.fillStyle = '#fff'; c.beginPath(); c.ellipse(x, y, r, r * 1.18, 0, 0, 7); c.fill();
        if (F.dead) { c.fillStyle = '#22181c'; c.beginPath(); c.arc(x, y, 9, 0, 7); c.fill(); }
        else if (F.heart) { c.fillStyle = '#ff3d6e'; c.beginPath(); c.moveTo(x, y + 18); c.bezierCurveTo(x - 34, y - 6, x - 16, y - 30, x, y - 10); c.bezierCurveTo(x + 16, y - 30, x + 34, y - 6, x, y + 18); c.fill(); }
        else { c.fillStyle = '#22181c'; const q = F.e > 1.1 ? .42 : .64; c.beginPath(); c.ellipse(x - s * 3 + gz * 7, y + 2, r * q, r * q * 1.2, 0, 0, 7); c.fill(); c.fillStyle = '#fff'; c.beginPath(); c.arc(x - s * 3 + 6 + gz * 7, y - 8, 6 * F.e, 0, 7); c.fill(); }
        if (F.e < .7) { c.fillStyle = opt.skin; c.fillRect(x - 32, y - r * 1.3, 64, r * .75); }
        if (opt.lash) { c.strokeStyle = '#22181c'; c.lineWidth = 7; c.beginPath(); c.moveTo(x + s * 22, y - 16); c.lineTo(x + s * 36, y - 26); c.stroke(); }
      }
      c.strokeStyle = opt.brow || '#3a2620'; c.lineWidth = 11; c.beginPath(); c.moveTo(x - 24, 62 - F.e * 8 + s * -F.b * 22 * 1); c.lineTo(x + 24, 62 - F.e * 8 + s * F.b * 22 * 1); c.stroke();
      if (F.tears) { c.fillStyle = '#54c4ff'; c.beginPath(); c.ellipse(x + s * 8, 164, 9, 24, 0, 0, 7); c.fill(); }
      if (opt.glasses) { c.strokeStyle = '#222'; c.lineWidth = 7; c.strokeRect(x - 36, y - 34, 72, 66); }
    }
    if (opt.beard) { c.fillStyle = opt.beard; c.beginPath(); c.roundRect(34, 160, 188, 96, 30); c.fill(); }
    if (opt.bird) return; // Schnabel statt Mund
    const my = opt.beard ? 196 : 186; c.strokeStyle = '#3d1418'; c.fillStyle = '#6d1622'; c.lineWidth = 9; c.beginPath();
    if (open && F.m !== 'laugh') { c.ellipse(128, my, F.m === 'o' ? 24 : 30, F.m === 'o' ? 28 : 21, 0, 0, 7); c.fill(); c.fillStyle = '#ff7d8c'; c.beginPath(); c.ellipse(128, my + 11, 18, 8, 0, 0, 7); c.fill(); }
    else if (F.m === 'smile') { c.arc(128, my - 22, 36, .18 * Math.PI, .82 * Math.PI); c.stroke(); }
    else if (F.m === 'laugh' || F.m === 'grin') { c.moveTo(78, my - 14); c.lineTo(178, my - 14); c.quadraticCurveTo(170, my + (open ? 48 : 36), 128, my + (open ? 48 : 36)); c.quadraticCurveTo(86, my + (open ? 48 : 36), 78, my - 14); c.fill(); c.fillStyle = '#fff'; c.fillRect(88, my - 13, 80, 13); }
    else if (F.m === 'o') { c.ellipse(128, my, 17, 23, 0, 0, 7); c.fill(); }
    else if (F.m === 'frown') { c.arc(128, my + 24, 32, 1.2 * Math.PI, 1.8 * Math.PI); c.stroke(); }
    else if (F.m === 'wavy') { c.moveTo(88, my); for (let i = 1; i < 9; i++) c.lineTo(88 + i * 10, my + (i % 2 ? -8 : 8)); c.stroke(); }
    else if (F.m === 'smirk') { c.moveTo(98, my + 4); c.quadraticCurveTo(140, my + 14, 166, my - 12); c.stroke(); }
    else { c.moveTo(102, my); c.lineTo(154, my); c.stroke(); }
    if (opt.stache) { c.fillStyle = opt.stache; c.beginPath(); c.moveTo(128, 150); c.bezierCurveTo(90, 136, 62, 156, 50, 180); c.bezierCurveTo(84, 184, 110, 182, 128, 168); c.bezierCurveTo(146, 182, 172, 184, 206, 180); c.bezierCurveTo(194, 156, 166, 136, 128, 150); c.fill(); }
  });
}

// ------------------------------------------------------------ Figuren
function addHat(head, d) {
  const hb = (w, h, dd, x, y, z, c, r = .1) => head.add(at(box(w, h, dd, c, r), x, y, z));
  if (d.hat === 'top') { head.add(at(cyl(.92, .92, .1, '#1d1f2a', 24), 0, 1.24, 0), at(cyl(.56, .6, .86, '#1d1f2a', 24), 0, 1.68, 0), at(cyl(.605, .605, .16, '#c0273d', 24), 0, 1.36, 0)); }
  if (d.hat === 'cop') { hb(1.3, .3, 1.24, 0, 1.12, 0, '#1f3f86'); hb(1.42, .26, 1.36, 0, 1.36, 0, '#264da3'); hb(1.0, .08, .5, 0, 1.0, .74, '#11131a', .03); head.add(at(cyl(.15, .15, .06, '#ffd54a', 6), 0, 1.22, .66)); head.children.at(-1).rotation.x = Math.PI / 2; }
  if (d.hat === 'beanie') { hb(1.28, .56, 1.2, 0, 1.06, -.02, '#23262f', .2); hb(1.34, .2, 1.26, 0, .84, -.02, '#33384a'); }
  if (d.hat === 'chef') { hb(1.2, .3, 1.12, 0, 1.12, 0, '#fff'); head.add(at(ball(.5, '#fff'), -.3, 1.56, 0), at(ball(.5, '#fff'), .3, 1.56, 0), at(ball(.52, '#fff'), 0, 1.66, .1)); }
  if (d.hat === 'helmet') { hb(1.34, .6, 1.26, 0, 1.08, -.02, d.hatColor || '#ffb020', .28); hb(1.42, .12, 1.4, 0, .84, .04, d.hatColor || '#ffb020', .05); }
  if (d.hat === 'cap') { hb(1.28, .4, 1.2, 0, 1.12, 0, d.hatColor || '#e8453c', .16); hb(1.0, .1, .5, 0, 1.0, .78, d.hatColor || '#e8453c', .04); }
  if (d.hat === 'crown') { head.add(at(cyl(.62, .56, .34, '#ffcf3f', 20), 0, 1.34, 0)); for (let i = 0; i < 6; i++) head.add(at(cyl(0, .13, .3, '#ffcf3f', 6), Math.cos(i * 1.047) * .54, 1.62, Math.sin(i * 1.047) * .54)); }
  if (d.hat === 'party') head.add(at(cyl(.02, .36, .8, '#ff5fa2', 18), 0, 1.6, 0), at(ball(.12, '#ffe14a'), 0, 2.02, 0));
}
function wear(head, body, d, y, z, k) { // Hut, Schal an Tieren
  if (d.hat) { const g = at(new T.Group(), 0, y, z); addHat(g, d); g.children.forEach(c => c.position.y -= d.hat === 'top' ? 1.21 : .98); g.scale.setScalar(k); head.add(g); }
}
const SKIN = { light: '#f2c39b', tan: '#d99a6c', brown: '#9a6243', dark: '#6d4330', green: '#84c96b', grey: '#b9bec9' };
function person(d) {
  const g = new T.Group(), sk = SKIN[d.skin] || d.skin || SKIN.light, sh = d.shirt || '#3aa0ff', pa = d.pants || '#33415c', shoe = d.shoes || '#f4f4f4', hc = d.hairColor || '#4a2e1f';
  const body = new T.Group(); g.add(body);
  const torso = at(box(1.12, 1.12, .66, sh, .14), 0, 1.5, 0); body.add(torso);
  const limb = (x, y, w, h, top, tip, tipH) => { // zwei Glieder mit Knie/Ellbogen
    const u = h * .5, p = at(new T.Group(), x, y, 0), j = at(new T.Group(), 0, -u, 0), lo = h - tipH - u; p.add(at(box(w, u + .1, w * 1.02, top, .1), 0, -u / 2, 0), j);
    j.add(at(box(w * .985, lo + .14, w, top, .1), 0, -lo / 2 + .02, 0), at(box(w * 1.06, tipH, tip === shoe ? w * 1.32 : w * 1.06, tip, .1), 0, -lo - tipH / 2, tip === shoe ? .06 : 0)); p.userData.j = j; body.add(p); return p; };
  const legs = [limb(-.29, 1.0, .46, 1.0, pa, shoe, .26), limb(.29, 1.0, .46, 1.0, pa, shoe, .26)];
  const arms = [limb(-.78, 1.98, .38, 1.12, d.sleeve || sh, sk, .42), limb(.78, 1.98, .38, 1.12, d.sleeve || sh, sk, .42)];
  const head = at(new T.Group(), 0, 2.08, 0); body.add(head);
  head.add(at(box(1.16, 1.08, 1.06, sk, .2), 0, .56, 0));
  const fopt = { lash: d.lash, beard: d.beard, stache: d.stache, glasses: d.glasses, mask: d.mask, skin: sk, brow: d.hairColor };
  const fm = new T.MeshBasicMaterial({ transparent: true, toneMapped: false }); const face = at(new T.Mesh(new T.PlaneGeometry(1.0, 1.0), fm), 0, .53, .537); head.add(face);
  const hb = (w, h, dd, x, y, z, c = hc, r = .1) => head.add(at(box(w, h, dd, c, r), x, y, z));
  const hair = d.hair || 'short';
  if (hair !== 'bald' && !['cop', 'beanie', 'chef', 'helmet'].includes(d.hat)) { hb(1.26, .34, 1.18, 0, 1.08, -.02); hb(1.26, .62, .3, 0, .78, -.46); }
  const tuft = !['cap', 'beanie', 'cop', 'chef', 'helmet'].includes(d.hat);
  if (hair === 'short' && tuft) { hb(.5, .22, .3, -.28, .98, .5); hb(.42, .16, .3, .2, 1.02, .5); }
  if (hair === 'spiky' && tuft && d.hat !== 'top') for (let i = 0; i < 5; i++) { const s = cyl(.02, .2, .66, hc, 5); s.rotation.z = (i - 2) * -.24; head.add(at(s, (i - 2) * .27, 1.42 - Math.abs(i - 2) * .07, .12)); const b = s.clone(); b.scale.set(.9, .8, .9); head.add(at(b, (i - 2) * .27, 1.36 - Math.abs(i - 2) * .07, -.3)); }
  if (hair === 'long') { hb(.24, 1.3, .8, -.62, .45, -.14); hb(.24, 1.3, .8, .62, .45, -.14); hb(1.3, 1.4, .26, 0, .38, -.56); hb(1.0, .2, .26, 0, 1.0, .5); }
  if (hair === 'bun') { head.add(at(ball(.34, hc), 0, 1.45, -.2)); hb(1.0, .16, .24, 0, 1.03, .5); }
  if (hair === 'pigtails') { head.add(at(ball(.3, hc), -.78, .82, -.1), at(ball(.3, hc), .78, .82, -.1)); hb(1.0, .2, .26, 0, 1.0, .5); }
  if (hair === 'sides') { hb(.16, .5, .6, -.62, .6, -.24); hb(.16, .5, .6, .62, .6, -.24); }
  addHat(head, d);
  if (d.tie) { body.add(at(box(.18, .72, .06, d.tie, .03), 0, 1.6, .35)); }
  if (d.badge) { body.add(at(box(.2, .22, .06, '#ffd54a', .04), -.3, 1.75, .35)); }
  if (d.apron) { body.add(at(box(.92, 1.2, .08, d.apron, .04), 0, 1.28, .35)); }
  if (d.stripes) for (let i = 0; i < 3; i++) body.add(at(box(1.14, .16, .68, d.stripes, .03), 0, 1.16 + i * .34, 0));
  if (d.logo) { const l = textPlane(d.logo, .5, { fg: '#fff', stroke: null, pad: 6 }); body.add(at(l, 0, 1.55, .342)); }
  if (d.belly) { torso.scale.set(1.18, 1.05, 1.4); }
  if (d.dress) body.add(at(cyl(.56, .86, .8, d.dress, 4), 0, .88, 0)), body.children.at(-1).rotation.y = Math.PI / 4;
  g.userData = { body, head, legs, arms, face, fm, fopt, d, h: 3.25, kind: 'person' };
  return g;
}
const QUAD = { dog: { c: '#c98a4b', c2: '#fff3df', e: '#7d4e28' }, cat: { c: '#f0a04b', c2: '#fff3df', e: '#d9822f' }, hare: { c: '#b08d6a', c2: '#f5e9d8', e: '#8f6f50' }, cow: { c: '#f4f4f4', c2: '#f2b8b0', e: '#3a3f4c' } };
function quad(d) { // Hund, Katze, Hase
  const q = QUAD[d.kind], g = new T.Group(), c = d.color || q.c, c2 = d.color2 || q.c2, body = new T.Group(), cat = d.kind === 'cat', hare = d.kind === 'hare'; g.add(body); const bl = hare ? 1.0 : 1.3, bw = cat ? .62 : .8;
  body.add(at(box(bw, .72, bl, c, .16), 0, .82, 0)); const legs = []; const sc = d.stripe || (d.color ? '#' + new T.Color(d.color).multiplyScalar(.6).getHexString() : q.e); if (cat) for (let i = -1; i < 2; i++) body.add(at(box(bw + .02, .5, .12, sc, .04), 0, .94, i * .32));
  if (d.kind === 'cow') { body.add(at(box(bw + .03, .4, .44, q.e, .1), 0, .95, .2), at(box(bw + .03, .34, .36, q.e, .1), 0, .75, -.4)); }
  for (const [x, z] of [[-.25, .42], [.25, .42], [-.25, -.42], [.25, -.42]]) { const p = at(new T.Group(), x * (cat ? .8 : 1), .56, z * bl / 1.3); p.add(at(box(.24, .58, .26, c2, .06), 0, -.27, 0)); body.add(p); legs.push(p); }
  const head = at(new T.Group(), 0, 1.15, .62 * bl / 1.3); body.add(head); head.add(at(box(.92, .82, .78, c, .16), 0, .3, .1), at(box(.5, cat ? .24 : .34, cat ? .16 : .34, c2, .1), 0, .08, .56), at(box(.18, .12, .1, '#2b1b18', .04), 0, cat ? .17 : .24, cat ? .64 : .74)); const ears = [], jaw = at(box(.34, .2, .22, '#5a1a22', .06), 0, -.1, cat ? .5 : .56); head.add(jaw); 
  for (const x of [-1, 1]) { const e = at(new T.Group(), 0, 0, 0); if (cat) { const k = cyl(.02, .24, .42, c, 4); e.add(k); e.position.set(x * .3, .86, .05); } else if (hare) { e.add(at(box(.22, 1.15, .14, c, .07), 0, .55, 0), at(box(.1, .9, .04, '#f2b8b0', .02), 0, .55, .07)); e.position.set(x * .24, .66, 0); e.rotation.z = -x * .1; } else { e.add(box(.2, .5, .3, q.e, .07)); e.position.set(x * .52, .4, .05); } head.add(e); ears.push(e); }
  const fm = new T.MeshBasicMaterial({ transparent: true, toneMapped: false }), face = at(new T.Mesh(new T.PlaneGeometry(.86, .86), fm), 0, .34, .495); head.add(face);
  const tail = at(new T.Group(), 0, 1.05, -.48 * bl); if (hare) tail.add(at(ball(.2, c2), 0, -.05, -.02)); else { tail.add(at(box(cat ? .14 : .18, cat ? .95 : .6, cat ? .14 : .18, c, .06), 0, cat ? .42 : .24, -.1)); tail.rotation.x = -.6; } body.add(tail);
  if (d.scarf) body.add(at(box(bw + .16, .26, .5, d.scarf, .1), 0, 1.16, .5 * bl / 1.3), at(box(.24, .5, .1, d.scarf, .04), .2, .86, .72 * bl / 1.3)); wear(head, body, d, .72, .06, .72);
  g.userData = { body, head, legs, arms: [], ears, face, fm, fopt: { skin: c, glasses: d.glasses, lash: d.lash }, tail, jaw, jy: -.02, d, h: hare ? 2.9 : 2, kind: 'quad', sp: d.kind }; return g;
}
const BIRD = { pigeon: { c: '#8b93a7', w: '#6d7488', hc: '#5f8f8a', bk: '#ffb03d', n: 0, s: 1 }, goose: { c: '#ffffff', w: '#dfe5ee', hc: '#ffffff', bk: '#ff8b2d', n: .85, s: 1.3 }, chicken: { c: '#fff1dc', w: '#e8cfa8', hc: '#fff1dc', bk: '#ffb03d', n: .12, s: 1.1, comb: 1 }, owl: { c: '#8a6a4a', w: '#6b4f35', hc: '#b08c66', bk: '#ffb03d', n: -.02, s: 1.3, tuft: 1 } };
function bird(d) {
  const q = BIRD[d.kind], g = new T.Group(), body = new T.Group(), k = q.s, c = d.color || q.c, hc = d.color || q.hc; g.add(body); const legs = [], wings = [];
  body.add(at(box(.56 * k, .6 * k, .9 * k, c, .2), 0, .32 + .3 * k, 0), at(box(.4 * k, .1, .4 * k, q.w, .04), 0, .32 + .36 * k, -.56 * k));
  for (const x of [-1, 1]) { const w = at(new T.Group(), x * .3 * k, .32 + .52 * k, 0); w.add(at(box(.1, .4 * k, .68 * k, q.w, .05), x * .03, -.18 * k, -.04)); body.add(w); wings.push(w); const l = at(new T.Group(), x * .15 * k, .36, 0); l.add(at(box(.08, .34, .08, q.bk, .02), 0, -.17, 0), at(box(.2, .06, .26, q.bk, .02), 0, -.33, .07)); body.add(l); legs.push(l); }
  if (q.n > .3) body.add(at(box(.24 * k, q.n + .3, .26 * k, hc, .1), 0, .5 + .5 * k + q.n / 2 - .1, .36 * k));
  const head = at(new T.Group(), 0, .32 + .6 * k + q.n, .34 * k); body.add(head); head.add(at(box(.52 * k, .5 * k, .5 * k, hc, .16), 0, .2 * k, 0), at(box(.16 * k, .1 * k, .26 * k, q.bk, .03), 0, .1 * k, .34 * k)); if (q.comb) for (let i = -1; i < 2; i++) head.add(at(box(.1, .2, .16, '#e5383b', .05), 0, .5 * k + (i ? 0 : .06), i * .15)); if (q.tuft) for (const x of [-1, 1]) { const e = cyl(.01, .1, .26, q.w, 4); head.add(at(e, x * .18 * k, .52 * k, .04)); }
  const jaw = at(box(.13 * k, .05 * k, .2 * k, '#c4581a', .02), 0, .05 * k, .32 * k); head.add(jaw);
  const fm = new T.MeshBasicMaterial({ transparent: true, toneMapped: false }), face = at(new T.Mesh(new T.PlaneGeometry(.5 * k, .5 * k), fm), 0, .24 * k, .258 * k); head.add(face); wear(head, body, d, .45 * k, 0, .44 * k);
  if (d.scarf) body.add(at(box(.34 * k, .2, .38 * k, d.scarf, .07), 0, .5 + .5 * k, .36 * k));
  g.userData = { body, head, legs, arms: [], wings, jaw, jy: .05 * k, face, fm, fopt: { skin: hc, glasses: d.glasses, bird: 1 }, d, h: 1.0 + .5 * k + q.n, kind: 'bird', sp: d.kind }; return g;
}
const makeChar = d => (QUAD[d.kind] ? quad : BIRD[d.kind] ? bird : person)(d);

const LOCO = ['walk', 'run', 'creep'];
const STEP = { walk: [.62, 1.05], run: [1.0, 1.9], creep: [.4, .72] }; // Ausschlag, Weg je Schritt (Figur 1:1): Fuesse rutschen nicht
function animAt(a, t, D) { // aktuelle + vorige Bewegung mit weichem Uebergang
  const L = Array.isArray(a.anim) ? a.anim : [a.anim || 'idle'], t0 = a.t0 || 0, end = t0 + (a.dur || D - t0); let A = L[0], B = null, w = 1; const mix = .22;
  if (LOCO.includes(A)) { const nx = L[1] || 'idle'; if (t < t0) { A = 'idle'; } else if (t >= end - .02 && (a.dur || L[1])) { B = A; A = nx; w = clamp((t - end) / mix); } else if (t - t0 < mix && t0 > 0) { B = 'idle'; w = (t - t0) / mix; } }
  else if (L[1]) { const sw = a.at ?? D * .5; if (t >= sw) { B = A; A = L[1]; w = clamp((t - sw) / mix); } }
  return [A, B, ease(w)];
}
function joints(u) { const J = [u.body, u.head, ...u.legs, ...u.arms, ...(u.wings || []), ...(u.ears || [])]; for (const l of [...u.legs, ...u.arms]) if (l.userData.j) J.push(l.userData.j); return J; }
function pose(g, a, t, D, talking, dist = 0) {
  const u = g.userData, [A, B, w] = animAt(a, t, D), J = u.J ||= joints(u);
  let sn = null; if (B && w < 1) { raw(u, a, t, D, B, dist, talking); sn = J.map(o => [o.position.clone(), o.rotation.x, o.rotation.y, o.rotation.z]); }
  raw(u, a, t, D, A, dist, talking);
  if (sn) J.forEach((o, i) => { const q = sn[i]; o.position.lerpVectors(q[0], o.position.clone(), w); o.rotation.set(lerp(q[1], o.rotation.x, w), lerp(q[2], o.rotation.y, w), lerp(q[3], o.rotation.z, w)); });
  const ph = a.ph || 0, tt = t + ph, frozen = A === 'freeze'; const f0 = a.face || 'happy', P = u.kind === 'person';
  if (!frozen && !LOCO.includes(A)) { const sp = a.speaks ? 1 : 0;
    if (P && A === 'idle') { const n1 = Math.sin(tt * 3.1) + Math.sin(tt * 5.3 + 1), n2 = Math.sin(tt * 2.7 + 2) + Math.sin(tt * 4.9), g = ease(t / .3) * sp; u.arms[0].rotation.x -= g * (.5 + n1 * .22); u.arms[1].rotation.x -= g * (.62 + n2 * .25); u.arms[0].userData.j.rotation.x -= g * (.85 + n2 * .22); u.arms[1].userData.j.rotation.x -= g * (.8 + n1 * .25); u.arms[0].rotation.z += g * .12; u.arms[1].rotation.z -= g * .12; u.body.rotation.y += Math.sin(tt * 1.6) * .07 * g; u.head.rotation.x += n1 * .025 * g; const w = Math.sin(tt * 1.1) * .035; u.body.rotation.z += w; u.legs.forEach(l => l.rotation.z -= w); u.head.rotation.z -= w * .8; }
    if (['shock', 'scared'].includes(f0) && ['idle', 'hold', 'sit', 'handsup', 'scared'].includes(A)) { const q = clamp(t / .32); u.body.position.y += Math.sin(q * Math.PI) * (A === 'sit' ? .08 : .22); u.head.rotation.x -= Math.sin(q * Math.PI) * .18; }
    const k = Math.exp(-t * 9) * Math.sin(t * 26) * .05; u.body.scale.y *= 1 - k; u.body.scale.x *= 1 + k * .6; u.body.scale.z *= 1 + k * .6; }
  if (u.ears && u.sp === 'hare') { const k = Math.sin(tt * 2.1) * .06 + (talking ? Math.sin(t * 13) * .05 : 0); u.ears.forEach((e, i) => { e.rotation.x += k * (i ? 1 : .7); e.rotation.z += (i ? 1 : -1) * k * .5; }); }
  if (u.sp === 'dog') u.ears?.forEach((e, i) => e.rotation.z = (i ? 1 : -1) * (.05 + Math.abs(u.body.position.y) * .6));
  if (u.tail) u.tail.rotation.z = frozen ? 0 : Math.sin(tt * (u.sp === 'dog' ? 12 : 2.4)) * (u.sp === 'hare' ? 0 : .4);
  if (a.nod) u.head.rotation.x += Math.sin(tt * 8) * .12; if (a.shakehead) u.head.rotation.y = Math.sin(tt * 9) * .35; if (a.look) { u.head.rotation.y += a.look[0]; u.head.rotation.x += a.look[1] || 0; } else if (a.gaze && !frozen) u.head.rotation.y += a.gaze * ease(t / .35);
  const f = a.face || 'happy', open = talking, blink = !frozen && !a.noblink && f !== 'shock' && ((tt * .9 + ph * 3.7) % 2.9) < .11;
  if (u.jaw) { const o = open || ['laugh', 'shock'].includes(f) ? 1 : 0; u.jaw.position.y = u.jy - (u.kind === 'quad' ? .14 : .06) * o; u.jaw.rotation.x = u.kind === 'quad' ? 0 : .35 * o; u.jaw.visible = u.kind === 'bird' || !!o; }
  u.fm.map = faceTex(f, open, blink, u.fopt, a.gaze ? Math.sign(a.gaze) * (Math.abs(a.gaze) > .12 ? 1 : 0) : 0); u.fm.needsUpdate = true;
}
function raw(u, a, t, D, A, dist, talking) {
  const { body, head, legs, arms, wings, ears } = u, s = Math.sin, ph = a.ph || 0, tt = t + ph, animal = u.kind !== 'person';
  body.position.set(0, 0, 0); body.rotation.set(0, 0, 0); head.rotation.set(0, 0, 0); body.scale.set(1, 1, 1); for (const l of [...legs, ...arms]) { l.rotation.set(0, 0, 0); l.scale.y = 1; l.userData.j?.rotation.set(0, 0, 0); } (wings || []).forEach(w => w.rotation.set(0, 0, 0)); if (ears) ears.forEach((e, i) => e.rotation.set(0, 0, u.sp === 'hare' ? (i ? -.1 : .1) : 0));
  const [L, Rr] = arms, kn = (l, v) => l.userData.j && (l.userData.j.rotation.x = v), el = v => { kn(L, -v); kn(Rr, -v); };
  const frozen = A === 'freeze', breathe = frozen ? 0 : s(tt * 2.6); body.scale.y = 1 + breathe * .012; head.rotation.z = frozen ? 0 : s(tt * 1.3) * .03; if (talking) head.rotation.x = s(t * 9) * .035;
  if (L) { L.rotation.z = -.06 - breathe * .02; Rr.rotation.z = .06 + breathe * .02; el(.14); }
  if (LOCO.includes(A)) { const [am, len] = STEP[A], k = animal ? (u.kind === 'bird' ? .38 : .62) : 1, q = s(dist * Math.PI / (len * k)), cs = Math.cos(dist * Math.PI / (len * k)), am2 = u.kind === 'bird' ? am * .8 : am;
    if (u.kind === 'quad') legs.forEach((l, i) => l.rotation.x = (i === 0 || i === 3 ? q : -q) * am2); else legs.forEach((l, i) => { l.rotation.x = (i ? -q : q) * am2; kn(l, Math.max(0, (i ? cs : -cs)) * (A === 'run' ? 1.5 : .9)); });
    if (L) { L.rotation.x = -q * am * .8; Rr.rotation.x = q * am * .8; el(A === 'run' ? 1.3 : .3); } body.position.y = Math.abs(cs) * (A === 'run' ? .16 : .05) * (animal ? .6 : 1); body.rotation.z = q * .03; if (A === 'run' && !animal) body.rotation.x = .16; if (u.kind === 'bird') head.rotation.x = q * .12;
    if (A === 'creep' && !animal) { body.rotation.x = .22; L.rotation.x = Rr.rotation.x = -.9; el(.9); } return; }
  if (animal) { const lift = Math.abs(s(tt * 8));
    if (u.kind === 'quad') {
      if (A === 'sit' || A === 'eat' || A === 'groom' || A === 'hold') { body.rotation.x = -.5; body.position.y = .2; legs[0].rotation.x = legs[1].rotation.x = .5; legs[0].scale.y = legs[1].scale.y = 1.5; legs[2].rotation.x = legs[3].rotation.x = -.8; head.rotation.x = .48 + (A === 'eat' ? .25 + Math.abs(s(tt * 7)) * .16 : 0); }
      if (A === 'groom') { const q = s(tt * 7); legs[0].scale.y = legs[1].scale.y = 1.15; legs[0].rotation.x = -1.5 + q * .28; legs[1].rotation.x = -1.5 - q * .28; legs[0].rotation.z = .22; legs[1].rotation.z = -.22; head.rotation.x = .68 + Math.abs(q) * .08; head.rotation.z = q * .1; if (ears && u.sp === 'hare') ears.forEach((e, i) => e.rotation.x = .35 + (i ? q : -q) * .2); }
      if (A === 'lie') { body.position.y = -.4; legs.forEach((l, i) => l.rotation.x = i < 2 ? -1.45 : 1.45); head.rotation.x = .1; }
      if (A === 'dance') { const q = s(tt * 7); body.rotation.x = -1.2; body.position.set(q * .12, .62 + lift * .2, .3); head.rotation.x = 1.15; head.rotation.z = q * .22; legs[0].rotation.x = -.6 + q * .9; legs[1].rotation.x = -.6 - q * .9; legs[2].rotation.x = 1.1 + Math.max(0, q) * -1.0; legs[3].rotation.x = 1.1 + Math.max(0, -q) * -1.0; if (ears) ears.forEach((e, i) => e.rotation.z = (i ? -1 : 1) * (.15 + Math.abs(q) * .3)); }
      if (A === 'point') { legs[1].rotation.x = -1.4; }
    } else {
      if (A === 'sit' || A === 'lie') body.position.y = -.28;
      if (A === 'eat') { body.rotation.x = .35 + Math.abs(s(tt * 6)) * .25; }
      if (['cheer', 'wave', 'scared', 'float', 'dance', 'angry', 'fly'].includes(A)) wings.forEach((w, i) => w.rotation.z = (i ? 1 : -1) * (-.9 - s(tt * 18) * .6) * -1);
      if (A === 'dance') body.rotation.y = s(tt * 5) * .5;
    }
    if (A === 'jump' || A === 'cheer' || (u.kind === 'bird' && A === 'dance')) body.position.y += lift * .4; if (A === 'scared') body.position.x = s(tt * 46) * .03; if (A === 'laugh') body.position.y = Math.abs(s(tt * 14)) * .07; if (A === 'fall') { body.rotation.z = ease(t / .4) * 1.5; body.position.y = ease(t / .4) * .3; } return; }
  if (A === 'jump') { const q = Math.abs(s(tt * 6)); body.position.y = q * .8; L.rotation.x = Rr.rotation.x = -2.6; legs.forEach(l => { l.rotation.x = -.5 * q; kn(l, .9 * q); }); }
  if (A === 'cheer') { const q = Math.abs(s(tt * 8)); body.position.y = q * .28; L.rotation.x = Rr.rotation.x = Math.PI; L.rotation.z = .3 + s(tt * 16) * .12; Rr.rotation.z = -.3 - s(tt * 16) * .12; legs.forEach(l => { l.rotation.x = -.3 * q; kn(l, .6 * q); }); }
  if (A === 'wave') { Rr.rotation.z = 2.45 + s(tt * 10) * .12; Rr.userData.j.rotation.z = s(tt * 10) * .45; kn(Rr, 0); head.rotation.z = -.08; }
  if (A === 'scared') { body.position.x = s(tt * 46) * .03; L.rotation.x = Rr.rotation.x = -1.1; L.rotation.z = .3; Rr.rotation.z = -.3; el(1.5); legs.forEach(l => { l.rotation.x = -.2; kn(l, .35); }); body.position.y = -.03; }
  if (A === 'float') { body.rotation.z = s(tt * 1.7) * .16; body.rotation.x = -.12 + s(tt * 1.3) * .1; L.rotation.z = -1.0 + s(tt * 4) * .35; Rr.rotation.z = 1.0 - s(tt * 4) * .35; legs.forEach((l, i) => { l.rotation.x = s(tt * 4 + i * 3) * .4; kn(l, .5); }); }
  if (A === 'point') { Rr.rotation.x = -1.5; Rr.rotation.z = -.12; kn(Rr, 0); }
  if (A === 'pointup') { Rr.rotation.z = 2.9; kn(Rr, 0); head.rotation.x = -.3; }
  if (A === 'hold') { L.rotation.x = Rr.rotation.x = -.75 + s(tt * 2) * .03; L.rotation.z = .2; Rr.rotation.z = -.2; el(.75); }
  if (A === 'phone') { Rr.rotation.x = -1.2; Rr.rotation.z = -.1; kn(Rr, -1.75); head.rotation.z = -.1; }
  if (A === 'strain') { L.rotation.x = Rr.rotation.x = -2.9; body.position.x = s(tt * 38) * .035; body.position.y = -.03; head.rotation.x = -.25; legs[0].rotation.z = -.2; legs[1].rotation.z = .2; }
  if (A === 'sit' || A === 'eat') { const hi = !Array.isArray(a.y) && a.y > .2; body.position.y = -.62; legs.forEach(l => { l.rotation.x = -1.5; kn(l, hi ? 1.45 : 0); }); L.rotation.x = Rr.rotation.x = -.6; el(.5); }
  if (A === 'eat') { const q = Math.abs(s(tt * 6)); Rr.rotation.x = -1.1; kn(Rr, -1.1 - q * .7); head.rotation.x = q * .1; }
  if (A === 'laugh') { body.rotation.x = -.1 + Math.abs(s(tt * 14)) * .08; L.rotation.x = Rr.rotation.x = -.5; L.rotation.z = .35; Rr.rotation.z = -.35; el(1.3); }
  if (A === 'dance') { const q = s(tt * 7); body.position.y = Math.abs(q) * .16; body.rotation.y = s(tt * 3.5) * .4; L.rotation.x = -1.6 + q * 1.0; Rr.rotation.x = -1.6 - q * 1.0; el(.6); legs.forEach((l, i) => { const k = Math.max(0, i ? q : -q); l.rotation.x = -.8 * k; kn(l, .9 * k); }); }
  if (A === 'ballet') { body.rotation.y = tt * 6; L.rotation.z = -2.6; Rr.rotation.z = 2.6; legs[1].rotation.x = 1.2; }
  if (A === 'lie') { body.rotation.x = -Math.PI / 2; body.position.y = .35; }
  if (A === 'fall') { const q = ease(t / .5); body.rotation.x = -q * 1.5; body.position.y = q * .35; L.rotation.x = Rr.rotation.x = -2.6 * q; }
  if (A === 'sneeze') { const q = t / D, w = q < .6 ? ease(q / .6) : 0, z = q >= .6 ? Math.exp(-(q - .6) * 9) : 0; head.rotation.x = -.55 * w + .75 * z; body.rotation.x = -.2 * w + .45 * z; L.rotation.x = Rr.rotation.x = -.6 * w - 1.6 * z; }
  if (A === 'hug') { L.rotation.x = Rr.rotation.x = -1.4; L.rotation.z = .3; Rr.rotation.z = -.3; L.userData.j.rotation.z = Math.min(.8, .8); Rr.userData.j.rotation.z = -.8; kn(L, 0); kn(Rr, 0); }
  if (A === 'handsup') { L.rotation.z = -2.7; Rr.rotation.z = 2.7; kn(L, 0); kn(Rr, 0); }
  if (A === 'shrug') { L.rotation.z = -.35; Rr.rotation.z = .35; L.rotation.x = Rr.rotation.x = -.3; el(1.3); head.rotation.z = .14; }
  if (A === 'cry') { L.rotation.x = Rr.rotation.x = -1.5; L.rotation.z = .3; Rr.rotation.z = -.3; el(1.7); head.rotation.x = .2; body.position.y = s(tt * 16) * .015; }
}

// ------------------------------------------------------------ Gegenstaende
const OBJ = {
  backpack: o => grp(at(box(.95, 1.05, .46, o.color || '#e8453c', .16), 0, .52, 0), at(box(.7, .46, .16, '#b8322b', .08), 0, .32, .28), at(box(.4, .1, .1, '#b8322b', .04), 0, 1.08, 0)),
  cabbage: () => { const g = grp(at(ball(.42, '#8ed16a'), 0, .42, 0)); for (let i = 0; i < 7; i++) { const l = box(.5, .56, .08, i % 2 ? '#6fbf4f' : '#a8e07f', .06); l.rotation.set(-.35, i * .9, 0, 'YXZ'); g.add(at(l, Math.sin(i * .9) * .36, .36, Math.cos(i * .9) * .36)); } return g; },
  paper: o => { const g = grp(box(1.5, 2.0, .05, '#fff8e3', .03)); if (o.text) { const t = textPlane(o.text, 1.7, { fg: o.ink || '#2b2433', stroke: null, pad: 4 }), w = t.geometry.parameters.width; if (w > 1.3) t.scale.setScalar(1.3 / w); g.add(at(t, 0, 0, .04)); } return g; },
  key: () => { const r = new T.Mesh(new T.TorusGeometry(.26, .08, 10, 22), mat('#ffcf3f')); return grp(at(r, 0, .55, 0), at(box(.12, .8, .1, '#ffcf3f', .03), 0, 0, 0), at(box(.3, .1, .1, '#ffcf3f', .02), .14, -.3, 0), at(box(.24, .1, .1, '#ffcf3f', .02), .12, -.12, 0)); },
  watch: () => { const g = grp(at(box(.34, 1.5, .1, '#8f5c33', .04), 0, 0, -.06)); const c = cyl(.4, .4, .14, '#ffcf3f', 24), f = cyl(.32, .32, .16, '#fff', 24); c.rotation.x = f.rotation.x = Math.PI / 2; g.add(c, f, at(box(.05, .22, .04, '#222', .01), 0, .1, .1), at(box(.16, .05, .04, '#222', .01), .07, 0, .1)); return g; },
  lantern: o => grp(at(box(.5, .1, .5, '#3b4152', .03), 0, .05, 0), at(box(.4, .55, .4, 0, .05, glow('#ffd978', o.on === false ? .05 : 1)), 0, .38, 0), at(box(.52, .1, .52, '#3b4152', .03), 0, .7, 0), at(new T.Mesh(new T.TorusGeometry(.18, .035, 8, 18), mat('#3b4152')), 0, .9, 0)),
  suitcase: o => grp(at(box(1.1, .85, .42, o.color || '#a8643a', .08), 0, .46, 0), at(box(.4, .1, .1, '#5c3520', .03), 0, .95, 0), at(box(.12, .87, .44, '#5c3520', .02), -.32, .46, 0), at(box(.12, .87, .44, '#5c3520', .02), .32, .46, 0)),
  scarf: o => grp(at(box(1.1, .2, .5, o.color || '#e63946', .09), 0, .1, 0), at(box(.9, .18, .44, '#fff', .08), .05, .28, 0), at(box(1.0, .18, .46, o.color || '#e63946', .08), 0, .45, 0)),
  specs: () => { const g = new T.Group(); for (const x of [-.34, .34]) g.add(at(new T.Mesh(new T.TorusGeometry(.26, .05, 8, 22), mat('#22242c')), x, 0, 0)); g.add(box(.2, .06, .05, '#22242c', .02)); return g; },
  tophat: () => grp(at(cyl(.7, .7, .08, '#1d1f2a', 24), 0, .04, 0), at(cyl(.43, .46, .68, '#1d1f2a', 24), 0, .4, 0), at(cyl(.47, .47, .13, '#c0273d', 24), 0, .16, 0)),
  mirror: o => grp(at(box(2.5, 4.3, .2, '#c98f3a', .1), 0, 2.2, 0), at(box(2.1, 3.9, .22, 0, .05, mat('#cfe9f5')), 0, 2.2, 0)),
  frame: o => { const g = grp(at(box(2.3, 2.8, .14, '#c98f3a', .06), 0, 0, 0), at(box(1.95, 2.45, .16, o.bg || '#5b7a6a', .02), 0, 0, 0)); if (o.who && S.cast[o.who]) { const q = makeChar(S.cast[o.who]); pose(q, { anim: 'freeze', face: o.face || 'neutral' }, 0, 1, false); q.scale.set(.62, .62, .1); g.add(at(q, 0, -1.3, .12)); } else if (o.text) g.add(at(textPlane(o.text, 1.4, { stroke: null }), 0, 0, .1)); return g; },
  pizza: () => { const g = grp(at(cyl(.8, .8, .1, '#e8b25a', 24), 0, .05, 0), at(cyl(.68, .68, .12, '#ffd75e', 24), 0, .07, 0)); for (let i = 0; i < 6; i++) g.add(at(cyl(.12, .12, .14, '#d8433c', 12), Math.cos(i * 1.05) * .42, .08, Math.sin(i * 1.05) * .42)); return g; },
  pool: o => grp(at(cyl(o.r || 2.4, o.r || 2.4, .7, '#4aa3ff', 32), 0, .35, 0), at(cyl((o.r || 2.4) * .92, (o.r || 2.4) * .92, .72, 0, 32, mat('#9fe6ff')), 0, .36, 0)),
  mic: () => grp(at(cyl(.4, .46, .1, '#2b2f3d', 18), 0, .05, 0), at(cyl(.05, .05, 1.5, '#8a8f9c', 8), 0, .8, 0), at(ball(.18, '#22242c'), 0, 1.62, .04)),
  bowl: o => grp(at(cyl(.5, .38, .3, o.color || '#4aa3ff', 20), 0, .15, 0), at(cyl(.42, .42, .06, o.fill || '#a8643a', 18), 0, .3, 0)),
  vase: o => grp(at(cyl(.2, .3, .7, o.color || '#4ac3ff', 16), 0, .35, 0), at(ball(.24, '#ff6fae'), 0, .85, 0)),
  fence: o => { const g = new T.Group(), n = o.n || 8; for (let i = 0; i < n; i++) g.add(at(box(.22, 1.3, .1, '#fff', .05), (i - (n - 1) / 2) * .5, .65, 0)); g.add(at(box(n * .5, .14, .08, '#e7ebf2', .03), 0, .9, -.06), at(box(n * .5, .14, .08, '#e7ebf2', .03), 0, .45, -.06)); return g; },
  bus: () => { const g = grp(at(box(6.4, 2.5, 2.2, '#ffc53d', .25), 0, 1.75, 0), at(box(6.45, .2, 2.25, '#2b2f3d', .05), 0, 1.2, 0)); for (let i = 0; i < 5; i++) g.add(at(box(.9, .8, .1, 0, .06, mat('#bfe6ff')), -2.4 + i * 1.1, 2.2, 1.08)); g.add(at(box(.8, 1.9, .1, '#8fd4ff', .05), 2.7, 1.5, 1.09)); for (const x of [-2, 2]) for (const z of [-.95, .95]) { const w = cyl(.5, .5, .3, '#22242c', 18); w.rotation.x = Math.PI / 2; g.add(at(w, x, .5, z)); } return g; },
  coop: () => { const g = OBJ.house({ w: 3.4, h: 2.4, color: '#c4483c', roof: '#7a4d2c' }); g.add(at(box(2.2, .12, 1.0, '#a86c3c', .03), 0, .3, 2.6)); return g; },
  nest: () => grp(at(cyl(1.0, .8, .34, '#b98a4b', 14), 0, .17, 0), at(cyl(.8, .8, .1, '#d8b070', 14), 0, .33, 0)),
  eye2: o => { const g = grp(at(box(1.7, 3.0, .9, 0, .4, mat('#0b0812')), 0, -.9, -.5)); for (const x of [-.36, .36]) g.add(at(ball(.22, 0, glow(o.color || '#ffe14a', 1)), x, 0, 0), at(box(.09, .28, .06, 0, .03, mat('#0b0812')), x, 0, .21)); return g; },
  tree: o => { const g = grp(at(cyl(.22, .3, 1.5, '#7a4d2c', 8), 0, .75, 0)); const c = o.color || '#4fae46'; g.add(at(box(2.1, 1.3, 2.1, c, .35), 0, 2.1, 0), at(box(1.5, 1.1, 1.5, c, .32), .1, 3.1, 0)); return g; },
  house: o => { const g = new T.Group(), w = o.w || 4.4, h = o.h || 3.6, c = o.color || '#ffb35c', rc = o.roof || '#c4483c'; g.add(at(box(w, h, 4, c, .08), 0, h / 2, 0)); const r = cyl(0, w * .86, 1.9, rc, 4); r.rotation.y = Math.PI / 4; g.add(at(r, 0, h + .92, 0)); g.add(at(box(1.0, 1.8, .16, o.door || '#7b4a2d', .05), 0, .9, 2.02), at(ball(.08, '#ffd54a'), .32, .9, 2.14)); for (const x of [-1, 1]) { g.add(at(box(.96, .96, .12, '#fff', .04), x * w * .31, 2.1, 2.02), at(box(.76, .76, .14, 0, .02, o.lit ? glow('#ffd978', .9) : mat('#8fd4ff')), x * w * .31, 2.1, 2.04)); } return g; },
  shop: o => { const g = grp(at(box(6, 4.4, 4, o.color || '#e9edf5', .08), 0, 2.2, 0), at(box(2, 2.4, .2, '#5b6e8c', .05), 0, 1.2, 2.02), at(box(6.3, .4, 4.3, '#5d6b86', .06), 0, 4.5, 0)); for (const x of [-2.1, 2.1]) g.add(at(box(1.3, 1.5, .16, 0, .03, mat('#9adfff')), x, 1.7, 2.02)); if (o.columns) for (const x of [-2.8, -1.3, 1.3, 2.8]) g.add(at(cyl(.24, .28, 4.1, '#fff', 14), x, 2.05, 2.5)); const t = textPlane(o.text || 'SHOP', 1.0, { bg: o.signbg || '#2457c5', fg: '#fff', stroke: null }); g.add(at(t, 0, 3.6, o.columns ? 2.85 : 2.1)); return g; },
  sign: o => { const t = textPlane(o.text || '!', o.size || .9, { bg: o.bg || '#2b9348', fg: '#fff', stroke: null }); const g = grp(at(cyl(.09, .09, 2.2, '#8a8f9c', 10), 0, 1.1, -.05), at(t, 0, 2.5, 0)); return g; },
  float_text: o => textPlane(o.text || '', o.size || 1, { fg: o.color || '#ffe14a' }),
  car: o => { const c = o.color || (o.police ? '#f4f6fb' : '#e8453c'), g = grp(at(box(2.0, .75, 4.0, c, .2), 0, .75, 0), at(box(1.7, .75, 2.0, '#bfe6ff', .18), 0, 1.4, -.2), at(box(1.74, .14, 1.9, c, .06), 0, 1.8, -.2)); for (const x of [-.95, .95]) for (const z of [-1.2, 1.2]) { const w = cyl(.42, .42, .3, '#22242c', 18); w.rotation.z = Math.PI / 2; g.add(at(w, x, .42, z)); } for (const x of [-.65, .65]) g.add(at(box(.36, .22, .1, 0, .04, glow('#fff3b0', .9)), x, .82, 2.0)); if (o.police) { g.add(at(box(.5, .22, .3, 0, .05, glow('#ff2d3d', 1)), -.35, 1.98, -.2), at(box(.5, .22, .3, 0, .05, glow('#2d6bff', 1)), .35, 1.98, -.2), at(box(2.04, .3, 3.0, '#2457c5', .05), 0, .85, 0)); } return g; },
  lamp: o => grp(at(cyl(.09, .13, 3.6, '#3b4152', 10), 0, 1.8, 0), at(box(.5, .5, .5, 0, .1, glow('#ffe7a0', o.on === false ? .1 : 1)), 0, 3.75, 0)),
  mailbox: () => grp(at(cyl(.09, .09, 1.1, '#8a6a4a', 8), 0, .55, 0), at(box(.6, .5, .9, '#d8433c', .16), 0, 1.3, 0)),
  bench: () => grp(at(box(2.4, .16, .8, '#a86c3c', .05), 0, .7, 0), at(box(2.4, .7, .14, '#a86c3c', .05), 0, 1.25, -.36), at(box(.16, .7, .7, '#4a4f5c', .04), -.95, .35, 0), at(box(.16, .7, .7, '#4a4f5c', .04), .95, .35, 0)),
  table: o => { const g = grp(at(box(o.w || 3, .18, 1.6, o.color || '#b77b48', .06), 0, 1.35, 0)); for (const x of [-1, 1]) for (const z of [-.55, .55]) g.add(at(box(.16, 1.3, .16, '#8f5c33', .03), x * ((o.w || 3) / 2 - .2), .65, z)); return g; },
  chair: o => grp(at(box(1, .16, 1, o.color || '#d9774c', .05), 0, .86, 0), at(box(1, 1.3, .16, o.color || '#d9774c', .05), 0, 1.5, -.46), at(box(.8, .8, .8, '#8f5c33', .04), 0, .42, 0)),
  cake: o => { const g = grp(at(cyl(.8, .8, .5, '#fff0f4', 24), 0, .25, 0), at(cyl(.56, .56, .42, '#ff8fb6', 24), 0, .7, 0)); for (let i = 0; i < 5; i++) g.add(at(cyl(.04, .04, .3, ['#4ac3ff', '#ffe14a', '#7be07b'][i % 3], 6), Math.cos(i * 1.257) * .34, 1.05, Math.sin(i * 1.257) * .34), at(ball(.07, 0, glow('#ffb53d', 1)), Math.cos(i * 1.257) * .34, 1.26, Math.sin(i * 1.257) * .34)); return g; },
  food: o => grp(at(cyl(.6, .5, .1, '#fff', 20), 0, .05, 0), at(box(.7, .26, .5, '#e3522f', .06), 0, .22, 0), at(box(.72, .08, .52, '#ffd35a', .03), 0, .38, 0)),
  moneybag: () => { const g = grp(at(ball(.75, '#c9a266'), 0, .72, 0), at(cyl(.34, .2, .36, '#c9a266', 12), 0, 1.5, 0), at(cyl(.25, .25, .1, '#7a5a2c', 12), 0, 1.34, 0)); g.add(at(textPlane('$', .8, { fg: '#2f7d32', stroke: null, pad: 8 }), 0, .72, .77)); return g; },
  flower: o => { const g = grp(at(cyl(.05, .05, .9, '#3f9b43', 6), 0, .45, 0)), c = o.color || '#ff6fae'; for (let i = 0; i < 6; i++) g.add(at(ball(.17, c), Math.cos(i * 1.047) * .25, .98 + Math.sin(i * 1.047) * .25, 0)); g.add(at(ball(.16, '#ffd93d'), 0, .98, .06)); return g; },
  pepper: () => { const g = grp(at(cyl(.28, .34, .8, '#f3f3f3', 14), 0, .4, 0), at(cyl(.3, .3, .2, '#8c919c', 14), 0, .9, 0)); g.add(at(textPlane('PEPPER', .24, { fg: '#222', stroke: null, pad: 4 }), 0, .42, .36)); return g; },
  bars: o => { const g = grp(at(box(6, .24, .24, '#4a5060', .05), 0, 4.4, 0), at(box(6, .24, .24, '#4a5060', .05), 0, .15, 0)); for (let i = 0; i < 11; i++) g.add(at(cyl(.08, .08, 4.3, '#6b7285', 10), -2.8 + i * .56, 2.25, 0)); return g; },
  gift: o => grp(at(box(1.1, 1, 1.1, o.color || '#7b5cff', .06), 0, .5, 0), at(box(.2, 1.03, 1.13, '#ffd93d', .02), 0, .5, 0), at(box(1.13, 1.03, .2, '#ffd93d', .02), 0, .5, 0), at(ball(.2, '#ffd93d'), -.16, 1.12, 0), at(ball(.2, '#ffd93d'), .16, 1.12, 0)),
  megaphone: () => { const c = cyl(.5, .14, .9, '#ff5a3c', 18); c.rotation.x = Math.PI / 2; return grp(c); },
  bed: o => grp(at(box(2.2, .6, 3.8, '#8f5c33', .08), 0, .4, 0), at(box(2.05, .4, 3.6, '#fff', .12), 0, .8, 0), at(box(2.1, .42, 2.3, o.color || '#4aa3ff', .12), 0, .86, .7), at(box(1.4, .3, .7, '#fff', .13), 0, 1.1, -1.3)),
  clock: o => { const g = grp(at(cyl(1, 1, .18, '#fff', 32), 0, 0, 0)); g.children[0].rotation.x = Math.PI / 2; g.add(at(box(.1, .56, .05, '#222', .02), 0, .25, .12), at(box(.07, .8, .05, '#d22', .02), 0, .38, .14)); return g; },
  door: o => grp(at(box(2.4, 4.2, .3, o.frame || '#fff', .06), 0, 2.1, 0), at(box(1.9, 3.8, .34, 0, .04, o.glow ? glow('#fff6cf', 1.6) : mat(o.color || '#7b4a2d')), 0, 2.0, 0)),
  boxpack: o => { const g = grp(at(box(3, 4.6, 1.6, o.color || '#ff5a7a', .05), 0, 2.3, 0), at(box(2.4, 2.9, .1, 0, .03, mat('#c7ecff')), 0, 1.95, .8)); g.add(at(textPlane(o.text || 'TOWN KID', .62, { fg: '#fff', stroke: '#222' }), 0, 3.95, .87)); if (o.who && S.cast[o.who]) { const q = person(S.cast[o.who]); pose(q, { anim: 'freeze', face: 'frozen' }, 0, 1, false); q.scale.setScalar(.78); g.add(at(q, 0, .55, .95)); } return g; },
  coin: () => { const c = cyl(.5, .5, .14, '#ffcf3f', 24); c.rotation.x = Math.PI / 2; return grp(c); },
  rock: o => box(1.2, .9, 1, o.color || '#8a909c', .3), crate: o => box(1.2, 1.2, 1.2, o.color || '#b77b48', .06), phone: () => grp(box(.62, 1.14, .1, '#1b1e28', .08), at(box(.54, .98, .04, 0, .03, glow('#7fd4ff', .8)), 0, 0, .05)),
  balloon: o => grp(at(ball(.55, o.color || '#ff4d6d'), 0, 0, 0), at(cyl(.012, .012, 1.4, '#fff', 4), 0, -1.2, 0)), slippers: () => grp(at(box(.4, .22, .7, '#ff8fb6', .1), -.28, .11, 0), at(box(.4, .22, .7, '#ff8fb6', .1), .28, .11, 0)),
  ufo: () => grp(at(cyl(1.0, 2.2, .5, '#9aa4ba', 28), 0, 0, 0), at(ball(.95, 0, mat('#8ff0c8', { transparent: true, opacity: .75 })), 0, .35, 0), at(cyl(1.3, .6, .3, 0, 24, glow('#aaffdd', 1)), 0, -.35, 0)), statue: o => { const p = person({ skin: 'grey', shirt: '#b9bec9', pants: '#a5abb8', shoes: '#a5abb8', hairColor: '#9da3b0' }); return grp(at(box(2, 1, 2, '#8a909c', .06), 0, .5, 0), at(p, 0, 1, 0)); },
};

// ------------------------------------------------------------ Orte
const PAL = ['#ff9e57', '#6cc6ff', '#ffd75e', '#ff8fb0', '#8fdc7a', '#b79bff', '#7fe0d0'], ROOF = ['#b8453a', '#3f5fa8', '#8a4fa0', '#c96f2e', '#3f8f6a'];
function town(g, seed, lit, o = {}) { // Vordergrund = gepflasterter Platz (hier stehen die Figuren), Strasse und Haeuserzeile dahinter. o.road: Figuren stehen an der Strasse
  const r = rng(seed * 97 + 5), rz = o.road ? 0 : -6.6, rw = o.road ? 9 : 3.8, gaps = o.gaps || [], free = (x, w) => gaps.every(([a, b]) => Math.abs(x - a) > b + w);
  g.add(at(box(200, .4, 200, '#7ccb5b', 0), 0, -.22, 0), at(box(200, .1, rw, '#59606e', 0), 0, .0, rz)); if (o.road) g.add(at(box(200, .22, 2.2, '#c9ced8', .02), 0, .03, -5.4), at(box(200, .22, 2.2, '#c9ced8', .02), 0, .03, 5.4)); else { g.add(at(box(200, .1, 13, '#d9d3c7', 0), 0, -.045, 1.8), at(box(200, .2, .3, '#b9bec9', .02), 0, .02, -4.6), at(box(200, .2, 1.1, '#c9ced8', .02), 0, .0, -9.1)); for (let i = -14; i < 15; i++) g.add(at(box(.05, .02, 13, '#bfb8aa', 0), i * 2.2, .006, 1.8)); for (let i = -2; i < 4; i++) g.add(at(box(64, .02, .05, '#bfb8aa', 0), 0, .006, i * 2.2)); }
  for (let i = -16; i < 17; i++) g.add(at(box(1.6, .02, .2, '#f7f1cf', 0), i * 3.6, .06, rz));
  for (let i = -7; i < 8; i++) { const x = i * 6.4 + r() * .8, h = 3.2 + r() * 1.6, zz = (o.road ? -10.5 : -12) - r() * 1.2, c = PAL[Math.floor(r() * 7)], ro = ROOF[Math.floor(r() * 5)], tr = r() > .35, tc = r() > .5; if (free(x, 2.6)) g.add(at(OBJ.house({ color: c, roof: ro, h, lit }), x, 0, zz)); if (tr && free(x + 3.2, 1.1)) g.add(at(OBJ.tree({ color: tc ? '#4fae46' : '#64c152' }), x + 3.2, 0, o.road ? -8.1 : -10.2)); if (i % 2 && free(x + 1, .3)) g.add(at(OBJ.lamp({ on: lit }), x + 1, 0, o.road ? -4.8 : -9.0)); }
  for (let i = -8; i < 9; i++) { const h = 5 + r() * 9; g.add(at(box(4 + r() * 2, h, 4, ['#9db4d6', '#c2b4e0', '#a9d0cf'][Math.floor(r() * 3)], .06), i * 7.5, h / 2, -26 - r() * 8)); }
  for (let i = -6; i < 7; i++) { const h = 9 + r() * 10, m = cyl(0, 12 + r() * 6, h, '#79a98c', 5); g.add(at(m, i * 17, h / 2 - 1, -64)); }
}
function room(g, o = {}) {
  const w = o.wall || '#ffe0b8', fl = o.floor || '#c98f5a'; g.add(at(box(14, .3, 40, fl, 0), 0, -.15, 14), at(box(14, 9, .3, w, 0), 0, 4.5, -5), at(box(.3, 9, 40, w, 0), -7, 4.5, 14), at(box(.3, 9, 40, w, 0), 7, 4.5, 14)); for (let i = -6; i < 7; i++) g.add(at(box(.05, .02, 40, '#' + new T.Color(fl).multiplyScalar(.72).getHexString(), 0), i * 1.1, .02, 14)); g.add(at(box(14, .36, .1, '#fff', .02), 0, .2, -4.8)); if (o.ceil) g.add(at(box(14, .3, 12, '#fff', 0), 0, o.ceil, 0));
}
const INSIDE = ['room', 'kitchen', 'class', 'jail', 'shelf', 'cellar', 'parlor'], TOWNS = ['street', 'bank', 'townhall', 'school', 'road'];
const SETS = {
  street: (g, o) => town(g, o.seed || 1, o.time === 'night', o),
  bank: (g, o) => { town(g, o.seed || 2, o.time === 'night', { ...o, gaps: [[0, 3.3]] }); g.add(at(OBJ.shop({ text: 'BANK', columns: 1 }), 0, 0, -11.6)); }, townhall: (g, o) => { town(g, o.seed || 3, o.time === 'night', { ...o, gaps: [[0, 3.3]] }); g.add(at(OBJ.shop({ text: 'TOWN HALL', columns: 1, color: '#fff3dc', signbg: '#a0303c' }), 0, 0, -11.6)); },
  school: (g, o) => { town(g, o.seed || 4, o.time === 'night', { ...o, gaps: [[0, 3.3]] }); g.add(at(OBJ.shop({ text: 'SCHOOL', color: '#e2764f', signbg: '#23406e' }), 0, 0, -11.6)); },
  road: (g, o) => town(g, o.seed || 6, o.time === 'night', { ...o, road: 1 }),
  yard: (g, o) => { town(g, o.seed || 7, o.time === 'night', { ...o, road: 1, gaps: [[0, 60]] }); g.add(at(box(60, .14, 13, '#7ccb5b', 0), 0, .04, 1), at(box(2.2, .06, 9, '#d9d3c7', .02), 0, .12, 1.4), at(OBJ.house({ w: 6.4, h: 4.2, color: o.color || '#8fd0ff', roof: o.roof || '#3f5fa8', lit: o.time === 'night' }), 0, 0, -7.2), at(box(3.4, .3, 1.7, '#b77b48', .05), 0, .15, -4.5), at(OBJ.fence({ n: 9 }), -5.2, 0, -3.6), at(OBJ.fence({ n: 9 }), 5.2, 0, -3.6), at(OBJ.tree({}), -6.2, 0, -7), at(OBJ.tree({ color: '#64c152' }), 6.4, 0, -7.6)); for (const x of [-3, 3]) g.add(at(OBJ.house({ color: PAL[x + 3 ? 2 : 4], roof: ROOF[x + 3 ? 1 : 3] }), x * 4, 0, -9)); },
  lake: (g, o) => { const r = rng(41); g.add(at(box(200, .4, 200, '#7ccb5b', 0), 0, -.2, 0), at(box(200, .05, 26, '#59b7e8', 0), 0, .02, -18)); for (let i = 0; i < 26; i++) { const x = (r() - .5) * 60; g.add(at(OBJ.tree({ color: ['#4fae46', '#3f9b4f'][i % 2] }), x, 0, -33 - r() * 8)); } for (let i = 0; i < 18; i++) g.add(at(box(.1, .9 + r() * .7, .1, '#4f8f46', .02), (r() - .5) * 22, .5, -4.9 - r() * .8)); g.add(at(box(2.6, .2, 9, '#a86c3c', .03), 0, .18, -8.4)); },
  farm: (g, o) => { const r = rng(61); g.add(at(box(200, .4, 200, '#86c95f', 0), 0, -.2, 0), at(box(200, .04, 9, '#c9a46a', 0), 0, .02, 1)); g.add(at(OBJ.coop(), 3.6, 0, -7.4), at(OBJ.house({ w: 6, h: 4.6, color: '#b8453a', roof: '#5b3a2a', lit: o.time === 'night' }), -5.5, 0, -12)); for (let i = -4; i < 5; i++) g.add(at(OBJ.fence({ n: 8 }), i * 4, 0, -4.6)); for (let i = 0; i < 16; i++) g.add(at(OBJ.tree({}), (r() - .5) * 60, 0, -18 - r() * 12)); },
  cellar: (g, o) => { room(g, { wall: '#6a6078', floor: '#4f4659' }); for (const x of [-4.6, 4.6]) g.add(at(box(2, 1.6, 1.2, '#7a4d2c', .05), x, .8, -4.1), at(box(1.3, 1.2, 1.1, '#8f5c33', .05), x, 2.2, -4.1)); },
  parlor: (g, o) => { room(g, { wall: o.wall || '#b7a1d6', floor: '#a06a42', ceil: o.ceil }); g.add(at(box(5, .06, 3.4, '#c0506a', .02), 0, .04, .2), at(box(2.4, 3.2, .8, '#7a4a30', .05), -5, 1.6, -4.2), at(box(1.5, 1.4, .2, 0, .02, glow('#ff9a4d', .8)), -5, 1.1, -3.76), at(box(2.4, 2.2, .16, '#fff', .05), 4.2, 5, -4.8), at(box(2.0, 1.8, .18, 0, .02, glow(o.time === 'night' ? '#1c2c5c' : '#9fe0ff', .5)), 4.2, 5, -4.78)); },
  park: (g, o) => { const r = rng((o.seed || 5) * 31); g.add(at(box(200, .4, 200, '#7ccb5b', 0), 0, -.2, 0), at(box(3, .06, 80, '#e6cf9c', 0), 0, .02, 0)); for (let i = 0; i < 34; i++) { const x = (r() - .5) * 46, z = -5 - r() * 34; if (Math.abs(x) > 2.6) g.add(at(OBJ.tree({ color: ['#4fae46', '#64c152', '#3f9b4f'][i % 3] }), x, 0, z)); } for (let i = 0; i < 40; i++) { const x = (r() - .5) * 20; if (Math.abs(x) > 1.8) { const f = OBJ.flower({ color: PAL[i % 7] }); f.scale.setScalar(.6); g.add(at(f, x, 0, 3 - r() * 9)); } } },
  room: (g, o) => { room(g, { wall: o.wall, floor: o.floor, ceil: o.ceil }); g.add(at(box(2.8, 2.4, .16, '#fff', .05), 3.4, 5.2, -4.8), at(box(2.4, 2.0, .18, 0, .02, o.time === 'night' ? glow('#1c2c5c', .5) : glow('#9fe0ff', .5)), 3.4, 5.2, -4.78)); },
  kitchen: (g, o) => { room(g, { wall: '#bfe8dc', floor: '#e9dcc6' }); g.add(at(box(7, 1.9, 1.4, '#fff', .05), -2.6, .95, -4.1), at(box(7.1, .16, 1.5, '#5f6b7d', .03), -2.6, 1.95, -4.1), at(box(1.9, 4.6, 1.6, '#e6eaf0', .1), 3.4, 2.3, -4), at(box(6, 1.6, 1, '#ffb35c', .05), -2.8, 5.4, -4.4), at(box(.1, 1.2, .1, '#8a909c', .02), 2.7, 2.6, -3.15)); if (o.ceil) g.add(at(box(14, .3, 12, '#fff8e8', 0), 0, o.ceil + .15, 0), at(cyl(.7, .9, .5, 0, 20, glow('#fff0b8', .9)), 3, o.ceil - .3, -1)); },
  class: (g, o) => { room(g, { wall: '#ffe9a8', floor: '#d6a468' }); g.add(at(box(8, 3.2, .16, '#8a5a34', .04), 0, 4.2, -4.8), at(box(7.6, 2.8, .18, '#2f6b4f', .02), 0, 4.2, -4.78)); if (o.board) g.add(at(textPlane(o.board, 1.1, { stroke: null }), 0, 4.3, -4.64)); },
  jail: (g, o) => { room(g, { wall: '#7d8494', floor: '#5f6573' }); for (let y = 0; y < 8; y++) for (let i = -6; i < 7; i++) g.add(at(box(1.0, .5, .1, (i + y) % 3 ? '#868d9e' : '#737a8b', .03), i * 1.08 + (y % 2) * .5, .6 + y * .6, -4.82)); },
  sky: (g, o) => { const r = rng(9); g.add(at(box(400, .4, 400, '#7ccb5b', 0), 0, -40, 0)); for (let i = 0; i < 60; i++) g.add(at(OBJ.house({ color: PAL[i % 7], roof: ROOF[i % 5] }), (r() - .5) * 70, -40, (r() - .5) * 70)); g.add(at(box(6, .5, 400, '#59606e', 0), 0, -39.9, 0)); },
  shelf: (g, o) => { g.add(at(box(80, 1, 9, '#a9713f', .1), 0, -.5, 0), at(box(80, 40, .5, '#6a4527', 0), 0, 18, -4.8), at(box(80, 1, 9, '#a9713f', .1), 0, 15, 0)); const N = o.names || ['teacher', 'baker', 'bully', 'girl', 'grandma', 'runner']; if (o.packs !== false) for (let i = -5; i < 5; i++) { const x = (i + .5) * 3.5; if (Math.abs(x) > (o.gap || 0)) { const w = N[(i + 12) % N.length]; g.add(at(OBJ.boxpack({ color: PAL[(i + 7) % 7], text: w.toUpperCase(), who: w }), x, 0, -2.2)); } } },
  void: (g, o) => { g.add(at(box(200, .4, 200, o.floor || '#20232e', 0), 0, -.2, 0)); },
};
const TIMES = { // Himmel oben/unten, Sonne, Umgebung
  day: ['#3aa4ff', '#c8efff', '#fff4dc', 2.6, '#dff1ff', '#8fb56a', 1.55], sunset: ['#5a4bb0', '#ffb077', '#ffc08a', 2.3, '#ffd2c2', '#8a6a5a', 1.2], night: ['#0d1640', '#3a4e96', '#cfdcff', 1.7, '#a3b4ee', '#4a5a8c', 1.75], inside: ['#ffe9c9', '#ffe9c9', '#fff2dc', 1.9, '#fff6e8', '#c9a983', 1.75], spooky: ['#1a0b2e', '#5c2a6b', '#e0c0ff', 1.9, '#cdb2f2', '#5a4670', 1.7], storm: ['#3c4760', '#8492ab', '#dfe8ff', 1.2, '#c2cde2', '#56604f', 1.2],
};

// ------------------------------------------------------------ Shot-Aufbau
const skyCache = {}; let sun, hemi, rim, cur = null;
function sky(t) { return skyCache[t] ||= tex(16, 512, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h), q = TIMES[t]; g.addColorStop(0, q[0]); g.addColorStop(.62, q[1]); g.addColorStop(1, q[1]); c.fillStyle = g; c.fillRect(0, 0, w, h); if (t === 'night' || t === 'spooky') { const r = rng(4); c.fillStyle = '#fff'; } }); }
const setCache = {};
function footprint(g, a, s) { // Grundriss [cx, cz, yaw, hx, hzv, hzh, y0, y1]
  const u = g.userData, k = Array.isArray(a.scale) ? Math.max(...a.scale) : a.scale || 1, An = [].concat(a.anim || 'idle'); let hx = .9, f = .42, b = .42;
  if (u.kind === 'quad') { hx = .5; f = 1.35; b = .95; } else if (u.kind === 'bird') { const q = BIRD[u.sp].s; hx = .42 * q; f = .75 * q; b = .75 * q; }
  else { if (An.some(x => ['sit', 'eat'].includes(x))) f = 1.05; if (An.some(x => ['point'].includes(x))) f = 1.2; if (An.includes('hold') || a.hold) f = 1.3; if (An.includes('hug')) f = .62; if (An.some(x => ['lie', 'fall'].includes(x))) { b = 3.2; f = .4; } if (An.some(x => ['handsup', 'float', 'wave'].includes(x))) hx = 1.05; }
  const yaw = val(a.ry, s, 0) * Math.PI / 180, x = val(a.x, s, 0) + (a.ox || 0), z = val(a.z, s, 0) + (a.oz || 0), y = val(a.y, s, 0), m = (f - b) / 2 * k; return { x: x + Math.sin(yaw) * m, z: z + Math.cos(yaw) * m, yaw, hx: hx * k, hz: (f + b) / 2 * k, y0: y, y1: y + u.h * k };
}
function overlap(p, q) { // Trennachsen-Test: kleinster Verschiebungsvektor oder null
  if (p.y0 > q.y1 - .15 || q.y0 > p.y1 - .15) return null; const ax = [], c = r => [[Math.cos(r.yaw), -Math.sin(r.yaw)], [Math.sin(r.yaw), Math.cos(r.yaw)]], A = c(p), B = c(q); let best = null;
  for (const n of [...A, ...B]) { const R = (r, X) => Math.abs(X[0][0] * n[0] + X[0][1] * n[1]) * r.hx + Math.abs(X[1][0] * n[0] + X[1][1] * n[1]) * r.hz, d = (q.x - p.x) * n[0] + (q.z - p.z) * n[1], o = R(p, A) + R(q, B) - Math.abs(d); if (o <= 0) return null; if (!best || o < best.o) best = { o, n: d < 0 ? [-n[0], -n[1]] : n }; } return best;
}
const SOFT = ['float_text', 'coin', 'clock', 'balloon', 'ufo', 'frame', 'eye2', 'pool', 'nest', 'slippers'], SEAT = ['bed', 'chair', 'bench', 'table', 'crate', 'rock', 'car', 'nest', 'pool', 'bus'], FIX = ['house', 'shop', 'bars', 'door', 'boxpack', 'bed', 'table', 'mirror', 'bus', 'coop', 'statue', 'tree', 'bench', 'car'];
function stage(sh, acts, objs) { // Regie: Laufrichtung, Gehen nur mit Weg, niemand steckt in jemandem, Blickkontakt
  const S9 = [0, .15, .3, .45, .6, .75, .9, 1], mv = a => Array.isArray(a.x) || Array.isArray(a.z);
  for (const g of acts) { const a = g.userData.a, L = [].concat(a.anim || 'idle'), loco = LOCO.includes(L[0]);
    if (loco && !mv(a)) { const r = val(a.ry, 1, 0) * Math.PI / 180, d = (L[0] === 'run' ? 2.6 : 1.5) * (a.scale > 0 ? a.scale : 1), x = a.x || 0, z = a.z || 0; a.x = [x - Math.sin(r) * d * .6, x + Math.sin(r) * d * .4]; a.z = [z - Math.cos(r) * d * .6, z + Math.cos(r) * d * .4]; }
    if (!loco && mv(a) && !['float', 'fall', 'lie', 'jump', 'ballet', 'fly', 'dance'].includes(L[0])) a.anim = ['walk', ...L.filter(q => q !== 'idle')];
    if (LOCO.includes([].concat(a.anim)[0]) && mv(a) && !a.back) { const dx = val(a.x, 1, 0) - val(a.x, 0, 0), dz = val(a.z, 1, 0) - val(a.z, 0, 0); if (Math.hypot(dx, dz) > .2) { const w = Math.atan2(dx, dz) * 180 / Math.PI, r = val(a.ry, 0, 0), df = Math.abs(((w - r) % 360 + 540) % 360 - 180); if (df > 25) { a.rend = Array.isArray(a.ry) ? a.ry[1] : undefined; a.ry = w; } } }
  }
  const It = [...acts.map(g => ({ g, a: g.userData.a, act: 1 })), ...objs.filter(g => !SOFT.includes(g.userData.a.o) && !g.userData.a.nocol && !(val(g.userData.a.y, 0, 0) > .25)).map(g => ({ g, a: g.userData.a, fix: FIX.includes(g.userData.a.o) }))];
  for (const o of It) if (!o.act) { const keep = [o.g.rotation.y, o.g.position.clone(), o.g.scale.x], k = Array.isArray(o.a.scale) ? 1 : 1; o.g.rotation.set(0, 0, 0); o.g.position.set(0, 0, 0); const b = new T.Box3().setFromObject(o.g); o.b = { cx: (b.min.x + b.max.x) / 2, cz: (b.min.z + b.max.z) / 2, hx: (b.max.x - b.min.x) / 2, hz: (b.max.z - b.min.z) / 2, h: b.max.y }; if (o.a.o === 'tree') o.b.hx = o.b.hz = .9; if (o.a.o === 'lamp') o.b.hx = o.b.hz = .2; o.g.position.copy(keep[1]); }
  const fp = (o, s) => { if (o.act) return footprint(o.g, o.a, s); const yaw = val(o.a.ry, s, 0) * Math.PI / 180; return { x: val(o.a.x, s, 0) + (o.a.ox || 0), z: val(o.a.z, s, 0) + (o.a.oz || 0), yaw, hx: o.b.hx, hz: o.b.hz, y0: val(o.a.y, s, 0), y1: val(o.a.y, s, 0) + o.b.h }; };
  const skip = (p, q) => { if (!p.act && !q.act) return true; const a = p.act ? p : q, o = p.act ? q : p; if (a.a.nocol || o.a.nocol) return true; if (!o.act && SEAT.includes(o.a.o) && ([].concat(a.a.anim || '').some(x => ['sit', 'lie', 'eat', 'groom'].includes(x)) || val(a.a.y, 0, 0) > .2)) return true; return (p.a.hug && q.a.hug); };
  const nAct = acts.length, res = { it: It, fp, skip, mv }; 
  for (let it = 0; it < 90; it++) { let any = 0; for (let i = 0; i < It.length; i++) for (let j = i + 1; j < It.length; j++) { const p = It[i], q = It[j]; if (skip(p, q)) continue; let hit = null; for (const s of S9) { const h = overlap(fp(p, s), fp(q, s)); if (h && (!hit || h.o > hit.o)) hit = h; } if (!hit) continue; any = 1;
      let n = hit.n, o = Math.min(hit.o + .03, .5); const walk = mv(p.a) || mv(q.a); if (walk || (nAct > 3 && p.act && q.act && Math.abs(n[0]) > .5 && it < 45)) { const zp = fp(p, .5).z, zq = fp(q, .5).z, pf = mv(p.a) && !mv(q.a) ? 1 : mv(q.a) && !mv(p.a) ? -1 : zp >= zq ? 1 : -1; n = [0, -pf]; o = .12; }
      const wp = p.fix ? 0 : p.act ? (q.fix ? 1 : q.act ? .5 : .15) : 1, wq = 1 - wp; const P = (r, k) => { r.a.ox = (r.a.ox || 0) + n[0] * o * k; r.a.oz = (r.a.oz || 0) + n[1] * o * k; }; P(p, -wp); P(q, wq); } if (!any) break; }
  if (acts.length > 1 && !INSIDE.includes('x')) for (const g of acts) { const a = g.userData.a; if (a.look || a.gaze !== undefined || g.userData.kind === 'x') continue; const t = acts.find(h => h !== g && h.userData.a.c === sh._who) || (a.c === sh._who ? null : acts.find(h => h !== g)); if (!t) continue; const p = fp({ g, a, act: 1 }, .6), q = fp({ g: t, a: t.userData.a, act: 1 }, .6); const w = Math.atan2(q.x - p.x, q.z - p.z), r = val(a.ry, 1, 0) * Math.PI / 180; let d = Math.atan2(Math.sin(w - r), Math.cos(w - r)); if (Math.abs(d) < 1.9) a.gaze = clamp(d * .45, -.42, .42); }
  return res;
}
function buildShot(sh, who) {
  sh = JSON.parse(JSON.stringify(sh)); sh._who = who; if (TOWNS.includes(sh.set || 'street')) { const gaps = []; for (const o of sh.objs || []) { const road = sh.set === 'road'; if (['house', 'shop', 'coop'].includes(o.o)) { if (!Array.isArray(o.z)) o.z = Math.min(o.z || 0, road ? -8.2 : -11.6); gaps.push([Array.isArray(o.x) ? o.x[1] : o.x || 0, (o.o === 'shop' ? 3.2 : 2.3) * (o.scale || 1)]); } if (o.o === 'tree' && !Array.isArray(o.z)) o.z = Math.min(o.z || 0, road ? -7.6 : -3.4); } if (gaps.length) sh.setopt = { ...sh.setopt, gaps }; }
  const root = new T.Group(), time = sh.time || (INSIDE.includes(sh.set) ? 'inside' : 'day');
  const key = JSON.stringify([sh.set, time, sh.setopt || 0]); if (!setCache[key]) { const g = new T.Group(); (SETS[sh.set || 'street'])(g, { time, ...sh.setopt }); g.traverse(o => { if (o.isMesh) { o.updateMatrixWorld(); } }); setCache[key] = g; } root.add(setCache[key]);
  if (![...INSIDE, 'void'].includes(sh.set)) { // Wolken / Sterne
    const r = rng(12); const n = time === 'night' || time === 'spooky' ? 0 : 12; root.userData.clouds = [];
    for (let i = 0; i < n; i++) { const c = new T.Group(), m = mat('#ffffff', { emissive: '#ffffff', emissiveIntensity: time === 'day' ? .35 : .1 }); for (let k = 0; k < 4; k++) { const b = box(3 + r() * 3, 1.4 + r(), 2.4, 0, .5, m); b.castShadow = false; c.add(at(b, k * 2 - 3, r() * 1.0, r() * 1.4)); } at(c, (r() - .5) * 80, (sh.set === 'sky' ? -14 : 17) + r() * 14, -34 - r() * 20); root.add(c); root.userData.clouds.push(c); }
    if (!n) { const p = new Float32Array(900); for (let i = 0; i < 300; i++) { p[i * 3] = (r() - .5) * 170; p[i * 3 + 1] = 8 + r() * 75; p[i * 3 + 2] = -75; } const pg = new T.BufferGeometry(); pg.setAttribute('position', new T.BufferAttribute(p, 3)); root.add(new T.Points(pg, new T.PointsMaterial({ color: '#fff', size: .6 }))); const m = at(ball(4, 0, glow('#fdf6d8', 1)), 14, 36, -72); m.castShadow = false; root.add(m); }
  }
  const acts = (sh.actors || []).map((a, i) => {
    const d = { ...(S.cast[a.c] || {}), ...(a.look_ || {}) }; const g = makeChar(d); g.userData.a = { ph: i * .77 + (a.ph || 0), ...a }; root.add(g);
    if (a.tag !== undefined) { g.userData.tags = (Array.isArray(a.tag) ? a.tag : [a.tag]).map(t => { const p = textPlane(t, a.tagsize || .95, { fg: a.tagcolor || '#ffe14a' }); g.add(p); return p; }); }
    if (a.hold) { const o = makeObj(typeof a.hold === 'string' ? { o: a.hold } : a.hold); g.userData.held = o; g.userData.body.add(at(o, a.hold.x || 0, a.hold.y ?? 1.35, a.hold.z ?? 1.05)); }
    return g;
  });
  const objs = (sh.objs || []).map(o => { const g = makeObj(o); g.userData.a = o; root.add(g); return g; });
  const ropes = (sh.ropes || []).map(r => { const l = new T.Mesh(new T.CylinderGeometry(.045, .045, 1, 6), mat('#e9d8a6')); root.add(l); l.userData.r = r; return l; });
  let fx = null; if (sh.fx) fx = makeFx(sh.fx, root);
  const B = { sh, root, acts, objs, ropes, fx, time }; B.st = stage(sh, acts, objs); return B;
}
function makeObj(o) { const g = (OBJ[o.o] || OBJ.crate)(o); const w = grp(g); if (o.scale && !Array.isArray(o.scale)) w.scale.setScalar(o.scale); return w; }
const heartGeo = () => { const h = new T.Shape(); h.moveTo(0, -.24); h.bezierCurveTo(-.42, .06, -.24, .36, 0, .14); h.bezierCurveTo(.24, .36, .42, .06, 0, -.24); return new T.ExtrudeGeometry(h, { depth: .1, bevelEnabled: false }); };
const FXN = { confetti: 160, rain: 260, money: 70, dust: 40, hearts: 26, sneeze: 60, snow: 180, sparkle: 60, smoke: 36 };
function makeFx(name, root) {
  const n = FXN[name] || 0, r = rng(77), L = []; const C = { confetti: PAL, rain: ['#9fd4ff'], money: ['#5fbf62'], dust: ['#d8c7a8'], hearts: ['#ff4d7d'], sneeze: ['#c8f29a', '#e8ffd0'], snow: ['#fff'], sparkle: ['#fff3a0', '#fff'], smoke: ['#cfd3dc', '#aeb4c2'] }[name] || ['#fff'];
  for (let i = 0; i < n; i++) { const sz = { confetti: [.16, .16, .03], rain: [.03, .7, .03], money: [.5, .28, .03], dust: [.3, .3, .3], hearts: [.3, .3, .1], sneeze: [.16, .16, .16], snow: [.12, .12, .12], sparkle: [.12, .12, .12], smoke: [.7, .7, .7] }[name] || [.2, .2, .2]; const mt = ['sparkle', 'hearts'].includes(name) ? glow(C[i % C.length], .5) : mat(C[i % C.length]); const m = name === 'hearts' ? new T.Mesh(geos.heart ||= heartGeo(), mt) : box(...sz, 0, .02, mt); m.castShadow = false; m.userData.q = [r(), r(), r(), r(), r(), r()]; root.add(m); L.push(m); }
  return { name, L };
}
function runFx(f, t, D, sh) {
  const c = sh.fxat || [0, 1.6, 0], t0 = sh.fxt || 0, tt = Math.max(0, t - t0);
  for (const m of f.L) { const [a, b, d, e, g, h] = m.userData.q; m.visible = t >= t0;
    if (f.name === 'rain') m.position.set((a - .5) * 16, 12 - ((b * 12 + t * 22) % 12), (d - .5) * 12);
    else if (f.name === 'snow') m.position.set((a - .5) * 16 + Math.sin(t + e * 9) * .4, 12 - ((b * 12 + t * 2.4) % 12), (d - .5) * 12);
    else if (f.name === 'confetti' || f.name === 'money') { m.position.set(c[0] + (a - .5) * 9 + Math.sin(t * 2 + e * 9) * .3, 9 - ((b * 9 + tt * (2.4 + d * 1.6)) % 9.5), c[2] + (d - .5) * 6); m.rotation.set(t * (3 + e * 4), t * (2 + g * 4), e * 6); }
    else if (f.name === 'smoke' || f.name === 'dust') { const u = clamp(tt / (.5 + e * .6)); m.position.set(c[0] + (a - .5) * 5 * u, c[1] + (b - .2) * 2.6 * u, c[2] + (d - .5) * 4 * u); m.scale.setScalar(Math.max(.001, (1 - u) * 1.5)); }
    else if (f.name === 'sneeze') { const u = clamp(tt / (.45 + e * .4)); m.position.set(c[0] + (sh.fxdir || 1) * u * (2 + a * 3), c[1] + (b - .5) * 2.2 * u, c[2] + (d - .5) * 2.2 * u + u); m.scale.setScalar(Math.max(.001, 1 - u) * 1.4); }
    else { const u = (tt * .5 + e) % 1; m.position.set(c[0] + (a - .5) * 5.5, c[1] + u * 3.4 - .5, c[2] - 1.3 - d * 1.6); m.scale.setScalar(Math.sin(u * Math.PI) + .001); m.rotation.y = f.name === 'hearts' ? Math.sin(t * 3 + e * 9) * .4 : t * 3; } }
}
const val = (v, u, d) => v === undefined ? d : Array.isArray(v) ? lerp(v[0], v[1], u) : v;
function place(g, a, t, D, isObj) {
  const t0 = a.t0 || 0, d = a.dur || D - t0, raw = clamp((t - t0) / d), u = a.ease === 'lin' ? raw : a.ease === 'pop' ? backOut(raw) : a.ease === 'in' ? raw * raw : ease(raw);
  const walk = LOCO.includes([].concat(a.anim || '')[0]) ? raw : u, lx = val(a.x, 1, 0) - val(a.x, 0, 0), lz = val(a.z, 1, 0) - val(a.z, 0, 0); g.userData.dist = Math.hypot(lx, lz) * raw / Math.max(.3, val(a.scale, 1, 1));
  g.position.set(val(a.x, walk, 0) + (a.ox || 0), val(a.y, u, 0), val(a.z, walk, 0) + (a.oz || 0)); g.rotation.y = val(a.ry, u, 0) * Math.PI / 180; if (a.rend !== undefined && raw >= 1) g.rotation.y = lerp(a.ry, a.rend, ease((t - t0 - d) / .3)) * Math.PI / 180; g.rotation.z = val(a.rz, u, 0) * Math.PI / 180; if (isObj) { g.rotation.x = val(a.rx, u, 0) * Math.PI / 180; if (a.spin) g.rotation.y += t * a.spin; }
  const s = val(a.scale, u, 1); g.scale.setScalar(Math.max(.001, s)); if ([].concat(a.anim)[0] === 'float' || a.bob) g.position.y += Math.sin(t * 1.9 + (a.ph || 0)) * .16;
  g.visible = t >= (a.show || 0) && t < (a.hide || 1e9);
}
const CAMS = { wide: [11.5, 1.9, 2.6], full: [8.4, 1.75, 1.9], mid: [6.4, 2.15, 2.35], close: [4.7, 2.45, 2.55], face: [3.7, 2.6, 2.65], low: [6.2, 2.6, .55], high: [9, 1.4, 7.5], top: [3, .6, 13], sky: [8, 9, 1.2], far: [19, 4.2, 5.5] };
function setCam(B, t, D) {
  const sh = B.sh, c = typeof sh.cam === 'string' ? { p: sh.cam } : (sh.cam || {}), pn = c.p || 'full', [d0, ty, cy] = CAMS[pn], u = ease(t / D), F = B.fix || { m: 1, x: 0, y: 0 }; let dist = d0;
  let tx = 0, by = 0, tz = 0; const on = c.on !== undefined ? B.acts[c.on] : null;
  if (on) { const a = on.userData.a, k = on.scale.y; if (c.follow) { tx = on.position.x; tz = on.position.z; } else { const P = B.st.fp({ g: on, a, act: 1 }, .5); tx = val(a.x, .5, 0) + (a.ox || 0); tz = val(a.z, .5, 0) + (a.oz || 0); } const hy = on.userData.h * k; by = val(a.y, t / D, 0) + (hy - 3.25) * .74; if (['close', 'face', 'mid'].includes(pn)) dist *= clamp(.45 + .55 * hy / 3.25, .66, 1.4); }
  let fit = 0; if (!on && !c.d) { if (!B.mx) { const P = []; for (const s of [0, .5, 1]) { for (const g of B.acts) { const q = B.st.fp({ g, a: g.userData.a, act: 1 }, s); P.push([val(g.userData.a.x, s, 0) + (g.userData.a.ox || 0), .95 * val(g.userData.a.scale, 1, 1), val(g.userData.a.z, s, 0) + (g.userData.a.oz || 0)]); } for (const g of B.objs) { const a = g.userData.a; if (a.bg || ['bars', 'house', 'shop', 'tree', 'coop'].includes(a.o)) continue; g.userData.half ||= Math.min(2, new T.Box3().setFromObject(g).getSize(new T.Vector3()).x / 2 + .1); P.push([val(a.x, s, 0) + (a.ox || 0), g.userData.half, val(a.z, s, 0) + (a.oz || 0)]); } } const Q = P.filter(q => Math.abs(q[0]) < 4.4); B.mx = Q.length ? [(Math.min(...Q.map(q => q[0] - q[1])) + Math.max(...Q.map(q => q[0] + q[1]))) / 2] : [0]; B.fit = Q.length ? Math.max(...Q.map(q => (Math.abs(q[0] - B.mx[0]) + q[1]) / (.4245 * W / H * .97) + q[2])) : 0; } tx = B.mx[0]; fit = B.fit; }
  const tagged = B.acts.some(g => g.userData.tags && g.scale.x < 2); if (tagged) { by += .55; fit = Math.max(fit, sh.set === 'shelf' ? 0 : 8.6); }
  const mv = c.move || 'push', k = mv === 'push' ? lerp(1.0, .88, u) : mv === 'pull' ? lerp(.88, 1.08, u) : mv === 'zoom' ? lerp(1.1, .88, clamp(t / .35) ** 2) : 1, lk = LONG ? ({ wide: .74, full: .74, mid: .78, close: .84, face: .9, low: .78, high: .85, far: .85 }[pn] || .8) : 1;
  const dd = Math.max((c.d || dist) * k * lk, fit * lerp(1.0, .97, u)) * F.m; let ang = (c.ang || 0) * Math.PI / 180 + (mv === 'orbit' ? lerp(-.28, .28, u) : 0) + (mv === 'spin' ? t * .5 : 0); const pan = mv === 'left' ? lerp(.45, -.45, u) : mv === 'right' ? lerp(-.45, .45, u) : 0;
  const rise = mv === 'rise' ? lerp(0, c.rise || 6, u) : 0; let sx = mv === 'none' ? 0 : Math.sin(t * 1.3 + tx) * .035, sy = mv === 'none' ? 0 : Math.sin(t * 1.7 + 1) * .025; if (sh.shake) { const q = sh.shake * (sh.shakedecay === 0 ? 1 : Math.exp(-t * 4)); sx += Math.sin(t * 61) * .09 * q; sy += Math.cos(t * 47) * .09 * q; }
  const X = tx + (c.x || 0) + pan + F.x, Y = by + (c.y || 0) + rise + F.y; cam.position.set(X + Math.sin(ang) * dd + sx, Math.max(.35, Y + cy + sy), tz + (c.z || 0) + Math.cos(ang) * dd); if (INSIDE.includes(sh.set) && sh.set !== 'shelf') { cam.position.x = clamp(cam.position.x, -6.4, 6.4); } cam.lookAt(X + sx, Y + ty - (LONG ? .28 : .75) * (dd / 8), tz + (c.z || 0)); cam.fov = c.fov || 46; cam.updateProjectionMatrix(); cam.updateMatrixWorld();
}
const V3 = new T.Vector3();
function headBox(g) { const u = g.userData, hd = u.head; if (!u.hb) { const par = hd.parent, p0 = hd.position.clone(), r0 = hd.rotation.clone(); par.remove(hd); hd.position.set(0, 0, 0); hd.rotation.set(0, 0, 0); hd.updateMatrixWorld(true); u.hb = new T.Box3().setFromObject(hd); hd.position.copy(p0); hd.rotation.copy(r0); par.add(hd); } hd.updateWorldMatrix(true, false); const b = u.hb, P = [1e9, 1e9, -1e9, -1e9]; for (const x of [b.min.x, b.max.x]) for (const y of [b.min.y, b.max.y]) for (const z of [b.min.z, b.max.z]) { V3.set(x, y, z).applyMatrix4(hd.matrixWorld).project(cam); const X = (V3.x + 1) / 2 * W, Y = (1 - V3.y) / 2 * H; P[0] = Math.min(P[0], X); P[1] = Math.min(P[1], Y); P[2] = Math.max(P[2], X); P[3] = Math.max(P[3], Y); } return P; }
const capTop = () => LONG ? 880 : 1205;
function limits(sh) { const b = sh.big; return { top: b && (b.y || 420) < H / 2 ? (b.y || (LONG ? 150 : 420)) + (b.size || (LONG ? 130 : 190)) * .55 : LONG ? 40 : 110, bot: capTop() }; }
function poseAll(B, q, lt, D, talk) { B.acts.forEach(g => { const a = g.userData.a; place(g, a, lt, D); const [f1, f2] = Array.isArray(a.face) ? a.face : [a.face, a.face]; pose(g, { ...a, face: lt / D > (a.faceat || .45) ? f2 : f1 }, lt, D, talk && q.who === a.c && [].concat(a.anim)[0] !== 'freeze', g.userData.dist); }); B.objs.forEach(g => place(g, g.userData.a, lt, D, true)); }
function fitCam(B, q) { // Koepfe samt Hut immer im Bild, nicht unter Untertitel oder Bildtext; angeschnittene Nebenfiguren weglassen
  const D = q.t1 - q.t0, c = typeof B.sh.cam === 'string' ? { p: B.sh.cam } : (B.sh.cam || {}), tight = ['close', 'face'].includes(c.p) && c.on !== undefined, L = limits(B.sh), F = B.fix = { m: 1, x: 0, y: 0 }; if (c.nofit || c.p === 'sky' || B.sh.set === 'sky') return;
  const main = B.acts.filter((g, i) => tight ? i === c.on : true); if (!main.length) return; const TS = [.02, .12, .25, .37, .5, .62, .75, .87, .98];
  for (let it = 0; it < 40; it++) { let l = 1e9, t = 1e9, r = -1e9, b = -1e9; for (const s of TS) { poseAll(B, q, s * D, D, false); setCam(B, s * D, D); for (const g of main) { if (!g.visible) continue; const a = g.userData.a, h = headBox(g); if (!tight && (Array.isArray(a.x) && (s < .2 || s > .9)) && (h[0] > W || h[2] < 0)) continue; l = Math.min(l, h[0]); t = Math.min(t, h[1]); r = Math.max(r, h[2]); b = Math.max(b, h[3]); } } if (l > 1e8) break;
    const mx = W * .03, wide = r - l > W - 2 * mx, tall = b - t > L.bot - L.top; if (wide || tall) { F.m *= 1.06; if (F.m > 2.1) break; continue; } const ux = l < mx ? l - mx : r > W - mx ? r - W + mx : 0, uy = t < L.top ? t - L.top : b > L.bot ? b - L.bot : 0; if (!ux && !uy) break; const dist = cam.position.distanceTo(main[0].position), px = 2 * dist * .4245 / H; F.x += ux * px; F.y -= uy * px * 1.02; }
  if (tight) B.acts.forEach((g, i) => { if (i === c.on) return; for (const s of TS) { poseAll(B, q, s * D, D, false); setCam(B, s * D, D); const h = headBox(g); if ((h[0] < 0 && h[2] > 0) || (h[0] < W && h[2] > W) || h[1] < 0) { g.userData.a.hide = 1e-9; return; } } });
}
window.audit = () => { // Fehlerliste je Einstellung: Ueberschneidung, verdecktes Gesicht, abgeschnittener Kopf, leeres Bild
  const E = []; TL.shots.forEach((q, i) => { const B = show(i), D = q.t1 - q.t0, st = B.st, bad = new Set(), c = typeof B.sh.cam === 'string' ? { p: B.sh.cam } : (B.sh.cam || {}), L = limits(B.sh), nm = o => o.a.c || o.a.o;
    for (let x = 0; x < st.it.length; x++) for (let y = x + 1; y < st.it.length; y++) { const p = st.it[x], r = st.it[y]; if (st.skip(p, r)) continue; for (const s of [0, .25, .5, .75, 1]) { const h = overlap(st.fp(p, s), st.fp(r, s)); if (h && h.o > .12) { bad.add(`${nm(p)} steckt in ${nm(r)} (${h.o.toFixed(2)})`); break; } } }
    let seen = 0; const ray = new T.Raycaster(); for (const s of [.1, .5, .9]) { poseAll(B, q, s * D, D, false); setCam(B, s * D, D); B.root.updateMatrixWorld(true); B.acts.forEach((g, k) => { if (!g.visible || g.scale.x < .05) return; const h = headBox(g), cx = (h[0] + h[2]) / 2, cy = (h[1] + h[3]) / 2; if (cx < 0 || cx > W || cy < 0 || cy > H) { if (s === .5) bad.add(`${g.userData.a.c} nicht im Bild`); return; } seen = 1; if (s === .5 && (h[0] < -8 || h[2] > W + 8 || h[1] < -4)) bad.add(`Kopf von ${g.userData.a.c} abgeschnitten`); if (s === .5 && h[1] < L.bot && (h[3] - L.bot) > (h[3] - h[1]) * .35) bad.add(`Untertitel verdeckt Gesicht von ${g.userData.a.c}`);
        const f = g.userData.face, n = new T.Vector3(0, 0, 1).transformDirection(f.matrixWorld), w = new T.Vector3().setFromMatrixPosition(f.matrixWorld), v = cam.position.clone().sub(w).normalize(); if (n.dot(v) < .25) return; let bl = 0, by = ''; for (const o of [[-.2, .1], [.2, .1], [0, -.15]]) { const p = f.localToWorld(new T.Vector3(o[0], o[1], .03)), dir = p.clone().sub(cam.position), len = dir.length(); ray.set(cam.position, dir.normalize()); ray.far = len - .06; const hit = ray.intersectObjects([...B.acts.filter(z => z !== g && z.visible), ...B.objs.filter(z => z.visible), ...(g.userData.held ? [g.userData.held] : [])], true).filter(z => z.object.visible); if (hit.length) { bl++; let z = hit[0].object; while (z && !z.userData.a && z !== g.userData.held) z = z.parent; by = z === g.userData.held ? 'gehaltenem Gegenstand' : z?.userData.a?.c || z?.userData.a?.o || '?'; } } if (bl >= 2) bad.add(`Gesicht von ${g.userData.a.c} verdeckt durch ${by}`); }); if (B.objs.some(g => { V3.copy(g.position).project(cam); return Math.abs(V3.x) < .95 && Math.abs(V3.y) < .95 && V3.z < 1; })) seen = 1; }
    if (!seen) bad.add('leeres Bild'); if (bad.size) E.push([i, [...bad]]); }); return E; };

// ------------------------------------------------------------ Bild + Untertitel
function drawCaption(t) {
  const w = TL.words.find(w => t >= w.t0 && t < w.t1); if (!w) return;
  const u = clamp((t - w.t0) / .09), s = .78 + .22 * backOut(u); octx.save(); octx.translate(W / 2, LONG ? 960 : 1290); octx.scale(s * (LONG ? .62 : 1), s * (LONG ? .62 : 1)); octx.font = '132px Lilita'; let tw = octx.measureText(w.w).width; if (tw > W - 130) { octx.font = `${Math.floor(132 * (W - 130) / tw)}px Lilita`; }
  octx.textAlign = 'center'; octx.textBaseline = 'middle'; octx.lineJoin = 'round'; octx.lineWidth = 34; octx.strokeStyle = '#0c0d12'; octx.strokeText(w.w, 0, 8); octx.lineWidth = 26; octx.strokeText(w.w, 0, 0); octx.fillStyle = w.col || '#fff'; octx.fillText(w.w, 0, 0); octx.restore();
}
window.shotAt = t => TL.shots.findLastIndex(s => t >= s.t0 - 1e-6);
function show(i) { const q = TL.shots[i]; if (!cur || cur.i !== i) { if (cur) scene.remove(cur.root); cur = buildShot(q.shot, q.who); cur.i = i; scene.add(cur.root); const tm = TIMES[cur.time]; scene.background = sky(cur.time); scene.fog = [...TOWNS, 'park', 'yard', 'lake', 'farm'].includes(q.shot.set || 'street') ? new T.Fog(tm[1], 34, 95) : null; sun.color.set(tm[2]); sun.intensity = tm[3]; hemi.color.set(tm[4]); hemi.groundColor.set(tm[5]); hemi.intensity = tm[6]; fitCam(cur, q); } return cur; }
window.renderAt = t => {
  const i = Math.max(0, window.shotAt(t)), q = TL.shots[i]; show(i);
  const lt = t - q.t0, D = q.t1 - q.t0, B = cur;
  B.acts.forEach((g, k) => { const a = g.userData.a; place(g, a, lt, D); const talk = q.who === a.c && lt >= 0 && t < q.talkEnd && [].concat(a.anim)[0] !== 'freeze' && (TL.mouth ? TL.mouth[Math.floor(t * 30)] > .3 : true); const [f1, f2] = Array.isArray(a.face) ? a.face : [a.face, a.face]; pose(g, { ...a, face: lt / D > (a.faceat || .45) ? f2 : f1, speaks: q.who === a.c && t < q.talkEnd + .1 }, lt, D, talk, g.userData.dist);
    const tg = g.userData.tags; if (tg) { const n = Math.min(tg.length - 1, Math.floor(clamp((lt - (a.tagt || 0)) / (D - (a.tagt || 0))) * tg.length)); tg.forEach((p, j) => { p.visible = j === n; p.position.set(0, g.userData.h + .95 + Math.sin(t * 3) * .05, 0); p.rotation.y = -g.rotation.y; }); } });
  B.objs.forEach(g => place(g, g.userData.a, lt, D, true));
  B.ropes.forEach(l => { const [a, b, o = {}] = l.userData.r, P = r => { if (typeof r === 'number') { const g = B.acts[r], an = g.userData.a.anim; const v = new T.Vector3(0, ['strain', 'handsup'].includes(an) ? 3.05 : 1.35, 0).multiplyScalar(g.scale.y); return v.add(g.position); } return new T.Vector3(...r); }; const p = P(a), z = P(b), m = p.clone().add(z).multiplyScalar(.5), len = p.distanceTo(z); l.position.copy(m); l.scale.set(1, len, 1); l.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), z.sub(p).normalize()); });
  if (B.fx) runFx(B.fx, lt, D, B.sh); (B.root.userData.clouds || []).forEach((c, j) => c.position.x += .004 * (j % 3 + 1));
  setCam(B, lt, D); const tx = cam.position.clone(); const f = new T.Vector3(); cam.getWorldDirection(f); const c = tx.add(f.multiplyScalar(9)); sun.position.set(c.x + 9, Math.max(c.y, 0) + 20, c.z + 12); sun.target.position.set(c.x, 0 + (B.sh.set === 'sky' ? c.y : 0), c.z); sun.target.updateMatrixWorld();
  R.render(scene, cam); octx.drawImage(gl, 0, 0);
  if (B.sh.flash && lt < .3) { octx.fillStyle = `rgba(255,255,255,${(1 - lt / .3) * .85})`; octx.fillRect(0, 0, W, H); } if (B.sh.tint) { octx.fillStyle = B.sh.tint; octx.fillRect(0, 0, W, H); }
  if (B.sh.vignette) { const g = octx.createRadialGradient(W / 2, H * .45, 420, W / 2, H * .45, 1180); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(0,0,0,${B.sh.vignette})`); octx.fillStyle = g; octx.fillRect(0, 0, W, H); }
  if (B.sh.big) { const b = B.sh.big, s = backOut((lt - (b.t || 0)) / .25); if (lt >= (b.t || 0)) { octx.save(); octx.translate(W / 2, b.y || (LONG ? 150 : 420)); octx.scale(s, s); octx.font = `${b.size || (LONG ? 130 : 190)}px Lilita`; { const tw = octx.measureText(b.text).width; if (tw > W - 110) octx.font = `${Math.floor((b.size || (LONG ? 130 : 190)) * (W - 110) / tw)}px Lilita`; } octx.textAlign = 'center'; octx.textBaseline = 'middle'; octx.lineJoin = 'round'; octx.lineWidth = 40; octx.strokeStyle = '#0c0d12'; octx.strokeText(b.text, 0, 0); octx.fillStyle = b.color || '#ff4655'; octx.fillText(b.text, 0, 0); octx.restore(); } }
  drawCaption(t);
};
window.shoot = async (t, url, q = .93) => { window.renderAt(t); const b = await new Promise(r => out.toBlob(r, 'image/jpeg', q)); await fetch(url, { method: 'POST', body: b }); };
window.init = async (story, tl) => {
  S = story; TL = tl; LONG = story.format === 'long'; if (LONG) { W = 1920; H = 1080; } const f = new FontFace('Lilita', 'url(/vendor/lilita-one-latin-400-normal.woff2)'); await f.load(); document.fonts.add(f);
  gl = document.createElement('canvas'); R = new T.WebGLRenderer({ canvas: gl, antialias: true, preserveDrawingBuffer: true }); R.setSize(W, H, false); R.shadowMap.enabled = true; R.shadowMap.type = T.PCFShadowMap; R.toneMapping = T.NoToneMapping;
  scene = new T.Scene(); cam = new T.PerspectiveCamera(46, W / H, .1, 260); sun = new T.DirectionalLight('#fff', 2); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.radius = 3; Object.assign(sun.shadow.camera, { left: -13, right: 13, top: 14, bottom: -12, near: 1, far: 70 }); sun.shadow.bias = -.0006; sun.shadow.normalBias = .03; hemi = new T.HemisphereLight('#fff', '#888', 1); rim = new T.DirectionalLight('#bcd8ff', .9); rim.position.set(-8, 9, -12); scene.add(sun, sun.target, hemi, rim);
  out = document.createElement('canvas'); out.width = W; out.height = H; octx = out.getContext('2d', { alpha: false }); return true;
};

// ================= ENTWURFS-FIGUREN (nur Vorschau, nicht in der Engine aktiv)
const PM = {}; const phong = (c, sh = 70) => PM[c + sh] ||= new T.MeshPhongMaterial({ color: c, shininess: sh, specular: '#666666' });
function personV(d, P) {
  const g = new T.Group(), sk = SKIN[d.skin] || d.skin || SKIN.light, sh = d.shirt || '#3aa0ff', pa = d.pants || '#33415c', shoe = d.shoes || '#f4f4f4', hc = d.hairColor || '#4a2e1f';
  const M = c => P.phong ? phong(c, P.phong) : undefined, R = P.r ?? .14;
  const body = new T.Group(); g.add(body);
  const L = P.leg, TH = P.torsoH, TW = P.torsoW, TD = P.torsoD, LW = P.limb, AL = P.arm, hipY = L, torsoY = L + TH / 2 - .06, shY = L + TH - .16;
  let torso;
  if (P.capsule) { torso = at(new T.Group(), 0, torsoY, 0); torso.add(at(cyl(TW / 2, TW / 2, TH - TW * .5, sh, 20, M(sh)), 0, 0, 0), at(ball(TW / 2, sh, M(sh)), 0, (TH - TW * .5) / 2, 0), at(ball(TW / 2, sh, M(sh)), 0, -(TH - TW * .5) / 2, 0)); torso.scale.z = TD / TW; body.add(torso); }
  else { torso = at(box(TW, TH, TD, sh, P.tr ?? R, M(sh)), 0, torsoY, 0); body.add(torso); }
  if (P.taper) { body.add(at(box(TW * 1.06, TH * .34, TD * 1.02, sh, .16, M(sh)), 0, torsoY + TH * .3, 0)); torso.scale.x = .9; }
  if (P.belt) body.add(at(box(TW * 1.02, .11, TD * 1.02, P.belt, .03, M(P.belt)), 0, L + .06, 0));
  const limb = (x, y, w, h, top, tip, tipH, hand) => {
    const u = h * .5, p = at(new T.Group(), x, y, 0), j = at(new T.Group(), 0, -u, 0), lo = h - tipH - u;
    const cylLimb = P.cylLimbs && !(tip === shoe);
    p.add(cylLimb ? at(cyl(w * .5, w * .46, u + .1, top, 14, M(top)), 0, -u / 2, 0) : at(box(w, u + .1, w * 1.02, top, P.lr ?? .1, M(top)), 0, -u / 2, 0), j);
    j.add(cylLimb ? at(cyl(w * .46, w * .42, lo + .14, top, 14, M(top)), 0, -lo / 2 + .02, 0) : at(box(w * .985, lo + .14, w, top, P.lr ?? .1, M(top)), 0, -lo / 2 + .02, 0));
    if (tip === shoe) { // Schuh mit heller Sohle und Kappe
      j.add(at(box(w * 1.1, tipH * .8, w * P.shoeL, tip, .14, M(tip)), 0, -lo - tipH * .5, w * (P.shoeL - 1) * .3 + .05));
      j.add(at(box(w * 1.14, tipH * .26, w * (P.shoeL + .06), P.sole || '#ffffff', .07, M(P.sole || '#ffffff')), 0, -lo - tipH * .88, w * (P.shoeL - 1) * .3 + .05));
    } else if (hand === 'ball') { j.add(at(ball(w * .66, tip, M(tip)), 0, -lo - tipH * .15, 0)); if (P.cuff) j.add(at(cyl(w * .56, w * .56, .12, top === sh ? P.cuff : top, 14, M(P.cuff)), 0, -lo + .05, 0)); }
    else if (hand === 'mitt') { j.add(at(box(w * 1.08, tipH * .95, w * .9, tip, .16, M(tip)), 0, -lo - tipH * .45, 0), at(box(w * .32, tipH * .5, w * .4, tip, .08, M(tip)), w * .56, -lo - tipH * .42, w * .28)); if (P.cuff) j.add(at(box(w * 1.1, .13, w * 1.08, P.cuff, .05, M(P.cuff)), 0, -lo + .02, 0)); }
    else j.add(at(box(w * 1.06, tipH, w * 1.06, tip, .1, M(tip)), 0, -lo - tipH / 2, 0));
    p.userData.j = j; body.add(p); return p;
  };
  const lx = TW * .26, ax = TW / 2 + LW * .5 + .02;
  const legs = [limb(-lx, hipY, LW * 1.08, L, pa, shoe, P.shoeH), limb(lx, hipY, LW * 1.08, L, pa, shoe, P.shoeH)];
  const arms = [limb(-ax, shY, LW * .86, AL, d.sleeve || sh, sk, P.handH, P.hand), limb(ax, shY, LW * .86, AL, d.sleeve || sh, sk, P.handH, P.hand)];
  const hs = P.head, headY = L + TH - .02 + (P.neck || 0);
  if (P.neck) body.add(at(cyl(.26, .3, P.neck + .16, sk, 12, M(sk)), 0, headY - P.neck / 2 - .02, 0));
  const head = at(new T.Group(), 0, headY, 0); head.scale.setScalar(hs); body.add(head);
  head.add(at(box(1.16, 1.08, 1.06, sk, P.hr ?? .2, M(sk)), 0, .56, 0));
  if (P.ears) head.add(at(box(.14, .3, .22, sk, .06, M(sk)), -.6, .5, 0), at(box(.14, .3, .22, sk, .06, M(sk)), .6, .5, 0));
  if (P.nose) head.add(at(ball(.085, sk === SKIN.light ? '#e9a987' : sk, M(sk)), 0, .44, .56));
  const fopt = { lash: d.lash, beard: d.beard, stache: d.stache, glasses: d.glasses, mask: d.mask, skin: sk, brow: d.hairColor };
  const fm = new T.MeshBasicMaterial({ transparent: true, toneMapped: false }); const face = at(new T.Mesh(new T.PlaneGeometry(1.0 * (P.faceS || 1), 1.0 * (P.faceS || 1)), fm), 0, .53, .537 + (P.nose ? .004 : 0)); head.add(face);
  const hb = (w, h, dd, x, y, z, c = hc, r = .1) => head.add(at(box(w, h, dd, c, r), x, y, z));
  const hair = d.hair || 'short';
  if (hair !== 'bald' && !['cop', 'beanie', 'chef', 'helmet'].includes(d.hat)) { hb(1.26, .34, 1.18, 0, 1.08, -.02); hb(1.26, .62, .3, 0, .78, -.46); }
  const tuft = !['cap', 'beanie', 'cop', 'chef', 'helmet'].includes(d.hat);
  if (hair === 'short' && tuft) { hb(.5, .22, .3, -.28, .98, .5); hb(.42, .16, .3, .2, 1.02, .5); }
  if (hair === 'spiky' && tuft && d.hat !== 'top') for (let i = 0; i < 5; i++) { const s = cyl(.02, .2, .66, hc, 5); s.rotation.z = (i - 2) * -.24; head.add(at(s, (i - 2) * .27, 1.42 - Math.abs(i - 2) * .07, .12)); const b = s.clone(); b.scale.set(.9, .8, .9); head.add(at(b, (i - 2) * .27, 1.36 - Math.abs(i - 2) * .07, -.3)); }
  if (hair === 'long') { hb(.24, 1.3, .8, -.62, .45, -.14); hb(.24, 1.3, .8, .62, .45, -.14); hb(1.3, 1.4, .26, 0, .38, -.56); hb(1.0, .2, .26, 0, 1.0, .5); }
  if (hair === 'bun') { head.add(at(ball(.34, hc), 0, 1.45, -.2)); hb(1.0, .16, .24, 0, 1.03, .5); }
  if (hair === 'pigtails') { head.add(at(ball(.3, hc), -.78, .82, -.1), at(ball(.3, hc), .78, .82, -.1)); hb(1.0, .2, .26, 0, 1.0, .5); }
  if (hair === 'sides') { hb(.16, .5, .6, -.62, .6, -.24); hb(.16, .5, .6, .62, .6, -.24); }
  addHat(head, d);
  if (d.tie) body.add(at(box(.18, TH * .6, .06, d.tie, .03), 0, torsoY + .05, TD / 2 + .03));
  if (d.badge) body.add(at(box(.2, .22, .06, '#ffd54a', .04), -TW * .26, torsoY + TH * .28, TD / 2 + .03));
  if (d.apron) body.add(at(box(TW * .82, TH * 1.05, .08, d.apron, .04), 0, torsoY - .08, TD / 2 + .03));
  if (d.stripes) for (let i = 0; i < 3; i++) body.add(at(box(TW * 1.02, .15, TD * 1.02, d.stripes, .03), 0, L + .1 + i * TH * .3, 0));
  if (d.logo) body.add(at(textPlane(d.logo, .46, { fg: '#fff', stroke: null, pad: 6 }), 0, torsoY + TH * .05, TD / 2 + .012));
  if (d.belly) torso.scale.set(1.18, 1.05, 1.4);
  if (P.collar) { body.add(at(box(TW * .62, .12, TD * .9, P.collar === 1 ? '#ffffff' : P.collar, .05, M('#ffffff')), 0, L + TH - .03, .02)); }
  if (d.dress) { const sk2 = at(cyl(TW * .5, TW * .8, L * .8, d.dress, 4, M(d.dress)), 0, L - .05, 0); sk2.rotation.y = Math.PI / 4; body.add(sk2); }
  g.userData = { body, head, legs, arms, face, fm, fopt, d, h: headY + 1.7 * hs, kind: 'person' };
  return g;
}
const STYLES = {
  cur: null,
  A: { name: 'A  CHIBI (grosser Kopf, Knopfhaende, Ohren)', head: 1.38, leg: .78, torsoH: .92, torsoW: 1.0, torsoD: .66, limb: .42, arm: .92, hand: 'ball', handH: .4, shoeH: .3, shoeL: 1.5, r: .32, tr: .34, lr: .19, hr: .44, ears: 1, nose: 1, cuff: null, faceS: 1.0 },
  B: { name: 'B  VINYL-SPIELZEUG (glaenzend, Zylinderglieder, Kugelhaende)', head: 1.16, leg: .95, torsoH: 1.05, torsoW: 1.02, torsoD: .7, limb: .44, arm: 1.05, hand: 'ball', handH: .4, shoeH: .3, shoeL: 1.55, r: .36, tr: .36, lr: .2, hr: .5, cylLimbs: 1, phong: 80, ears: 1, nose: 1, cuff: '#ffffff', neck: 0 },
  D: { name: 'D  BOHNE (Kapsel-Koerper, winzige Glieder, Riesenkopf)', head: 1.5, leg: .62, torsoH: 1.25, torsoW: 1.2, torsoD: 1.0, limb: .34, arm: .8, hand: 'ball', handH: .34, shoeH: .3, shoeL: 1.45, r: .4, tr: .4, lr: .17, hr: .53, capsule: 1, cylLimbs: 1, phong: 40, ears: 1, nose: 0, sole: '#ffffff' },
  C: { name: 'C  SCHLANK-MODERN (Hals, Schultern, Faeuste, Kragen, Guertel)', head: .98, leg: 1.2, torsoH: 1.2, torsoW: 1.14, torsoD: .62, limb: .4, arm: 1.22, hand: 'mitt', handH: .4, shoeH: .32, shoeL: 1.6, r: .2, tr: .22, lr: .13, hr: .3, taper: 1, belt: '#2b2f3d', collar: 1, ears: 1, nose: 1, neck: .16, cuff: '#e9edf5', sole: '#eeeeee' },
};
// ================= 10 STIL-KITS (personK)
const CM = {}; const mm = (k, f) => CM[k] ||= f();
const lamF = c => mm('f' + c, () => new T.MeshLambertMaterial({ color: c, flatShading: true }));
const phG = (c, s = 90, sp = '#ffffff') => mm('p' + c + s + sp, () => new T.MeshPhongMaterial({ color: c, shininess: s, specular: sp }));
const jel = c => mm('j' + c, () => new T.MeshPhongMaterial({ color: c, transparent: true, opacity: .8, shininess: 160, specular: '#ffffff' }));
const toonM = c => mm('t' + c, () => new T.MeshToonMaterial({ color: c }));
const ell = (rx, ry, rz, c, m) => { const b = ball(.5, c, m); b.scale.set(rx, ry, rz); return b; };
const cap = (w, h, c, m) => { const r = w / 2, hh = Math.max(h - w, .02), g = new T.Group(); g.add(cyl(r, r, hh, c, 14, m), at(ball(r, c, m), 0, hh / 2, 0), at(ball(r, c, m), 0, -hh / 2, 0)); return g; };
const MB = new T.MeshBasicMaterial({ color: '#8fe3ff' });
const lowp = (geo, c) => { const m = new T.Mesh(geo, lamF(c)); m.castShadow = m.receiveShadow = true; return m; };
function outline(g, col, s) { const ms = []; g.traverse(m => { if (m.isMesh && m.geometry.type !== 'PlaneGeometry' && !m.userData.noOutline) ms.push(m); }); ms.forEach(m => { const o = new T.Mesh(m.geometry, new T.MeshBasicMaterial({ color: col, side: T.BackSide })); o.scale.setScalar(s); o.userData.noOutline = 1; o.castShadow = false; m.add(o); }); }
const KITS = {
  K1: { name: '1  VOXEL-KLOETZCHEN (harte Kanten, Pixel-Raster)', P: { head: 1, leg: 1, torsoH: 1.2, torsoW: 1.2, torsoD: .7, limb: .5, arm: 1.15, shoeH: .3, handH: .4 }, hairR: 0, faceZ: .537,
    torso: (c, W, H, D) => box(W, H, D, c, 0), seg: (w, h, c) => box(w, h, w * 1.02, c, 0), hand: (w, h, sk) => box(w * 1.05, h, w * 1.05, sk, 0), foot: (w, h, s) => at(box(w * 1.1, h, w * 1.6, s, 0), 0, 0, .12),
    head: (hd, sk) => { hd.add(at(box(1.16, 1.08, 1.06, sk, 0), 0, .56, 0)); },
    post: g => g.traverse(m => { if (m.isMesh && m.geometry.type === 'BoxGeometry') m.add(new T.LineSegments(new T.EdgesGeometry(m.geometry), new T.LineBasicMaterial({ color: '#000000', transparent: true, opacity: .4 }))); }) },
  K2: { name: '2  KNETFIGUR (Knetgummi, Birnenkoerper, dicke Nase)', P: { head: 1.3, leg: .7, torsoH: 1.15, torsoW: 1.2, torsoD: .95, limb: .44, arm: .85, shoeH: .34, handH: .38 }, faceZ: .585, hairR: .3,
    torso: (c, W, H, D) => ell(W * 1.02, H * 1.05, D * 1.05, c), seg: (w, h, c) => cap(w, h, c), hand: (w, h, sk) => { const g = new T.Group(); g.add(ball(w * .75, sk), at(ball(w * .3, sk), w * .62, -h * .1, w * .3)); return g; }, foot: (w, h, s) => at(ell(w * 1.5, h * 1.35, w * 2.1, s), 0, 0, .18),
    head: (hd, sk) => { hd.add(at(ell(1.28, 1.2, 1.14, sk), 0, .56, 0), at(ball(.17, sk === SKIN.light ? '#eba58a' : sk), 0, .43, .6), at(ball(.2, sk), -.66, .5, 0), at(ball(.2, sk), .66, .5, 0)); } },
  K3: { name: '3  PAPIER-AUFSTELLER (flache Pappfiguren mit weissem Rand)', P: { head: 1, leg: 1, torsoH: 1.15, torsoW: 1.1, torsoD: .09, limb: .4, arm: 1.1, shoeH: .28, handH: .4 }, faceZ: .537, hairR: .04, flatHead: .12,
    torso: (c, W, H, D) => box(W, H, .09, c, .05), seg: (w, h, c) => box(w, h, .08, c, .04), hand: (w, h, sk) => box(w * 1.05, h, .08, sk, .05), foot: (w, h, s) => at(box(w * 1.5, h, .08, s, .05), 0, 0, .04),
    head: (hd, sk) => { hd.add(at(box(1.16, 1.08, 1.06, sk, .12), 0, .56, 0)); },
    post: g => outline(g, '#ffffff', 1.12) },
  K4: { name: '4  ROBOTER (Metall, Visier, Antenne, Gelenkkugeln)', P: { head: 1.05, leg: .9, torsoH: 1.25, torsoW: 1.1, torsoD: .8, limb: .3, arm: 1.05, shoeH: .3, handH: .3, neck: .1 }, faceZ: .55, noHair: 1,
    torso: (c, W, H, D) => { const g = new T.Group(); g.add(box(W, H, D, '#c4ccd8', .1, phG('#c4ccd8', 100)), at(box(W * .72, H * .5, .06, c, .04, phG(c, 60)), 0, .08, D / 2 + .02)); ['#ff4d4d', '#ffd23f', '#4dff88'].forEach((k, i) => g.add(at(ball(.06, k), (i - 1) * .22, -H * .3, D / 2 + .04))); return g; },
    seg: (w, h, c) => cyl(w * .5, w * .5, h, c, 14, phG(c, 80)), hand: (w, h) => { const g = new T.Group(); g.add(ball(w * .5, '#4a5162', phG('#4a5162', 60)), at(box(w * .22, h * .6, w * .3, '#4a5162', .03, phG('#4a5162', 60)), -w * .22, -h * .3, .05), at(box(w * .22, h * .6, w * .3, '#4a5162', .03, phG('#4a5162', 60)), w * .22, -h * .3, .05)); return g; },
    foot: (w, h, s) => { const g = new T.Group(); g.add(box(w * 1.2, h, w * 1.7, '#4a5162', .06, phG('#4a5162', 60)), at(box(w * 1.22, h * .3, w * 1.72, s, .03, phG(s, 60)), 0, h * .3, 0)); g.position.z = .1; return g; },
    joint: w => ball(w * .58, '#4a5162', phG('#4a5162', 60)),
    head: hd => { hd.add(at(box(1.16, 1.0, 1.0, '#c4ccd8', .12, phG('#c4ccd8', 100)), 0, .52, 0), at(box(1.0, .62, .05, '#8fe3ff', .08, MB), 0, .55, .51), at(cyl(.03, .03, .34, '#4a5162', 8), 0, 1.2, 0), at(ball(.1, '#ff4d4d'), 0, 1.42, 0)); [-1, 1].forEach(s => { const b = at(cyl(.1, .1, .18, '#4a5162', 12), s * .62, .5, 0); b.rotation.z = Math.PI / 2; hd.add(b); }); } },
  K5: { name: '5  LOW-POLY KRISTALL (Facetten, Sechskant-Koerper)', P: { head: 1.05, leg: 1, torsoH: 1.2, torsoW: 1.1, torsoD: .8, limb: .46, arm: 1.15, shoeH: .3, handH: .4 }, faceZ: .56, hairR: 0,
    torso: (c, W, H, D) => { const m = lowp(new T.CylinderGeometry(W * .62, W * .5, H, 6), c); m.scale.z = D / W; return m; }, seg: (w, h, c) => lowp(new T.CylinderGeometry(w * .5, w * .38, h, 5), c),
    hand: (w, h, sk) => lowp(new T.OctahedronGeometry(w * .58, 0), sk), foot: (w, h, s) => { const m = lowp(new T.CylinderGeometry(w * .5, w * .72, h, 4), s); m.rotation.y = Math.PI / 4; m.scale.z = 1.7; m.position.z = .14; return m; },
    head: (hd, sk) => { const m = lowp(new T.IcosahedronGeometry(.66, 1), sk); m.scale.set(.92, .88, .82); m.position.y = .56; hd.add(m); [-1, 1].forEach(s => { const e = lowp(new T.TetrahedronGeometry(.16, 0), sk); e.position.set(s * .62, .5, 0); hd.add(e); }); } },
  K6: { name: '6  GUMMISCHLAUCH-CARTOON (duenne Schlauchglieder, Riesenhandschuhe)', P: { head: 1.3, leg: 1.1, torsoH: .85, torsoW: .85, torsoD: .7, limb: .16, arm: 1.5, shoeH: .36, handH: .5 }, faceZ: .55, hairR: .2, armOff: 1.2,
    torso: (c, W, H, D) => ell(W * 1.1, H * 1.1, D * 1.1, c), seg: (w, h, c) => cyl(w * .5, w * .5, h, c, 10), hand: w => { const g = new T.Group(); g.add(ball(w * 2.0, '#ffffff'), at(ball(w * .85, '#ffffff'), w * 1.8, -w * .5, w * .5)); return g; }, foot: (w, h, s) => at(ell(w * 3.4, h * 1.1, w * 5.2, '#3a2a22'), 0, 0, .3),
    head: (hd, sk) => { hd.add(at(ell(1.22, 1.16, 1.1, sk), 0, .56, 0), at(ball(.13, sk), 0, .42, .58)); } },
  K7: { name: '7  HOLZ-STECKFIGUR (Ei-Koerper, Stummelarme, rote Bäckchen)', P: { head: 1.15, leg: .5, torsoH: 1.6, torsoW: 1.3, torsoD: 1.15, limb: .3, arm: .6, shoeH: .1, handH: .2, shY: 1.55 }, faceZ: .56, hairR: .3, armOff: .75,
    torso: (c, W, H, D, pa) => { const g = new T.Group(); g.add(ell(W, H, D, c, phG(c, 40, '#888888')), at(cyl(W * .5, W * .5, .18, pa, 24, phG(pa, 40, '#888888')), 0, -H * .05, 0)); return g; },
    seg: (w, h, c) => cap(w, h, c, phG(c, 40, '#888888')), hand: (w, h, sk) => ball(w * .9, sk, phG(sk, 40, '#888888')), foot: (w, h, s) => at(ell(w * 1.6, h * 2, w * 2.2, '#8a4b2a', phG('#8a4b2a', 30, '#888888')), 0, -.02, .1),
    head: (hd, sk) => { hd.add(at(ell(1.2, 1.16, 1.12, sk, phG(sk, 50, '#999999')), 0, .56, 0)); [-1, 1].forEach(s => { const c = at(cyl(.11, .11, .02, '#ff6b6b', 14), s * .34, .36, .56); c.rotation.x = Math.PI / 2; hd.add(c); }); } },
  K8: { name: '8  GELEE (durchscheinend, glaenzend, leuchtender Kern)', P: { head: 1.25, leg: .8, torsoH: 1.0, torsoW: 1.1, torsoD: .85, limb: .44, arm: .95, shoeH: .3, handH: .4 }, faceZ: .545, hairR: .3,
    torso: (c, W, H, D) => { const g = new T.Group(); g.add(box(W, H, D, c, .4, jel(c)), at(ball(.22, '#ff4d8d', new T.MeshBasicMaterial({ color: '#ff4d8d' })), 0, 0, 0)); return g; },
    seg: (w, h, c) => cap(w, h, c, jel(c)), hand: (w, h, sk) => ball(w * .68, sk, jel(sk)), foot: (w, h, s) => at(ell(w * 1.4, h * 1.2, w * 1.9, s, jel(s)), 0, 0, .12),
    head: (hd, sk) => { hd.add(at(box(1.16, 1.08, 1.06, sk, .5, jel(sk)), 0, .56, 0)); } },
  K9: { name: '9  BALLON-FIGUR (aufgeblasen, Knoten, Hochglanz)', P: { head: 1.2, leg: .9, torsoH: 1.2, torsoW: 1.05, torsoD: .85, limb: .42, arm: 1.0, shoeH: .3, handH: .4 }, faceZ: .55, hairR: .3,
    torso: (c, W, H, D) => { const g = new T.Group(), m = phG(c, 200); g.add(at(ell(W * 1.02, H * .58, D * 1.02, c, m), 0, H * .24, 0), at(ell(W * 1.02, H * .58, D * 1.02, c, m), 0, -H * .24, 0), at(cyl(0, .12, .2, c, 8, m), 0, -H * .52, 0)); return g; },
    seg: (w, h, c) => cap(w, h, c, phG(c, 200)), hand: (w, h, sk) => { const g = new T.Group(); [[0, 0, 0], [-.3, .05, .1], [.3, .05, .1]].forEach(([x, y, z]) => g.add(at(ball(w * .4, sk, phG(sk, 200)), x * w, y, z * w))); return g; }, foot: (w, h, s) => at(ell(w * 1.4, h * 1.2, w * 2.2, s, phG(s, 200)), 0, 0, .15),
    head: (hd, sk) => { hd.add(at(ell(1.22, 1.16, 1.1, sk, phG(sk, 200)), 0, .56, 0), at(cyl(0, .1, .14, sk, 8, phG(sk, 200)), 0, .02, 0)); } },
  K10: { name: '10  COMIC-TOON (schwarze Konturen, Cel-Shading, lang)', P: { head: .9, leg: 1.35, torsoH: 1.15, torsoW: 1.0, torsoD: .55, limb: .34, arm: 1.3, shoeH: .3, handH: .38 }, faceZ: .537, hairR: .1,
    torso: (c, W, H, D) => box(W, H, D, c, .12, toonM(c)), seg: (w, h, c) => box(w, h, w, c, .1, toonM(c)), hand: (w, h, sk) => box(w * 1.1, h, w * 1.05, sk, .14, toonM(sk)), foot: (w, h, s) => at(box(w * 1.1, h, w * 1.6, s, .12, toonM(s)), 0, 0, .12),
    head: (hd, sk) => { hd.add(at(box(1.16, 1.08, 1.06, sk, .28, toonM(sk)), 0, .56, 0), at(box(.14, .3, .2, sk, .06, toonM(sk)), -.6, .5, 0), at(box(.14, .3, .2, sk, .06, toonM(sk)), .6, .5, 0)); },
    post: g => outline(g, '#0b0b10', 1.07) },
};
function personK(d, K) {
  const P = K.P, g = new T.Group(), sk = SKIN[d.skin] || d.skin || SKIN.light, sh = d.shirt || '#3aa0ff', pa = d.pants || '#33415c', shoe = d.shoes || '#f4f4f4', hc = d.hairColor || '#4a2e1f';
  const body = new T.Group(); g.add(body);
  const L = P.leg, TH = P.torsoH, TW = P.torsoW, TD = P.torsoD, LW = P.limb, AL = P.arm, torsoY = L + TH / 2 - .06, shY = P.shY ?? (L + TH - .16);
  const torso = K.torso(sh, TW, TH, TD, pa, d); torso.position.set(0, torsoY, 0); body.add(torso);
  const limb = (x, y, w, h, top, leg) => { const tipH = leg ? P.shoeH : P.handH, u = h * .5, lo = h - tipH - u, p = at(new T.Group(), x, y, 0), j = at(new T.Group(), 0, -u, 0);
    p.add(at(K.seg(w, u + .1, top), 0, -u / 2, 0), j); j.add(at(K.seg(w * .985, lo + .14, top), 0, -lo / 2 + .02, 0));
    const tip = leg ? K.foot(w, tipH, shoe, pa) : K.hand(w, tipH, sk, top); tip.position.y += -lo - tipH / 2; if (leg) tip.position.z += .06; j.add(tip);
    if (K.joint) { p.add(K.joint(w)); j.add(K.joint(w)); } p.userData.j = j; body.add(p); return p; };
  const ax = TW / 2 + LW * .5 * (K.armOff ?? 1) + .02, lx = TW * .26;
  const legs = [limb(-lx, L, LW * 1.05, L, pa, true), limb(lx, L, LW * 1.05, L, pa, true)], arms = [limb(-ax, shY, LW * .9, AL, d.sleeve || sh, false), limb(ax, shY, LW * .9, AL, d.sleeve || sh, false)];
  const hs = P.head, headY = L + TH - .02 + (P.neck || 0), head = at(new T.Group(), 0, headY, 0); head.scale.set(hs, hs, hs * (K.flatHead || 1)); body.add(head); K.head(head, sk, d);
  const fopt = { lash: d.lash, beard: d.beard, stache: d.stache, glasses: d.glasses, mask: d.mask, skin: sk, brow: d.hairColor };
  const fm = new T.MeshBasicMaterial({ transparent: true, toneMapped: false }); const face = at(new T.Mesh(new T.PlaneGeometry(1.0, 1.0), fm), 0, .53, K.faceZ ?? .537); face.userData.noOutline = 1; head.add(face);
    const hb = (w, h, dd, x, y, z, c = hc, r = K.hairR ?? .1) => head.add(at(box(w, h, dd, c, r), x, y, z));
  const hair = K.noHair ? 'bald' : (d.hair || 'short');
  if (hair !== 'bald' && !['cop', 'beanie', 'chef', 'helmet'].includes(d.hat)) { hb(1.26, .34, 1.18, 0, 1.08, -.02); hb(1.26, .62, .3, 0, .78, -.46); }
  const tuft = !['cap', 'beanie', 'cop', 'chef', 'helmet'].includes(d.hat);
  if (hair === 'short' && tuft) { hb(.5, .22, .3, -.28, .98, .5); hb(.42, .16, .3, .2, 1.02, .5); }
  if (hair === 'spiky' && tuft && d.hat !== 'top') for (let i = 0; i < 5; i++) { const s = cyl(.02, .2, .66, hc, 5); s.rotation.z = (i - 2) * -.24; head.add(at(s, (i - 2) * .27, 1.42 - Math.abs(i - 2) * .07, .12)); const b = s.clone(); b.scale.set(.9, .8, .9); head.add(at(b, (i - 2) * .27, 1.36 - Math.abs(i - 2) * .07, -.3)); }
  if (hair === 'long') { hb(.24, 1.3, .8, -.62, .45, -.14); hb(.24, 1.3, .8, .62, .45, -.14); hb(1.3, 1.4, .26, 0, .38, -.56); hb(1.0, .2, .26, 0, 1.0, .5); }
  if (hair === 'bun') { head.add(at(ball(.34, hc), 0, 1.45, -.2)); hb(1.0, .16, .24, 0, 1.03, .5); }
  if (hair === 'pigtails') { head.add(at(ball(.3, hc), -.78, .82, -.1), at(ball(.3, hc), .78, .82, -.1)); hb(1.0, .2, .26, 0, 1.0, .5); }
  if (hair === 'sides') { hb(.16, .5, .6, -.62, .6, -.24); hb(.16, .5, .6, .62, .6, -.24); }
  addHat(head, d);
  if (d.tie) body.add(at(box(.18, TH * .6, .06, d.tie, .03), 0, torsoY + .05, TD / 2 + .03));
  if (d.badge) body.add(at(box(.2, .22, .06, '#ffd54a', .04), -TW * .26, torsoY + TH * .28, TD / 2 + .03));
  if (d.apron) body.add(at(box(TW * .8, TH * 1.0, .08, d.apron, .04), 0, torsoY - .08, TD / 2 + .03));
  if (d.stripes) for (let i = 0; i < 3; i++) body.add(at(box(TW * 1.02, .15, TD * 1.02, d.stripes, .03), 0, L + .1 + i * TH * .3, 0));
  if (d.logo) { const lg = at(textPlane(d.logo, .46, { fg: '#fff', stroke: null, pad: 6 }), 0, torsoY + TH * .05, TD / 2 + (K.logoZ ?? .02)); lg.userData.noOutline = 1; body.add(lg); }
  if (d.belly) torso.scale.set(1.18, 1.05, 1.4);
  if (d.dress) { const sk2 = at(cyl(TW * .5, TW * .8, L * .8, d.dress, 4), 0, L - .05, 0); sk2.rotation.y = Math.PI / 4; body.add(sk2); }
  g.userData = { body, head, legs, arms, face, fm, fopt, d, h: headY + 1.7 * hs, kind: 'person' };
  if (K.post) K.post(g); return g;
}

const mkStyle = (d, k) => KITS[k] ? personK(d, KITS[k]) : STYLES[k] ? personV(d, STYLES[k]) : person(d);
window.__sheet = async (k, W = 2400, Hh = 900, shot = 'line') => {
  const f = new FontFace('Lilita', 'url(/vendor/lilita-one-latin-400-normal.woff2)'); await f.load(); document.fonts.add(f);
  const cv = document.createElement('canvas'), r = new T.WebGLRenderer({ canvas: cv, antialias: true, preserveDrawingBuffer: true }); r.setSize(W, Hh, false); r.shadowMap.enabled = true; r.shadowMap.type = T.PCFShadowMap;
  const sc = new T.Scene(); sc.background = new T.Color('#9fd3ff'); const sun = new T.DirectionalLight('#fff', 2); sun.position.set(6, 12, 9); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); Object.assign(sun.shadow.camera, { left: -16, right: 16, top: 10, bottom: -6, near: 1, far: 50 }); sun.shadow.bias = -.0006; sun.shadow.normalBias = .03;
  const rim = new T.DirectionalLight('#bcd8ff', .9); rim.position.set(-8, 9, -12); sc.add(sun, sun.target, new T.HemisphereLight('#fff', '#888', 1), rim);
  const gr = new T.Mesh(new T.PlaneGeometry(80, 40), new T.MeshLambertMaterial({ color: '#86d06a' })); gr.rotation.x = -Math.PI / 2; gr.receiveShadow = true; sc.add(gr);
  const cast = window.__cast, ids = shot === 'line' ? cast.map(c => c[0]) : ['me'], N = ids.length, sp = shot === 'line' ? 2.55 : 0;
  const posesL = ['idle', 'wave', 'cheer', 'idle', 'walk', 'idle', 'point', 'idle', 'cheer'], facesL = ['happy', 'laugh', 'laugh', 'smug', 'happy', 'shock', 'happy', 'love', 'happy'];
  ids.forEach((id, i) => { const d = cast.find(c => c[0] === id)[1], g = mkStyle(d, k); g.position.x = (i - (N - 1) / 2) * sp; g.rotation.y = shot === 'line' ? (i % 3 - 1) * -.22 : 0; g.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
    if (shot === 'line') pose(g, { anim: posesL[i], face: facesL[i], speaks: i === 1 }, .35 + i * .1, 4, i === 1, 1.3); else pose(g, { anim: 'wave', face: 'happy' }, .4, 4, false, 0); sc.add(g); });
  const cam = new T.PerspectiveCamera(shot === 'line' ? 27 : 24, W / Hh, .1, 200); if (shot === 'line') { cam.position.set(0, 3.3, 22); cam.lookAt(0, 2.2, 0); } else { cam.position.set(0, 2.6, 15.5); cam.lookAt(0, 2.0, 0); }
  r.render(sc, cam); return cv.toDataURL('image/png');
};
window.__cast = null;

window.NAMES = { objs: Object.keys(OBJ), sets: Object.keys(SETS), times: Object.keys(TIMES), cams: Object.keys(CAMS), faces: Object.keys(FACES), fx: Object.keys(FXN) }; window.ready = true;
