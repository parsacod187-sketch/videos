"""Baut dtown.js = town.js + Entwurfs-Figuren (personV mit Parametern) + window.__sheet() zum Rendern von Vergleichsbildern."""
import re, json, os
H = os.path.dirname(os.path.abspath(__file__)); src = open(H + '/../town.js').read()
i0 = src.index("  const hb = (w, h, dd, x, y, z, c = hc, r = .1)"); i1 = src.index("  addHat(head, d);", i0) + len("  addHat(head, d);")
HEADBLOCK = src[i0:i1]
draft = r'''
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
''' + HEADBLOCK + r'''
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
const mkStyle = (d, k) => STYLES[k] ? personV(d, STYLES[k]) : person(d);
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
'''
blk = HEADBLOCK
a = "c = hc, r = .1) => head.add(at(box(w, h, dd, c, r), x, y, z));"; assert a in blk
blk = blk.replace(a, "c = hc, r = K.hairR ?? .1) => head.add(at(box(w, h, dd, c, r), x, y, z));")
b = "const hair = d.hair || 'short';"; assert b in blk
blk = blk.replace(b, "const hair = K.noHair ? 'bald' : (d.hair || 'short');")
kits = open(H + '/kits.js.txt').read().replace('__HEADBLOCK__', blk)
draft = draft.replace("const mkStyle = (d, k) => STYLES[k] ? personV(d, STYLES[k]) : person(d);", kits + "\nconst mkStyle = (d, k) => KITS[k] ? personK(d, KITS[k]) : STYLES[k] ? personV(d, STYLES[k]) : person(d);")
out = src.replace("window.NAMES =", draft + "\nwindow.NAMES =", 1)
open(H + '/../dtown.js', 'w').write(out); print('dtown.js', len(out))
