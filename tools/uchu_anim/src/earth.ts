import {staticFile} from 'remotion';

// The Earth drawn for every frame as a lit sphere, from three maps laid out by longitude and latitude (public/, made
// by prep_earth.py): the day side, the city lights of the night side, the clouds. What a clip changes over its time
// is the `Look`: how much sunlight is left, the ice coming down from the poles, the clouds, the blue rim of air.

export type Map = {w: number; h: number; d: Uint8ClampedArray};
export type Maps = {day: Map; lights: Map; clouds: Map};
export type Look = {
  lon: number;      // the longitude at the centre of the disc, degrees
  sun: number;      // sunlight, 1 to 0
  fill: number;     // the faint cold light the Earth is seen by once the Sun is gone
  lights: number;   // city lights
  ice: number;      // 0: today's ice caps, 1: ice to the equator, 1.12: all of it
  clouds: number;
  atmo: number;     // the blue rim of air
  haze?: number;    // how much of the rim the cold light shows (0.16)
  cold?: number;    // 1: the land and the open sea as starlight shows them, dim, blue, almost without colour (the ice stays pale)
};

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
let cache: Promise<Maps> | null = null;
// the maps, and the typeface of the words drawn inside a clip (the frame's own display face)
export const loadMaps = () => cache ?? (cache = Promise.all([
  loadMap('earth_day.jpg'), loadMap('earth_lights.jpg'), loadMap('earth_clouds.jpg'),
  (document as any).fonts.load('800 100px Mincho'),
]).then(([day, lights, clouds]) => ({day, lights, clouds})));

// one texel of a map, between its four neighbours; the result is left in sr, sg, sb (0-255)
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
export const clamp = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const smooth = (a: number, b: number, x: number) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
export const mix = (a: number, b: number, t: number) => a + (b - a) * t;
export const ease = (t: number) => { t = clamp(t); return t * t * (3 - 2 * t); };
export const seg = (t: number, a: number, b: number) => clamp((t - a) / (b - a));

const SUN = [-0.62, 0.34, 0.70], FILL = [-0.24, 0.26, 0.94];
const LAT = 30 * Math.PI / 180, TILT = -12 * Math.PI / 180;
export const HALO = 1.16;   // the canvas is this much wider than the disc, for the air around it

export const drawEarth = (cv: HTMLCanvasElement, maps: Maps, R: number, k: Look) => {
  const S = Math.ceil(R * HALO) * 2;
  if (cv.width !== S) { cv.width = S; cv.height = S; }
  const g = cv.getContext('2d')!;
  const img = g.createImageData(S, S), out = img.data;
  const cl = Math.cos(LAT), sl = Math.sin(LAT), ct = Math.cos(TILT), st = Math.sin(TILT);
  const lon0 = k.lon * Math.PI / 180, front = 90 - k.ice * 104, haze = k.haze ?? 0.16, cold = k.cold ?? 0;
  for (let py = 0; py < S; py++) {
    const y = -(py + 0.5 - S / 2) / R;
    for (let px = 0; px < S; px++) {
      const x = (px + 0.5 - S / 2) / R, r2 = x * x + y * y, o = (py * S + px) * 4;
      if (r2 > HALO * HALO) continue;
      const r = Math.sqrt(r2);
      // the air seen past the edge of the disc, brighter on the side the light comes from
      const ex = x / (r || 1), ey = y / (r || 1);
      const side = clamp(0.5 + 0.9 * (ex * SUN[0] + ey * SUN[1])) * k.sun + haze * k.fill;
      const halo = r > 1 ? Math.exp(-(r - 1) / 0.035) * side * k.atmo * 0.85 : 0;
      const body = clamp((1 - r) * R + 0.5);
      if (body <= 0) {
        out[o] = 90; out[o + 1] = 160; out[o + 2] = 255; out[o + 3] = 255 * clamp(halo);
        continue;
      }
      const z = Math.sqrt(Math.max(0, 1 - r2));
      // the point of the globe under this pixel: tilt, then the latitude of the centre, then the longitude
      const tx = x * ct - y * st, ty = x * st + y * ct;
      const gy = ty * cl + z * sl, gz = -ty * sl + z * cl;
      const lat = Math.asin(clamp(gy, -1, 1)), lon = Math.atan2(tx, gz) + lon0;
      let u = lon / (2 * Math.PI) + 0.5;
      u -= Math.floor(u);
      const v = 0.5 - lat / Math.PI;
      const ndl = x * SUN[0] + y * SUN[1] + z * SUN[2];
      const lamS = Math.max(ndl, 0) * k.sun;
      const lamF = Math.pow(Math.max(x * FILL[0] + y * FILL[1] + z * FILL[2], 0), 0.6) * k.fill;

      samp(maps.clouds, u + 0.37 - Math.floor(u + 0.37), 1 - v);
      const noise = sr / 255;
      samp(maps.clouds, u, v);
      const cloud = Math.pow(sr / 255, 1.25) * 0.9 * k.clouds;
      samp(maps.day, u, v);
      let cr = Math.pow(sr / 255, 0.92), cg = Math.pow(sg / 255, 0.92), cb = Math.pow(sb / 255, 0.92);
      // the ice comes down from the poles, the land a little ahead of the sea, its edge broken up by the noise
      const land = smooth(-0.02, 0.06, (cr + cg) / 2 - cb * 0.9);
      const deg = Math.abs(lat) * 180 / Math.PI + (noise - 0.3) * 26 + land * 9;
      const ice = k.ice <= 0 ? 0 : smooth(front - 7, front + 7, deg);
      const grain = 0.80 + 0.20 * noise + 0.06 * (cr + cg + cb);
      if (cold > 0) {
        const grey = 0.30 * cr + 0.50 * cg + 0.20 * cb;
        cr = mix(cr, grey * 0.30 + 0.004, cold); cg = mix(cg, grey * 0.44 + 0.008, cold); cb = mix(cb, grey * 0.80 + 0.034, cold);
      }
      cr = mix(cr, mix(0.60, 0.93, land) * grain, ice);
      cg = mix(cg, mix(0.77, 0.95, land) * grain, ice);
      cb = mix(cb, mix(0.93, 0.98, land) * grain, ice);

      const lr = 0.012 + lamS * 1.12 + lamF * 0.90, lg = 0.012 + lamS * 1.12 + lamF * 0.98, lb = 0.014 + lamS * 1.12 + lamF * 1.10;
      let R_ = cr * lr, G_ = cg * lg, B_ = cb * lb;
      const dim = 1 - 0.55 * cold;
      R_ = mix(R_, 0.03 + lamS * 1.1 + lamF * 0.8 * dim, cloud);
      G_ = mix(G_, 0.03 + lamS * 1.1 + lamF * 0.9 * dim, cloud);
      B_ = mix(B_, 0.03 + lamS * 1.1 + lamF * 1.0 * dim, cloud);
      // the cities, on the night side, and everywhere once the Sun is out
      const night = (1 - k.sun * smooth(-0.05, 0.14, ndl)) * k.lights * (1 - ice * 0.85) * (1 - cloud * 0.5);
      if (night > 0.001) {
        samp(maps.lights, u, v);
        // the cities are warm; the map's bluish floor (strongest over the polar ice) is left out
        const city = Math.pow(Math.max(0, Math.min(sr, sg) / 255 - 0.75 * sb / 255) * 3.6, 0.72) * night;
        R_ += 1.0 * city; G_ += 0.82 * city; B_ += 0.5 * city;
      }
      // the blue rim of air
      const rim = Math.pow(1 - z, 2.6) * k.atmo * (smooth(-0.25, 0.5, ndl) * k.sun * 0.95 + 0.22 * k.fill);
      R_ += 0.25 * rim; G_ += 0.52 * rim; B_ += 1.0 * rim;
      // past the antialiased edge the halo shows through
      const a = clamp(body + halo * (1 - body));
      out[o] = 255 * clamp(mix(0.35, R_, body));
      out[o + 1] = 255 * clamp(mix(0.63, G_, body));
      out[o + 2] = 255 * clamp(mix(1.0, B_, body));
      out[o + 3] = 255 * a;
    }
  }
  g.putImageData(img, 0, 0);
};
