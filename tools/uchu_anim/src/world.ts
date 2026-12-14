import {staticFile} from 'remotion';
import {Map, Maps, clamp, loadMaps, mix, smooth} from './earth';

// The Earth of 「もし地球の回転が止まったら」 (issue #216): the lit sphere of earth.ts, seen from any latitude, with two
// things more. The clouds can slide over the ground (`cloudShift`: the air that goes on moving when the ground has
// stopped), and the sea can move to where it settles once the spin is gone (`level`, 0: today's sea, 1: the sea of
// the model, an equatorial continent between two polar oceans). For that the heights of the ground and of the sea
// floor are drawn from public/earth_elev.png and the bare sea floor from public/earth_seabed.jpg, both made by
// prep_jiten.py from the Terrain Tiles of Mapzen (ETOPO1 under the sea).

export type World = Maps & {elev: Map; seabed: Map};
export type WLook = {
  lon: number;          // the longitude at the centre of the disc, degrees
  lat?: number;         // the latitude at the centre (30)
  tilt?: number;        // the turn of the axis on the screen, degrees (-12)
  sun: number;          // sunlight, 1 to 0
  fill?: number;        // a faint light on the night side
  lights?: number;      // city lights
  clouds: number;
  cloudShift?: number;  // degrees the clouds have moved east over the ground
  atmo: number;         // the blue rim of air
  level?: number;       // 0: today's sea, 1: the sea settled without the spin
  sunDir?: number[];    // where the light comes from (the screen's x to the right, y up, z to the viewer)
};

// the sea of the model (prep_jiten.py): C + 21.4 km · sin² φ, in metres
export const SEA_C = -9698, SEA_BULGE = 21385;

const loadMap = (name: string) => new Promise<Map>((ok, no) => {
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
let cache: Promise<World> | null = null;
export const loadWorld = () => cache ?? (cache = Promise.all([loadMaps(), loadMap('earth_elev.png'), loadMap('earth_seabed.jpg')])
  .then(([maps, elev, seabed]) => ({...maps, elev, seabed})));

let sr = 0, sg = 0, sb = 0;
const samp = (m: Map, u: number, v: number) => {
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
// the height in metres at (u, v): each of the four texels decoded before they are mixed
const height = (m: Map, u: number, v: number) => {
  const x = u * m.w - 0.5, y = v * m.h - 0.5;
  let x0 = Math.floor(x), y0 = Math.floor(y);
  const fx = x - x0, fy = y - y0;
  let x1 = x0 + 1, y1 = y0 + 1;
  if (x0 < 0) x0 += m.w;
  if (x1 >= m.w) x1 -= m.w;
  if (y0 < 0) y0 = 0;
  if (y1 >= m.h) y1 = m.h - 1;
  const d = m.d, at = (i: number) => d[i] * 256 + d[i + 1] - 11000;
  return at((y0 * m.w + x0) * 4) * (1 - fx) * (1 - fy) + at((y0 * m.w + x1) * 4) * fx * (1 - fy)
    + at((y1 * m.w + x0) * 4) * (1 - fx) * fy + at((y1 * m.w + x1) * 4) * fx * fy;
};

export const HALO = 1.16;
const DEG = Math.PI / 180;

// where a point of the globe falls on the disc: x, y in radii from the centre (y down, as the screen), and whether it
// faces the viewer
export const project = (lat: number, lon: number, k: WLook) => {
  const cl = Math.cos((k.lat ?? 30) * DEG), sl = Math.sin((k.lat ?? 30) * DEG);
  const ct = Math.cos((k.tilt ?? -12) * DEG), st = Math.sin((k.tilt ?? -12) * DEG);
  const dl = (lon - k.lon) * DEG, gy = Math.sin(lat * DEG), tx = Math.cos(lat * DEG) * Math.sin(dl), gz = Math.cos(lat * DEG) * Math.cos(dl);
  const ty = gy * cl - gz * sl, z = gy * sl + gz * cl;
  const x = tx * ct + ty * st, y = -tx * st + ty * ct;
  return {x, y: -y, front: z > 0};
};

export const drawWorld = (cv: HTMLCanvasElement, w: World, R: number, k: WLook) => {
  const S = Math.ceil(R * HALO) * 2;
  if (cv.width !== S) { cv.width = S; cv.height = S; }
  const g = cv.getContext('2d')!;
  const img = g.createImageData(S, S), out = img.data;
  const cl = Math.cos((k.lat ?? 30) * DEG), sl = Math.sin((k.lat ?? 30) * DEG);
  const ct = Math.cos((k.tilt ?? -12) * DEG), st = Math.sin((k.tilt ?? -12) * DEG);
  const SUN = k.sunDir ?? [-0.62, 0.34, 0.70], FILL = [-0.24, 0.26, 0.94];
  const lon0 = k.lon * DEG, level = k.level ?? 0, fill = k.fill ?? 0, lights = k.lights ?? 0, shift = (k.cloudShift ?? 0) / 360;
  for (let py = 0; py < S; py++) {
    const y = -(py + 0.5 - S / 2) / R;
    for (let px = 0; px < S; px++) {
      const x = (px + 0.5 - S / 2) / R, r2 = x * x + y * y, o = (py * S + px) * 4;
      if (r2 > HALO * HALO) continue;
      const r = Math.sqrt(r2);
      const ex = x / (r || 1), ey = y / (r || 1);
      const side = clamp(0.5 + 0.9 * (ex * SUN[0] + ey * SUN[1])) * k.sun + 0.16 * fill;
      const halo = r > 1 ? Math.exp(-(r - 1) / 0.035) * side * k.atmo * 0.85 : 0;
      const body = clamp((1 - r) * R + 0.5);
      if (body <= 0) {
        out[o] = 90; out[o + 1] = 160; out[o + 2] = 255; out[o + 3] = 255 * clamp(halo);
        continue;
      }
      const z = Math.sqrt(Math.max(0, 1 - r2));
      const tx = x * ct - y * st, ty = x * st + y * ct;
      const gy = ty * cl + z * sl, gz = -ty * sl + z * cl;
      const lat = Math.asin(clamp(gy, -1, 1)), lon = Math.atan2(tx, gz) + lon0;
      let u = lon / (2 * Math.PI) + 0.5;
      u -= Math.floor(u);
      const v = 0.5 - lat / Math.PI;
      const ndl = x * SUN[0] + y * SUN[1] + z * SUN[2];
      const lamS = Math.max(ndl, 0) * k.sun;
      const lamF = Math.pow(Math.max(x * FILL[0] + y * FILL[1] + z * FILL[2], 0), 0.6) * fill;

      let uc = u - shift;
      uc -= Math.floor(uc);
      samp(w.clouds, uc, v);
      const cloud = Math.pow(sr / 255, 1.25) * 0.9 * k.clouds;
      samp(w.day, u, v);
      let cr = Math.pow(sr / 255, 0.92), cg = Math.pow(sg / 255, 0.92), cb = Math.pow(sb / 255, 0.92);
      if (level > 0) {
        const h = height(w.elev, u, v), s2 = gy * gy;
        const sea = level * (SEA_C + SEA_BULGE * s2);
        const wet = smooth(-60, 60, sea - h);
        // the dry ground: today's land as it is, the sea floor laid bare as sand
        let dr = cr, dg = cg, db = cb;
        if (h < 0) {
          samp(w.seabed, u, v);
          const bare = smooth(0, 80, -h);
          dr = mix(cr, sr / 255, bare); dg = mix(cg, sg / 255, bare); db = mix(cb, sb / 255, bare);
        }
        // the water: today's sea keeps its colour where its depth hardly changes, else the colour of its new depth
        const depth = clamp((sea - h) / 4000);
        const wr = mix(0.10, 0.02, depth), wg = mix(0.33, 0.07, depth), wb = mix(0.48, 0.20, depth);
        const keep = h < 0 ? 1 - smooth(300, 2500, Math.abs(sea)) : 0;
        const ar = mix(wr, cr, keep), ag = mix(wg, cg, keep), ab = mix(wb, cb, keep);
        cr = mix(dr, ar, wet); cg = mix(dg, ag, wet); cb = mix(db, ab, wet);
      }

      const lr = 0.012 + lamS * 1.12 + lamF * 0.90, lg = 0.012 + lamS * 1.12 + lamF * 0.98, lb = 0.014 + lamS * 1.12 + lamF * 1.10;
      let R_ = cr * lr, G_ = cg * lg, B_ = cb * lb;
      R_ = mix(R_, 0.03 + lamS * 1.1 + lamF * 0.8, cloud);
      G_ = mix(G_, 0.03 + lamS * 1.1 + lamF * 0.9, cloud);
      B_ = mix(B_, 0.03 + lamS * 1.1 + lamF * 1.0, cloud);
      const night = (1 - k.sun * smooth(-0.05, 0.14, ndl)) * lights * (1 - cloud * 0.5);
      if (night > 0.001) {
        samp(w.lights, u, v);
        const city = Math.pow(Math.max(0, Math.min(sr, sg) / 255 - 0.75 * sb / 255) * 3.6, 0.72) * night;
        R_ += 1.0 * city; G_ += 0.82 * city; B_ += 0.5 * city;
      }
      const rim = Math.pow(1 - z, 2.6) * k.atmo * (smooth(-0.25, 0.5, ndl) * k.sun * 0.95 + 0.22 * fill);
      R_ += 0.25 * rim; G_ += 0.52 * rim; B_ += 1.0 * rim;
      const a = clamp(body + halo * (1 - body));
      out[o] = 255 * clamp(mix(0.35, R_, body));
      out[o + 1] = 255 * clamp(mix(0.63, G_, body));
      out[o + 2] = 255 * clamp(mix(1.0, B_, body));
      out[o + 3] = 255 * a;
    }
  }
  g.putImageData(img, 0, 0);
};
