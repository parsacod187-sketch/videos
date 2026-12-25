// "In this town..."-Engine: eigene Kloetzchenfiguren und Stadt, komplett prozedural (three.js, keine fremden Modelle/Texturen).
import * as T from 'three';
import { RoundedBoxGeometry } from './vendor/RoundedBoxGeometry.js';
const W = 1080, H = 1920;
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
function faceTex(f, open, blink, opt) {
  const k = [f, open, blink, opt.lash, opt.beard, opt.stache, opt.glasses, opt.mask, opt.brow, opt.skin].join();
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
        else { c.fillStyle = '#22181c'; const q = F.e > 1.1 ? .42 : .64; c.beginPath(); c.ellipse(x - s * 3, y + 2, r * q, r * q * 1.2, 0, 0, 7); c.fill(); c.fillStyle = '#fff'; c.beginPath(); c.arc(x - s * 3 + 6, y - 8, 6 * F.e, 0, 7); c.fill(); }
        if (F.e < .7) { c.fillStyle = opt.skin; c.fillRect(x - 32, y - r * 1.3, 64, r * .75); }
        if (opt.lash) { c.strokeStyle = '#22181c'; c.lineWidth = 7; c.beginPath(); c.moveTo(x + s * 22, y - 16); c.lineTo(x + s * 36, y - 26); c.stroke(); }
      }
      c.strokeStyle = opt.brow || '#3a2620'; c.lineWidth = 11; c.beginPath(); c.moveTo(x - 24, 62 - F.e * 8 + s * -F.b * 22 * 1); c.lineTo(x + 24, 62 - F.e * 8 + s * F.b * 22 * 1); c.stroke();
      if (F.tears) { c.fillStyle = '#54c4ff'; c.beginPath(); c.ellipse(x + s * 8, 164, 9, 24, 0, 0, 7); c.fill(); }
      if (opt.glasses) { c.strokeStyle = '#222'; c.lineWidth = 7; c.strokeRect(x - 36, y - 34, 72, 66); }
    }
    if (opt.beard) { c.fillStyle = opt.beard; c.beginPath(); c.roundRect(34, 160, 188, 96, 30); c.fill(); }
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
const SKIN = { light: '#f2c39b', tan: '#d99a6c', brown: '#9a6243', dark: '#6d4330', green: '#84c96b', grey: '#b9bec9' };
function person(d) {
  const g = new T.Group(), sk = SKIN[d.skin] || d.skin || SKIN.light, sh = d.shirt || '#3aa0ff', pa = d.pants || '#33415c', shoe = d.shoes || '#f4f4f4', hc = d.hairColor || '#4a2e1f';
  const body = new T.Group(); g.add(body);
  const torso = at(box(1.12, 1.12, .66, sh, .14), 0, 1.5, 0); body.add(torso);
  const limb = (x, y, w, h, top, tip, tipH) => { const p = at(new T.Group(), x, y, 0); p.add(at(box(w, h - tipH, w * 1.02, top, .1), 0, -(h - tipH) / 2, 0), at(box(w * 1.06, tipH, tip === shoe ? w * 1.32 : w * 1.06, tip, .1), 0, -(h - tipH / 2), tip === shoe ? .06 : 0)); body.add(p); return p; };
  const legs = [limb(-.29, 1.0, .46, 1.0, pa, shoe, .26), limb(.29, 1.0, .46, 1.0, pa, shoe, .26)];
  const arms = [limb(-.78, 1.98, .38, 1.12, d.sleeve || sh, sk, .42), limb(.78, 1.98, .38, 1.12, d.sleeve || sh, sk, .42)];
  const head = at(new T.Group(), 0, 2.08, 0); body.add(head);
  head.add(at(box(1.16, 1.08, 1.06, sk, .2), 0, .56, 0));
  const fopt = { lash: d.lash, beard: d.beard, stache: d.stache, glasses: d.glasses, mask: d.mask, skin: sk, brow: d.hairColor };
  const fm = new T.MeshBasicMaterial({ transparent: true, toneMapped: false }); const face = at(new T.Mesh(new T.PlaneGeometry(1.0, 1.0), fm), 0, .53, .537); head.add(face);
  const hb = (w, h, dd, x, y, z, c = hc, r = .1) => head.add(at(box(w, h, dd, c, r), x, y, z));
  const hair = d.hair || 'short';
  if (hair !== 'bald' && !['cop', 'beanie', 'chef', 'helmet'].includes(d.hat)) { hb(1.26, .34, 1.18, 0, 1.08, -.02); hb(1.26, .62, .3, 0, .78, -.46); }
  if (hair === 'short') { hb(.5, .22, .3, -.28, .98, .5); hb(.42, .16, .3, .2, 1.02, .5); }
  if (hair === 'spiky') for (let i = 0; i < 5; i++) { const s = cyl(.02, .2, .66, hc, 5); s.rotation.z = (i - 2) * -.24; head.add(at(s, (i - 2) * .27, 1.42 - Math.abs(i - 2) * .07, .12)); const b = s.clone(); b.scale.set(.9, .8, .9); head.add(at(b, (i - 2) * .27, 1.36 - Math.abs(i - 2) * .07, -.3)); }
  if (hair === 'long') { hb(.24, 1.3, .8, -.62, .45, -.14); hb(.24, 1.3, .8, .62, .45, -.14); hb(1.3, 1.4, .26, 0, .38, -.56); hb(1.0, .2, .26, 0, 1.0, .5); }
  if (hair === 'bun') { head.add(at(ball(.34, hc), 0, 1.45, -.2)); hb(1.0, .16, .24, 0, 1.03, .5); }
  if (hair === 'pigtails') { head.add(at(ball(.3, hc), -.78, .82, -.1), at(ball(.3, hc), .78, .82, -.1)); hb(1.0, .2, .26, 0, 1.0, .5); }
  if (hair === 'sides') { hb(.16, .5, .6, -.62, .6, -.24); hb(.16, .5, .6, .62, .6, -.24); }
  if (d.hat === 'top') { head.add(at(cyl(.92, .92, .1, '#1d1f2a', 24), 0, 1.24, 0), at(cyl(.56, .6, .86, '#1d1f2a', 24), 0, 1.68, 0), at(cyl(.605, .605, .16, '#c0273d', 24), 0, 1.36, 0)); }
  if (d.hat === 'cop') { hb(1.3, .3, 1.24, 0, 1.12, 0, '#1f3f86'); hb(1.42, .26, 1.36, 0, 1.36, 0, '#264da3'); hb(1.0, .08, .5, 0, 1.0, .74, '#11131a', .03); head.add(at(cyl(.15, .15, .06, '#ffd54a', 6), 0, 1.22, .66)); head.children.at(-1).rotation.x = Math.PI / 2; }
  if (d.hat === 'beanie') { hb(1.28, .56, 1.2, 0, 1.06, -.02, '#23262f', .2); hb(1.34, .2, 1.26, 0, .84, -.02, '#33384a'); }
  if (d.hat === 'chef') { hb(1.2, .3, 1.12, 0, 1.12, 0, '#fff'); head.add(at(ball(.5, '#fff'), -.3, 1.56, 0), at(ball(.5, '#fff'), .3, 1.56, 0), at(ball(.52, '#fff'), 0, 1.66, .1)); }
  if (d.hat === 'helmet') { hb(1.34, .6, 1.26, 0, 1.08, -.02, d.hatColor || '#ffb020', .28); hb(1.42, .12, 1.4, 0, .84, .04, d.hatColor || '#ffb020', .05); }
  if (d.hat === 'cap') { hb(1.28, .4, 1.2, 0, 1.12, 0, d.hatColor || '#e8453c', .16); hb(1.0, .1, .5, 0, 1.0, .78, d.hatColor || '#e8453c', .04); }
  if (d.hat === 'crown') { head.add(at(cyl(.62, .56, .34, '#ffcf3f', 20), 0, 1.34, 0)); for (let i = 0; i < 6; i++) head.add(at(cyl(0, .13, .3, '#ffcf3f', 6), Math.cos(i * 1.047) * .54, 1.62, Math.sin(i * 1.047) * .54)); }
  if (d.hat === 'party') head.add(at(cyl(.02, .36, .8, '#ff5fa2', 18), 0, 1.6, 0), at(ball(.12, '#ffe14a'), 0, 2.02, 0));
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
function dog(d) {
  const g = new T.Group(), c = d.color || '#c98a4b', c2 = d.color2 || '#fff3df', body = new T.Group(); g.add(body);
  body.add(at(box(.8, .72, 1.3, c, .16), 0, .82, 0)); const legs = [];
  for (const [x, z] of [[-.25, .42], [.25, .42], [-.25, -.42], [.25, -.42]]) { const p = at(new T.Group(), x, .56, z); p.add(at(box(.24, .56, .26, c2, .06), 0, -.28, 0)); body.add(p); legs.push(p); }
  const head = at(new T.Group(), 0, 1.15, .62); body.add(head); head.add(at(box(.92, .82, .78, c, .16), 0, .3, .1), at(box(.5, .34, .34, c2, .1), 0, .12, .58), at(box(.2, .14, .1, '#2b1b18', .04), 0, .25, .76), at(box(.2, .5, .3, '#7d4e28', .07), -.52, .4, .05), at(box(.2, .5, .3, '#7d4e28', .07), .52, .4, .05));
  const fm = new T.MeshBasicMaterial({ transparent: true, toneMapped: false }), face = at(new T.Mesh(new T.PlaneGeometry(.86, .86), fm), 0, .34, .495); head.add(face);
  const tail = at(new T.Group(), 0, 1.05, -.62); tail.add(at(box(.18, .6, .18, c, .06), 0, .24, -.1)); tail.rotation.x = -.6; body.add(tail);
  g.userData = { body, head, legs, arms: [], face, fm, fopt: { skin: c }, tail, d, h: 2, kind: 'dog' }; return g;
}
function pigeon(d) {
  const g = new T.Group(), body = new T.Group(); g.add(body); body.add(at(box(.56, .6, .9, '#8b93a7', .2), 0, .62, 0), at(box(.12, .34, .7, '#6d7488', .05), -.32, .66, -.05), at(box(.12, .34, .7, '#6d7488', .05), .32, .66, -.05), at(box(.4, .1, .4, '#5d6478', .04), 0, .62, -.58), at(box(.08, .34, .08, '#ff8b3d', .02), -.14, .16, 0), at(box(.08, .34, .08, '#ff8b3d', .02), .14, .16, 0));
  const head = at(new T.Group(), 0, .95, .34); body.add(head); head.add(at(box(.5, .5, .5, '#5f8f8a', .16), 0, .2, 0), at(box(.14, .12, .24, '#ffb03d', .04), 0, .14, .34));
  const fm = new T.MeshBasicMaterial({ transparent: true, toneMapped: false }), face = at(new T.Mesh(new T.PlaneGeometry(.5, .5), fm), 0, .24, .256); head.add(face);
  g.userData = { body, head, legs: [], arms: [], face, fm, fopt: { skin: '#5f8f8a' }, d, h: 1.5, kind: 'pigeon' }; return g;
}
const makeChar = d => ({ dog, pigeon }[d.kind] || person)(d);

function pose(g, a, t, D, talking) {
  const u = g.userData, { body, head, legs, arms } = u, A = a.anim || 'idle', s = Math.sin, ph = a.ph || 0, tt = t + ph;
  body.position.set(0, 0, 0); body.rotation.set(0, 0, 0); head.rotation.set(0, 0, 0); body.scale.set(1, 1, 1); for (const l of [...legs, ...arms]) l.rotation.set(0, 0, 0);
  const [L, Rr] = arms;
  const frozen = A === 'freeze'; const breathe = frozen ? 0 : s(tt * 2.6);
  body.scale.y = 1 + breathe * .012; head.rotation.z = frozen ? 0 : s(tt * 1.3) * .03;
  if (L) { L.rotation.z = -.06 - breathe * .02; Rr.rotation.z = .06 + breathe * .02; }
  const step = (f, am) => { const q = s(tt * f); if (u.kind === 'dog') legs.forEach((l, i) => l.rotation.x = (i === 0 || i === 3 ? q : -q) * am); else { legs.forEach((l, i) => l.rotation.x = (i ? -q : q) * am); if (L) { L.rotation.x = -q * am; Rr.rotation.x = q * am; } } body.position.y = Math.abs(s(tt * f)) * .1; };
  if (A === 'walk') step(8.5, .65);
  if (A === 'run') { step(15, 1.05); body.rotation.x = .16; }
  if (A === 'jump') { const q = Math.abs(s(tt * 6)); body.position.y = q * .8; if (L) { L.rotation.x = Rr.rotation.x = -2.6; } legs.forEach(l => l.rotation.x = -.3 * q); }
  if (A === 'cheer' && L) { body.position.y = Math.abs(s(tt * 8)) * .28; L.rotation.x = Rr.rotation.x = Math.PI; L.rotation.z = .25 + s(tt * 16) * .15; Rr.rotation.z = -.25 - s(tt * 16) * .15; }
  if (A === 'wave' && L) { Rr.rotation.z = 2.7 + s(tt * 12) * .3; head.rotation.z = -.08; }
  if (A === 'scared' && L) { body.position.x = s(tt * 46) * .03; L.rotation.x = Rr.rotation.x = -2.3; L.rotation.z = .5; Rr.rotation.z = -.5; }
  if (A === 'float' && L) { body.rotation.z = s(tt * 1.7) * .16; body.rotation.x = -.12 + s(tt * 1.3) * .1; L.rotation.z = -1.0 + s(tt * 4) * .35; Rr.rotation.z = 1.0 - s(tt * 4) * .35; legs.forEach((l, i) => l.rotation.x = s(tt * 4 + i * 3) * .4); }
  if (A === 'point' && L) { Rr.rotation.x = -1.5; Rr.rotation.z = -.12; }
  if (A === 'pointup' && L) { Rr.rotation.z = 2.9; head.rotation.x = -.3; }
  if (A === 'hold' && L) { L.rotation.x = Rr.rotation.x = -1.35 + s(tt * 2) * .03; L.rotation.z = .16; Rr.rotation.z = -.16; }
  if (A === 'strain' && L) { L.rotation.x = Rr.rotation.x = -2.9; body.position.x = s(tt * 38) * .035; body.position.y = -.03; head.rotation.x = -.25; legs[0].rotation.z = -.2; legs[1].rotation.z = .2; }
  if (A === 'sit') { body.position.y = -.62; legs.forEach(l => l.rotation.x = -1.5); if (L) L.rotation.x = Rr.rotation.x = -.7; }
  if (A === 'eat' && L) { body.position.y = -.62; legs.forEach(l => l.rotation.x = -1.5); Rr.rotation.x = -1.5 - Math.abs(s(tt * 6)) * .8; L.rotation.x = -.9; head.rotation.x = Math.abs(s(tt * 6)) * .12; }
  if (A === 'laugh' && L) { body.rotation.x = -.12 + Math.abs(s(tt * 14)) * .1; L.rotation.x = Rr.rotation.x = -.9; L.rotation.z = .45; Rr.rotation.z = -.45; }
  if (A === 'dance' && L) { body.position.y = Math.abs(s(tt * 7)) * .16; body.rotation.y = s(tt * 3.5) * .5; L.rotation.x = -1.6 + s(tt * 7) * 1.2; Rr.rotation.x = -1.6 - s(tt * 7) * 1.2; }
  if (A === 'ballet' && L) { body.rotation.y = tt * 6; L.rotation.z = -2.6; Rr.rotation.z = 2.6; legs[1].rotation.x = 1.2; }
  if (A === 'lie') { body.rotation.x = -Math.PI / 2; body.position.y = .35; }
  if (A === 'fall') { const q = ease(t / .5); body.rotation.x = -q * 1.5; body.position.y = q * .35; if (L) { L.rotation.x = Rr.rotation.x = -2.6 * q; } }
  if (A === 'sneeze') { const q = t / D, w = q < .6 ? ease(q / .6) : 0, z = q >= .6 ? Math.exp(-(q - .6) * 9) : 0; head.rotation.x = -.55 * w + .75 * z; body.rotation.x = -.2 * w + .45 * z; if (L) { L.rotation.x = Rr.rotation.x = -.6 * w - 1.6 * z; } }
  if (A === 'hug' && L) { L.rotation.x = Rr.rotation.x = -1.5; L.rotation.z = .5; Rr.rotation.z = -.5; }
  if (A === 'creep') { step(4, .4); body.rotation.x = .3; if (L) { L.rotation.x = Rr.rotation.x = -1.2 + s(tt * 4) * .1; } }
  if (A === 'handsup' && L) { L.rotation.z = -2.8; Rr.rotation.z = 2.8; }
  if (u.tail) u.tail.rotation.z = frozen ? 0 : s(tt * 14) * .5;
  if (a.nod) head.rotation.x += s(tt * 8) * .12; if (a.shakehead) head.rotation.y = s(tt * 9) * .35;
  if (a.look) { head.rotation.y += a.look[0]; head.rotation.x += a.look[1] || 0; }
  const f = a.face || 'happy', open = talking && Math.sin(t * 23) + Math.sin(t * 13.7) > -.1, blink = !frozen && f !== 'shock' && ((tt * .9 + ph * 3.7) % 2.9) < .11;
  u.fm.map = faceTex(f, open, blink, u.fopt); u.fm.needsUpdate = true;
}

// ------------------------------------------------------------ Gegenstaende
const OBJ = {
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
function town(g, seed, lit) {
  const r = rng(seed * 97 + 5);
  g.add(at(box(200, .4, 200, '#7ccb5b', 0), 0, -.22, 0), at(box(200, .1, 9, '#59606e', 0), 0, .0, 0), at(box(200, .22, 2.2, '#c9ced8', .02), 0, .03, -5.4), at(box(200, .22, 2.2, '#c9ced8', .02), 0, .03, 5.4));
  for (let i = -16; i < 17; i++) g.add(at(box(1.6, .02, .24, '#f7f1cf', 0), i * 3.6, .06, 0));
  for (let i = -7; i < 8; i++) { const x = i * 6.4 + r() * .8; g.add(at(OBJ.house({ color: PAL[Math.floor(r() * 7)], roof: ROOF[Math.floor(r() * 5)], h: 3.2 + r() * 1.6, lit }), x, 0, -10.5 - r() * 1.4)); if (r() > .35) g.add(at(OBJ.tree({ color: r() > .5 ? '#4fae46' : '#64c152' }), x + 3.2, 0, -8.1)); if (i % 2) g.add(at(OBJ.lamp({ on: lit }), x + 1, 0, -4.8)); }
  for (let i = -8; i < 9; i++) { const h = 5 + r() * 9; g.add(at(box(4 + r() * 2, h, 4, ['#9db4d6', '#c2b4e0', '#a9d0cf'][Math.floor(r() * 3)], .06), i * 7.5, h / 2, -24 - r() * 8)); }
  for (let i = -6; i < 7; i++) { const h = 9 + r() * 10, m = cyl(0, 12 + r() * 6, h, '#79a98c', 5); g.add(at(m, i * 17, h / 2 - 1, -62)); }
}
function room(g, o = {}) {
  const w = o.wall || '#ffe0b8', fl = o.floor || '#c98f5a'; g.add(at(box(14, .3, 12, fl, 0), 0, -.15, 0), at(box(14, 9, .3, w, 0), 0, 4.5, -5), at(box(.3, 9, 12, w, 0), -7, 4.5, 0), at(box(.3, 9, 12, w, 0), 7, 4.5, 0)); for (let i = -6; i < 7; i++) g.add(at(box(.05, .02, 12, '#a87242', 0), i * 1.1, .02, 0)); g.add(at(box(14, .36, .1, '#fff', .02), 0, .2, -4.8)); if (o.ceil) g.add(at(box(14, .3, 12, '#fff', 0), 0, o.ceil, 0));
}
const SETS = {
  street: (g, o) => town(g, o.seed || 1, o.time === 'night'),
  bank: (g, o) => { town(g, o.seed || 2, o.time === 'night'); g.add(at(OBJ.shop({ text: 'BANK', columns: 1 }), 0, 0, -7.6)); }, townhall: (g, o) => { town(g, o.seed || 3, o.time === 'night'); g.add(at(OBJ.shop({ text: 'TOWN HALL', columns: 1, color: '#fff3dc', signbg: '#a0303c' }), 0, 0, -7.6)); },
  school: (g, o) => { town(g, o.seed || 4, o.time === 'night'); g.add(at(OBJ.shop({ text: 'SCHOOL', color: '#e2764f', signbg: '#23406e' }), 0, 0, -7.6)); },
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
  day: ['#3aa4ff', '#c8efff', '#fff4dc', 2.6, '#dff1ff', '#8fb56a', 1.55], sunset: ['#5a4bb0', '#ffb077', '#ffc08a', 2.3, '#ffd2c2', '#8a6a5a', 1.2], night: ['#0d1640', '#3a4e96', '#cfdcff', 1.7, '#a3b4ee', '#4a5a8c', 1.75], inside: ['#ffe9c9', '#ffe9c9', '#fff2dc', 1.9, '#fff6e8', '#c9a983', 1.75], spooky: ['#1a0b2e', '#5c2a6b', '#d5a5ff', 1.3, '#b48fe0', '#3a2a4a', 1.0], storm: ['#3c4760', '#8492ab', '#dfe8ff', 1.2, '#c2cde2', '#56604f', 1.2],
};

// ------------------------------------------------------------ Shot-Aufbau
const skyCache = {}; let sun, hemi, cur = null;
function sky(t) { return skyCache[t] ||= tex(16, 512, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h), q = TIMES[t]; g.addColorStop(0, q[0]); g.addColorStop(.62, q[1]); g.addColorStop(1, q[1]); c.fillStyle = g; c.fillRect(0, 0, w, h); if (t === 'night' || t === 'spooky') { const r = rng(4); c.fillStyle = '#fff'; } }); }
const setCache = {};
function buildShot(sh) {
  const root = new T.Group(), time = sh.time || (['room', 'kitchen', 'class', 'jail', 'shelf'].includes(sh.set) ? 'inside' : 'day');
  const key = JSON.stringify([sh.set, time, sh.setopt || 0]); if (!setCache[key]) { const g = new T.Group(); (SETS[sh.set || 'street'])(g, { time, ...sh.setopt }); g.traverse(o => { if (o.isMesh) { o.updateMatrixWorld(); } }); setCache[key] = g; } root.add(setCache[key]);
  if (!['room', 'kitchen', 'class', 'jail', 'shelf', 'void'].includes(sh.set)) { // Wolken / Sterne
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
  return { sh, root, acts, objs, ropes, fx, time };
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
    else { const u = (tt * .5 + e) % 1; m.position.set(c[0] + (a - .5) * 5, c[1] + u * 3.4 - .5, c[2] + (d - .5) * 3); m.scale.setScalar(Math.sin(u * Math.PI) + .001); m.rotation.y = f.name === 'hearts' ? Math.sin(t * 3 + e * 9) * .4 : t * 3; } }
}
const val = (v, u, d) => v === undefined ? d : Array.isArray(v) ? lerp(v[0], v[1], u) : v;
function place(g, a, t, D, isObj) {
  const t0 = a.t0 || 0, d = a.dur || D - t0, raw = clamp((t - t0) / d), u = a.ease === 'lin' ? raw : a.ease === 'pop' ? backOut(raw) : a.ease === 'in' ? raw * raw : ease(raw);
  const walk = ['walk', 'run', 'creep'].includes(a.anim) ? raw : u;
  g.position.set(val(a.x, walk, 0), val(a.y, u, 0), val(a.z, walk, 0)); g.rotation.y = val(a.ry, u, 0) * Math.PI / 180; g.rotation.z = val(a.rz, u, 0) * Math.PI / 180; if (isObj) { g.rotation.x = val(a.rx, u, 0) * Math.PI / 180; if (a.spin) g.rotation.y += t * a.spin; }
  const s = val(a.scale, u, 1); g.scale.setScalar(Math.max(.001, s)); if (a.anim === 'float' || a.bob) g.position.y += Math.sin(t * 1.9 + (a.ph || 0)) * .16;
  g.visible = t >= (a.show || 0) && t < (a.hide || 1e9);
}
const CAMS = { wide: [11.5, 1.9, 2.6], full: [8.4, 1.75, 1.9], mid: [6.4, 2.15, 2.35], close: [4.7, 2.45, 2.55], face: [3.7, 2.6, 2.65], low: [6.2, 2.6, .55], high: [9, 1.4, 7.5], top: [3, .6, 13], sky: [8, 9, 1.2], far: [19, 4.2, 5.5] };
function setCam(B, t, D) {
  const sh = B.sh, c = typeof sh.cam === 'string' ? { p: sh.cam } : (sh.cam || {}), [dist, ty, cy] = CAMS[c.p || 'full'], u = ease(t / D), raw = clamp(t / D);
  let tx = 0, bx = 0, by = 0, tz = 0; if (c.on !== undefined && B.acts[c.on]) { const p = B.acts[c.on].position; tx = p.x; by = p.y; tz = p.z; const k = B.acts[c.on].scale.y, h = B.acts[c.on].userData.h; if (h < 3) by += (h - 3.25) * .72; if (c.fit) by += (k - 1) * 2.4; }
  let fit = 0; // ohne "on": alle Figuren und Dinge ins Bild; Zahlen ueber dem Kopf immer sichtbar
  if (c.on === undefined && !c.d) { const P = [...B.acts.map(g => [g.position.x, .95 * g.scale.x, g.position.z]), ...B.objs.filter(g => !g.userData.a.bg && g.userData.a.o !== 'bars').map(g => [g.position.x, g.userData.half ||= Math.min(2, new T.Box3().setFromObject(g).getSize(new T.Vector3()).x / 2 + .1), g.position.z])].filter(q => Math.abs(q[0]) < 3.6); if (P.length) { if (!B.mx) B.mx = [(Math.min(...P.map(q => q[0] - q[1])) + Math.max(...P.map(q => q[0] + q[1]))) / 2]; tx = B.mx[0]; fit = B.fit ||= Math.max(...P.map(q => (Math.abs(q[0] - tx) + q[1]) / .232 + q[2])); } }
  const tagged = B.acts.some(g => g.userData.tags && g.scale.x < 2); if (tagged) { by += .55; fit = Math.max(fit, B.sh.set === 'shelf' ? 0 : 8.6); }
  const mv = c.move || 'push', k = mv === 'push' ? lerp(1.0, .84, u) : mv === 'pull' ? lerp(.82, 1.12, u) : mv === 'zoom' ? lerp(1.12, .84, clamp(t / .35) ** 2) : 1;
  const dd = Math.max((c.d || dist) * k, fit * lerp(1.0, .97, u)); let ang = (c.ang || 0) * Math.PI / 180 + (mv === 'orbit' ? lerp(-.35, .35, u) : 0) + (mv === 'spin' ? t * .5 : 0); const pan = mv === 'left' ? lerp(1.2, -1.2, u) : mv === 'right' ? lerp(-1.2, 1.2, u) : 0;
  const rise = mv === 'rise' ? lerp(0, c.rise || 6, u) : 0; let sx = 0, sy = 0; if (sh.shake) { const q = sh.shake * (sh.shakedecay ? Math.exp(-t * 4) : 1); sx = Math.sin(t * 61) * .09 * q; sy = Math.cos(t * 47) * .09 * q; }
  const X = tx + (c.x || 0) + pan, Y = by + (c.y || 0) + rise; cam.position.set(X + Math.sin(ang) * dd + sx, Y + cy + sy, tz + (c.z || 0) + Math.cos(ang) * dd); cam.lookAt(X + sx, Y + ty - .75 * (dd / 8), tz + (c.z || 0)); cam.fov = c.fov || 46; cam.updateProjectionMatrix();
}

// ------------------------------------------------------------ Bild + Untertitel
function drawCaption(t) {
  const w = TL.words.find(w => t >= w.t0 && t < w.t1); if (!w) return;
  const u = clamp((t - w.t0) / .09), s = .78 + .22 * backOut(u); octx.save(); octx.translate(W / 2, 1290); octx.scale(s, s); octx.font = '132px Lilita'; let tw = octx.measureText(w.w).width; if (tw > W - 130) { octx.font = `${Math.floor(132 * (W - 130) / tw)}px Lilita`; }
  octx.textAlign = 'center'; octx.textBaseline = 'middle'; octx.lineJoin = 'round'; octx.lineWidth = 34; octx.strokeStyle = '#0c0d12'; octx.strokeText(w.w, 0, 8); octx.lineWidth = 26; octx.strokeText(w.w, 0, 0); octx.fillStyle = w.col || '#fff'; octx.fillText(w.w, 0, 0); octx.restore();
}
window.shotAt = t => TL.shots.findLastIndex(s => t >= s.t0 - 1e-6);
window.renderAt = t => {
  const i = Math.max(0, window.shotAt(t)), q = TL.shots[i]; if (!cur || cur.i !== i) { if (cur) scene.remove(cur.root); cur = buildShot(q.shot); cur.i = i; scene.add(cur.root); const tm = TIMES[cur.time]; scene.background = sky(cur.time); scene.fog = ['street', 'bank', 'townhall', 'school', 'park'].includes(q.shot.set || 'street') ? new T.Fog(tm[1], 34, 95) : null; sun.color.set(tm[2]); sun.intensity = tm[3]; hemi.color.set(tm[4]); hemi.groundColor.set(tm[5]); hemi.intensity = tm[6]; }
  const lt = t - q.t0, D = q.t1 - q.t0, B = cur;
  B.acts.forEach((g, k) => { const a = g.userData.a; place(g, a, lt, D); const talk = q.who === a.c && lt >= 0 && t < q.talkEnd && a.anim !== 'freeze'; const [f1, f2] = Array.isArray(a.face) ? a.face : [a.face, a.face]; pose(g, { ...a, face: lt / D > (a.faceat || .45) ? f2 : f1 }, lt, D, talk);
    const tg = g.userData.tags; if (tg) { const n = Math.min(tg.length - 1, Math.floor(clamp((lt - (a.tagt || 0)) / (D - (a.tagt || 0))) * tg.length)); tg.forEach((p, j) => { p.visible = j === n; p.position.set(0, g.userData.h + .95 + Math.sin(t * 3) * .05, 0); p.rotation.y = -g.rotation.y; }); } });
  B.objs.forEach(g => place(g, g.userData.a, lt, D, true));
  B.ropes.forEach(l => { const [a, b, o = {}] = l.userData.r, P = r => { if (typeof r === 'number') { const g = B.acts[r], an = g.userData.a.anim; const v = new T.Vector3(0, ['strain', 'handsup'].includes(an) ? 3.05 : 1.35, 0).multiplyScalar(g.scale.y); return v.add(g.position); } return new T.Vector3(...r); }; const p = P(a), z = P(b), m = p.clone().add(z).multiplyScalar(.5), len = p.distanceTo(z); l.position.copy(m); l.scale.set(1, len, 1); l.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), z.sub(p).normalize()); });
  if (B.fx) runFx(B.fx, lt, D, B.sh); (B.root.userData.clouds || []).forEach((c, j) => c.position.x += .004 * (j % 3 + 1));
  setCam(B, lt, D); const tx = cam.position.clone(); const f = new T.Vector3(); cam.getWorldDirection(f); const c = tx.add(f.multiplyScalar(9)); sun.position.set(c.x + 9, Math.max(c.y, 0) + 20, c.z + 12); sun.target.position.set(c.x, 0 + (B.sh.set === 'sky' ? c.y : 0), c.z); sun.target.updateMatrixWorld();
  R.render(scene, cam); octx.drawImage(gl, 0, 0);
  if (B.sh.flash && lt < .3) { octx.fillStyle = `rgba(255,255,255,${(1 - lt / .3) * .85})`; octx.fillRect(0, 0, W, H); } if (B.sh.tint) { octx.fillStyle = B.sh.tint; octx.fillRect(0, 0, W, H); }
  if (B.sh.vignette) { const g = octx.createRadialGradient(W / 2, H * .45, 420, W / 2, H * .45, 1180); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(0,0,0,${B.sh.vignette})`); octx.fillStyle = g; octx.fillRect(0, 0, W, H); }
  if (B.sh.big) { const b = B.sh.big, s = backOut((lt - (b.t || 0)) / .25); if (lt >= (b.t || 0)) { octx.save(); octx.translate(W / 2, b.y || 420); octx.scale(s, s); octx.font = `${b.size || 190}px Lilita`; octx.textAlign = 'center'; octx.textBaseline = 'middle'; octx.lineJoin = 'round'; octx.lineWidth = 40; octx.strokeStyle = '#0c0d12'; octx.strokeText(b.text, 0, 0); octx.fillStyle = b.color || '#ff4655'; octx.fillText(b.text, 0, 0); octx.restore(); } }
  drawCaption(t);
};
window.shoot = async (t, url, q = .93) => { window.renderAt(t); const b = await new Promise(r => out.toBlob(r, 'image/jpeg', q)); await fetch(url, { method: 'POST', body: b }); };
window.init = async (story, tl) => {
  S = story; TL = tl; const f = new FontFace('Lilita', 'url(/vendor/lilita-one-latin-400-normal.woff2)'); await f.load(); document.fonts.add(f);
  gl = document.createElement('canvas'); R = new T.WebGLRenderer({ canvas: gl, antialias: true, preserveDrawingBuffer: true }); R.setSize(W, H, false); R.shadowMap.enabled = true; R.shadowMap.type = T.PCFShadowMap; R.toneMapping = T.NoToneMapping;
  scene = new T.Scene(); cam = new T.PerspectiveCamera(46, W / H, .1, 260); sun = new T.DirectionalLight('#fff', 2); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); Object.assign(sun.shadow.camera, { left: -15, right: 15, top: 18, bottom: -15, near: 1, far: 70 }); sun.shadow.bias = -.0006; sun.shadow.normalBias = .03; hemi = new T.HemisphereLight('#fff', '#888', 1); scene.add(sun, sun.target, hemi);
  out = document.createElement('canvas'); out.width = W; out.height = H; octx = out.getContext('2d', { alpha: false }); return true;
};
window.NAMES = { objs: Object.keys(OBJ), sets: Object.keys(SETS), times: Object.keys(TIMES), cams: Object.keys(CAMS), faces: Object.keys(FACES), fx: Object.keys(FXN) }; window.ready = true;
