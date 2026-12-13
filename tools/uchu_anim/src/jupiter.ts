import {staticFile} from 'remotion';
import {H, W} from './common';
import {clamp, smooth} from './earth';

// Jupiter drawn for every frame as a lit sphere, from one map laid out by longitude and latitude (public/jupiter.jpg,
// made by prep_jupiter.py from the Cassini map of NASA/JPL/Space Science Institute). It is drawn straight into a
// canvas the size of the frame, only where the disc lies inside the frame, so that a planet much larger than the
// frame costs no more than the frame.

export type JMap = {w: number; h: number; d: Uint8ClampedArray};
export type JLook = {
  lon: number;          // the longitude at the centre of the disc, degrees
  lat?: number;         // the latitude the disc is seen from, degrees (a little from above: 8)
  tilt?: number;        // the turn of the poles in the frame, degrees
  sun?: number;         // sunlight, 1 to 0
  amb?: number;         // the light of the night side
  dir?: number[];       // where the sunlight comes from (x right, y up, z to the viewer)
  heat?: number;        // 0-1: the planet seen from inside, glowing red-orange
};

const loadMap = (name: string) => new Promise<JMap>((ok, no) => {
  const im = new Image();
  im.onload = () => {
    const c = document.createElement('canvas');
    c.width = im.naturalWidth; c.height = im.naturalHeight;
    const g = c.getContext('2d')!;
    g.drawImage(im, 0, 0);
    ok({w: c.width, h: c.height, d: g.getImageData(0, 0, c.width, c.height).data});
  };
  im.onerror = () => no(new Error(name));
  im.src = staticFile(name);
});
const loadImage = (name: string) => new Promise<HTMLImageElement>((ok, no) => {
  const im = new Image();
  im.onload = () => ok(im);
  im.onerror = () => no(new Error(name));
  im.src = staticFile(name);
});
// the two seamless clouds of noise (prep_jupiter.py), white with transparency: fog layers are drawn from them
export const FOG: HTMLImageElement[] = [];
let cache: Promise<JMap> | null = null;
// the map, the astronaut cut out of NASA's photograph, the clouds of noise, and the typeface of the words in a clip
export const loadJupiter = () => cache ?? (cache = Promise.all([
  loadMap('jupiter.jpg'), loadImage('astronaut.png'), loadImage('fog1.png'), loadImage('fog2.png'),
  (document as any).fonts.load('800 100px Mincho'),
]).then(([map, , fog1, fog2]) => { FOG[0] = fog1 as HTMLImageElement; FOG[1] = fog2 as HTMLImageElement; return map as JMap; }));

let sr = 0, sg = 0, sb = 0;
const samp = (m: JMap, u: number, v: number) => {
  const x = u * m.w - 0.5, y = v * m.h - 0.5;
  let x0 = Math.floor(x), y0 = Math.floor(y);
  const fx = x - x0, fy = y - y0;
  let x1 = x0 + 1, y1 = y0 + 1;
  if (x0 < 0) x0 += m.w;
  if (x1 >= m.w) x1 -= m.w;
  if (y0 < 0) y0 = 0;
  if (y1 >= m.h) y1 = m.h - 1;
  const d = m.d, a = (y0 * m.w + x0) * 4, b = (y0 * m.w + x1) * 4, c = (y1 * m.w + x0) * 4, e = (y1 * m.w + x1) * 4;
  const wa = (1 - fx) * (1 - fy), wb = fx * (1 - fy), wc = (1 - fx) * fy, we = fx * fy;
  sr = d[a] * wa + d[b] * wb + d[c] * wc + d[e] * we;
  sg = d[a + 1] * wa + d[b + 1] * wb + d[c + 1] * wc + d[e + 1] * we;
  sb = d[a + 2] * wa + d[b + 2] * wb + d[c + 2] * wc + d[e + 2] * we;
};

const DIR = [-0.55, 0.32, 0.77];

export const drawJupiter = (cv: HTMLCanvasElement, map: JMap, cx: number, cy: number, R: number, k: JLook) => {
  if (cv.width !== W) { cv.width = W; cv.height = H; }
  const g = cv.getContext('2d')!;
  const x0 = Math.max(0, Math.floor(cx - R - 2)), x1 = Math.min(W, Math.ceil(cx + R + 2));
  const y0 = Math.max(0, Math.floor(cy - R - 2)), y1 = Math.min(H, Math.ceil(cy + R + 2));
  g.clearRect(0, 0, W, H);
  if (x1 <= x0 || y1 <= y0) return;
  const bw = x1 - x0, bh = y1 - y0;
  const img = g.createImageData(bw, bh), out = img.data;
  const la = (k.lat ?? 8) * Math.PI / 180, ti = (k.tilt ?? -6) * Math.PI / 180;
  const cl = Math.cos(la), sl = Math.sin(la), ct = Math.cos(ti), st = Math.sin(ti);
  const lon0 = k.lon * Math.PI / 180, sun = k.sun ?? 1, amb = k.amb ?? 0.03, heat = k.heat ?? 0;
  const D = k.dir ?? DIR, n = Math.hypot(D[0], D[1], D[2]), dx = D[0] / n, dy = D[1] / n, dz = D[2] / n;
  for (let py = y0; py < y1; py++) {
    const y = -(py + 0.5 - cy) / R;
    for (let px = x0; px < x1; px++) {
      const x = (px + 0.5 - cx) / R, r2 = x * x + y * y;
      if (r2 > 1 + 3 / R) continue;
      const r = Math.sqrt(r2), body = clamp((1 - r) * R + 0.5);
      if (body <= 0) continue;
      const z = Math.sqrt(Math.max(0, 1 - r2));
      const tx = x * ct - y * st, ty = x * st + y * ct;
      const gy = ty * cl + z * sl, gz = -ty * sl + z * cl;
      const lat = Math.asin(clamp(gy, -1, 1)), lon = Math.atan2(tx, gz) + lon0;
      let u = lon / (2 * Math.PI) + 0.5;
      u -= Math.floor(u);
      samp(map, u, 0.5 - lat / Math.PI);
      const ndl = x * dx + y * dy + z * dz;
      // a soft terminator (a gas giant has no hard edge between day and night) and the dark limb of a thick air
      const lit = amb + sun * smooth(-0.12, 0.5, ndl) * (0.55 + 0.45 * Math.max(ndl, 0));
      const limb = 0.42 + 0.58 * Math.pow(z, 0.5);
      let R_ = Math.pow(sr / 255, 1.08) * lit * limb * 1.12, G_ = Math.pow(sg / 255, 1.08) * lit * limb * 1.1, B_ = Math.pow(sb / 255, 1.08) * lit * limb * 1.05;
      const rim = Math.pow(1 - z, 5) * smooth(-0.2, 0.5, ndl) * sun * 0.35;
      R_ += rim; G_ += rim * 0.93; B_ += rim * 0.8;
      if (heat > 0) {   // seen glowing from inside: the bands turn to embers
        const v = 0.3 * R_ + 0.5 * G_ + 0.2 * B_;
        R_ = R_ * (1 - heat) + heat * Math.min(1, v * 1.9 + 0.08);
        G_ = G_ * (1 - heat) + heat * v * 0.82;
        B_ = B_ * (1 - heat) + heat * v * 0.28;
      }
      const o = ((py - y0) * bw + (px - x0)) * 4;
      out[o] = 255 * clamp(R_); out[o + 1] = 255 * clamp(G_); out[o + 2] = 255 * clamp(B_); out[o + 3] = 255 * body;
    }
  }
  g.putImageData(img, x0, y0);
};
