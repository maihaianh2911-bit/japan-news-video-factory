import React, {useEffect, useLayoutEffect, useRef, useState} from 'react';
import {AbsoluteFill, Img, continueRender, delayRender, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {H, W, random} from './common';
import {clamp, ease, mix, seg} from './earth';
import {FACE, RED, Stars, Sun, TAIL, shown} from './Taiyo';
import {HALO, WLook, World, drawWorld, loadWorld} from './world';

// "What if the Earth stopped turning" (issue #216, 14/12/2026): the clips of one story, one `shot` each, as Taiyo.tsx
// does for the model video. What matters of a clip stays between y 430 and y 1200 (the two clips under the hook:
// above y 960); words and figures are gone half a second before the end (`shown`, TAIL).
//
// The Earth is drawn by world.ts: from any latitude, its clouds able to slide over the ground (the air that goes on
// when the ground has stopped), and its sea able to move to where it settles without the spin (`level`): the model of
// Esri (2010), an equatorial continent between two polar oceans (prep_jiten.py). East is to the right: a globe whose
// `lon` goes down with time turns as the Earth does.

const DEG = Math.PI / 180;
type P = {t: number; T: number; w: World};
type Pt = {x: number; y: number; z: number; vis: boolean};

const Globe: React.FC<{w: World; cx: number; cy: number; R: number; look: WLook; opacity?: number}> =
  ({w, cx, cy, R, look, opacity = 1}) => {
    const cv = useRef<HTMLCanvasElement>(null);
    const r = Math.max(4, Math.round(R));
    useLayoutEffect(() => { if (cv.current) drawWorld(cv.current, w, r, look); });
    const half = Math.ceil(r * HALO);
    return <canvas ref={cv} style={{position: 'absolute', left: cx - half, top: cy - half, opacity}} />;
  };

// a point of the globe (or of a ring of radius rho around it) on the screen, in radii from the centre, y down; seen
// when it is on the near side or outside the disc
const pt = (lat: number, lon: number, k: WLook, rho = 1): Pt => {
  const cl = Math.cos((k.lat ?? 30) * DEG), sl = Math.sin((k.lat ?? 30) * DEG);
  const ct = Math.cos((k.tilt ?? -12) * DEG), st = Math.sin((k.tilt ?? -12) * DEG);
  const dl = (lon - k.lon) * DEG, c = Math.cos(lat * DEG);
  const tx = c * Math.sin(dl), gy = Math.sin(lat * DEG), gz = c * Math.cos(dl);
  const ty = gy * cl - gz * sl, z = gy * sl + gz * cl;
  const x = rho * (tx * ct + ty * st), y = -rho * (-tx * st + ty * ct);
  return {x, y, z: rho * z, vis: z > 0 || x * x + y * y > 1.0005};
};
// the seen runs of a line of points, as SVG paths
const runs = (pts: Pt[], cx: number, cy: number, R: number) => {
  const out: string[] = [];
  let cur = '';
  for (const p of pts) {
    if (p.vis) cur += `${cur ? ' L' : 'M'} ${(cx + p.x * R).toFixed(1)} ${(cy + p.y * R).toFixed(1)}`;
    else if (cur) { out.push(cur); cur = ''; }
  }
  if (cur) out.push(cur);
  return out;
};
// a parallel from lon a to lon b (west to east)
const parallel = (lat: number, a: number, b: number, k: WLook, rho = 1, step = 2) => {
  const pts: Pt[] = [];
  for (let lon = a; lon <= b + 1e-6; lon += step) pts.push(pt(lat, lon, k, rho));
  return pts;
};
// an arrowhead at the end of a line of points, pointing along it
const Head: React.FC<{pts: Pt[]; cx: number; cy: number; R: number; size: number; color: string; opacity?: number}> =
  ({pts, cx, cy, R, size, color, opacity = 1}) => {
    const n = pts.length;
    if (n < 2 || !pts[n - 1].vis) return null;
    const a = pts[n - 1], b = pts[n - 2];
    const x = cx + a.x * R, y = cy + a.y * R, ang = Math.atan2(a.y - b.y, a.x - b.x);
    const p = (d: number, s: number) => `${x + Math.cos(ang) * d - Math.sin(ang) * s},${y + Math.sin(ang) * d + Math.cos(ang) * s}`;
    return <polygon points={`${p(size * 0.6, 0)} ${p(-size * 0.6, size * 0.62)} ${p(-size * 0.6, -size * 0.62)}`} fill={color} opacity={opacity} />;
  };

const rgb = (a: number[], b: number[], t: number) => `rgb(${a.map((v, i) => Math.round(mix(v, b[i], clamp(t)))).join(',')})`;
const Label: React.FC<{x: number; y: number; size: number; color?: string; opacity?: number; children: React.ReactNode; align?: 'left' | 'center'}> =
  ({x, y, size, color = '#fff', opacity = 1, children, align = 'center'}) => (
    <div style={{...FACE, position: 'absolute', left: align === 'center' ? x - 300 : x, width: align === 'center' ? 600 : 500, top: y - size * 0.62,
      textAlign: align, fontSize: size, lineHeight: 1.2, color, opacity}}>{children}</div>
  );

const DAY: Omit<WLook, 'lon'> = {sun: 1, fill: 0, lights: 0.9, clouds: 1, atmo: 1};
const SPIN = 45;          // degrees a second: the Earth of the hook turns fast enough to be seen turning

// 1. the hook: the Earth turning, a ring of arrows round its equator (all of it above y 960: the hook's words under)
const G1 = {cx: 540, cy: 690, R: 250};
const Kaiten: React.FC<P> = ({t, w}) => {
  const look: WLook = {...DAY, lon: 230 - SPIN * t};
  const ring = parallel(0, look.lon - 180, look.lon + 180, look, 1.17, 3);
  const front = runs(ring, G1.cx, G1.cy, G1.R);
  const end = ring.findIndex((p, i) => i > ring.length / 2 && !p.vis);
  return (<>
    <Stars bright={0.9} />
    <Globe w={w} {...G1} look={look} />
    <svg width={W} height={H} style={{position: 'absolute'}}>
      {front.map((d, i) => <path key={i} d={d} fill="none" stroke="rgba(150,200,255,0.35)" strokeWidth={10} />)}
      {front.map((d, i) => <path key={'d' + i} d={d} fill="none" stroke="#fff" strokeWidth={7} strokeLinecap="round"
        strokeDasharray="34 30" strokeDashoffset={-t * 520} />)}
      <Head pts={ring.slice(0, end > 0 ? end : ring.length)} cx={G1.cx} cy={G1.cy} R={G1.R} size={34} color="#fff" />
    </svg>
  </>);
};

// 2. the hook: ピタリ (2.42 s, 0.62 s into this clip): the Earth stops dead, it jolts, a ring of shock runs out, the
// arrows stop and turn red
const STOP = 0.62;
const Tomaru: React.FC<P> = ({t, w}) => {
  const run = Math.min(t, STOP), after = Math.max(0, t - STOP);
  const look: WLook = {...DAY, lon: 149 - SPIN * run};
  const shake = t > STOP ? 16 * Math.exp(-after * 8) * Math.sin(after * 46) : 0;
  const red = ease(seg(t, STOP, STOP + 0.16)), shock = seg(t, STOP, STOP + 0.55);
  const ring = parallel(0, look.lon - 180, look.lon + 180, look, 1.17, 3);
  const front = runs(ring, G1.cx + shake, G1.cy, G1.R);
  const end = ring.findIndex((p, i) => i > ring.length / 2 && !p.vis);
  const flash = Math.exp(-after * 10) * (t > STOP ? 1 : 0);
  return (<>
    <Stars bright={0.9} dx={shake * 0.3} />
    <Globe w={w} cx={G1.cx + shake} cy={G1.cy} R={G1.R} look={look} />
    <svg width={W} height={H} style={{position: 'absolute'}}>
      <circle cx={G1.cx} cy={G1.cy} r={G1.R * mix(1.08, 1.85, ease(shock))} fill="none" stroke="#fff"
        strokeWidth={mix(26, 4, shock)} opacity={(1 - shock) * (t > STOP ? 1 : 0)} />
      <circle cx={G1.cx + shake} cy={G1.cy} r={G1.R} fill="#fff" opacity={0.4 * flash} />
      {front.map((d, i) => <path key={i} d={d} fill="none" stroke={red > 0.5 ? 'rgba(255,60,60,0.45)' : 'rgba(150,200,255,0.35)'} strokeWidth={10} />)}
      {front.map((d, i) => <path key={'d' + i} d={d} fill="none" stroke={rgb([255, 255, 255], [255, 59, 59], red)} strokeWidth={7}
        strokeLinecap="round" strokeDasharray="34 30" strokeDashoffset={-(1.8 + run) * 520} />)}
      <Head pts={ring.slice(0, end > 0 ? end : ring.length)} cx={G1.cx + shake} cy={G1.cy} R={G1.R} size={34} color={rgb([255, 255, 255], [255, 59, 59], red)} />
    </svg>
  </>);
};

// 3. Tokyo goes round at over 1300 km an hour: the globe close on Japan, Tokyo on its parallel, carried east
const TOKYO = [35.68, 139.77];
const Tokyo: React.FC<P> = ({t, T, w}) => {
  const cx = 540, cy = 790, R = 640;
  const look: WLook = {...DAY, lat: 33, tilt: 0, lon: 147 - 4.5 * t, lights: 0.4, sunDir: [-0.34, 0.3, 0.89]};
  const tk = pt(TOKYO[0], TOKYO[1], look);
  const line = parallel(TOKYO[0], TOKYO[1] - 26, TOKYO[1] + 40, look);
  const arrow = parallel(TOKYO[0], TOKYO[1] + 2, TOKYO[1] + 34, look);
  const show = shown(t, T, 0.15), pulse = (t * 1.4) % 1;
  return (<>
    <Stars bright={0.8} />
    <Globe w={w} cx={cx} cy={cy} R={R} look={look} />
    <svg width={W} height={H} style={{position: 'absolute'}}>
      {runs(line, cx, cy, R).map((d, i) => <path key={i} d={d} fill="none" stroke="rgba(255,255,255,0.55)" strokeWidth={3} strokeDasharray="10 12" />)}
      {runs(arrow, cx, cy, R).map((d, i) => <path key={'a' + i} d={d} fill="none" stroke={RED} strokeWidth={12} strokeLinecap="round"
        strokeDasharray="60 26" strokeDashoffset={-t * 300} opacity={show} />)}
      <Head pts={arrow} cx={cx} cy={cy} R={R} size={48} color={RED} opacity={show} />
      <circle cx={cx + tk.x * R} cy={cy + tk.y * R} r={mix(16, 70, pulse)} fill="none" stroke="#fff" strokeWidth={4} opacity={(1 - pulse) * show} />
      <circle cx={cx + tk.x * R} cy={cy + tk.y * R} r={15} fill={RED} stroke="#fff" strokeWidth={5} />
    </svg>
    <Label x={cx + tk.x * R - 10} y={cy + tk.y * R - 74} size={58} opacity={show}>東京</Label>
    <Label x={cx + pt(TOKYO[0], TOKYO[1] + 34, look).x * R - 20} y={cy + pt(TOKYO[0], TOKYO[1] + 34, look).y * R - 70} size={52} opacity={show}>東へ</Label>
  </>);
};

// 4. the ground stops, what is on it does not: the land under Japan stands still while the clouds race on east
const Kansei: React.FC<P> = ({t, T, w}) => {
  const cx = 540, cy = 1080, R = 660, halt = 0.55, rate = 11;
  const ground = Math.min(t, halt), after = Math.max(0, t - halt);
  const jolt = t > halt ? 10 * Math.exp(-after * 9) * Math.sin(after * 44) : 0;
  const look: WLook = {...DAY, lat: 18, tilt: 0, lon: 145 - rate * ground, cloudShift: rate * after * mix(1, 1.6, seg(t, 1.2, 2.4)), lights: 0.3, sunDir: [-0.34, 0.3, 0.89]};
  const tk = pt(TOKYO[0], TOKYO[1], look);
  const rnd = random(5);
  const streaks = Array.from({length: 9}, (_, i) => ({lat: 22 + i * 4.2 + rnd() * 2, from: 95 + rnd() * 30, len: 30 + rnd() * 25, ph: rnd()}));
  const wind = ease(seg(t, 1.2, 1.6)) * (1 - ease(seg(t, T - TAIL - 0.02, T - 0.18)));
  const stopTag = shown(t, T, halt);
  return (<>
    <Stars bright={0.8} />
    <Globe w={w} cx={cx + jolt} cy={cy} R={R} look={look} />
    <svg width={W} height={H} style={{position: 'absolute'}}>
      {streaks.map((s, i) => {
        const a = s.from + ((t * 26 + s.ph * 60) % 60);
        const pts = parallel(s.lat, a, a + s.len, look, 1.004, 1);
        return (<g key={i} opacity={wind * 0.9}>
          {runs(pts, cx + jolt, cy, R).map((d, j) => <path key={j} d={d} fill="none" stroke="rgba(255,255,255,0.9)" strokeWidth={5} strokeLinecap="round" />)}
          <Head pts={pts} cx={cx + jolt} cy={cy} R={R} size={22} color="#fff" />
        </g>);
      })}
      <circle cx={cx + jolt + tk.x * R} cy={cy + tk.y * R} r={15} fill={RED} stroke="#fff" strokeWidth={5} />
    </svg>
    <div style={{...FACE, position: 'absolute', left: cx + jolt + tk.x * R - 150, top: cy + tk.y * R + 26, width: 300, textAlign: 'center', opacity: stopTag}}>
      <span style={{display: 'inline-block', background: RED, color: '#fff', textShadow: 'none', fontSize: 46, padding: '6px 18px', borderRadius: 8}}>地面は停止</span>
    </div>
    <Label x={760} y={560} size={56} opacity={wind}>そのまま東へ →</Label>
  </>);
};

// 6. the air goes on: winds round the stopped Earth, racing east
const Kuuki: React.FC<P> = ({t, T, w}) => {
  const cx = 540, cy = 820, R = 330;
  const look: WLook = {...DAY, lat: 24, tilt: -10, lon: 140, cloudShift: 16 * t, lights: 0.2, sunDir: [-0.5, 0.3, 0.81]};
  const rnd = random(23);
  const bands = Array.from({length: 11}, (_, i) => ({lat: -55 + i * 11 + rnd() * 3, rho: 1.03 + rnd() * 0.1, dash: 110 + rnd() * 120, gap: 160 + rnd() * 160,
    speed: 0.8 + rnd() * 0.6, ph: rnd() * 500, wid: 3 + rnd() * 5, a: 0.45 + rnd() * 0.5}));
  const rush = mix(0.6, 1, ease(seg(t, 0, 0.8)));
  return (<>
    <Stars bright={0.85} />
    <Globe w={w} cx={cx} cy={cy} R={R} look={look} />
    <svg width={W} height={H} style={{position: 'absolute'}}>
      <defs><filter id="soft"><feGaussianBlur stdDeviation="1.6" /></filter></defs>
      {bands.map((b, i) => runs(parallel(b.lat, look.lon - 180, look.lon + 180, look, b.rho, 3), cx, cy, R).map((d, j) => (
        <path key={i + '-' + j} d={d} fill="none" stroke="#eaf4ff" strokeWidth={b.wid} strokeLinecap="round" filter="url(#soft)"
          strokeDasharray={`${b.dash} ${b.gap}`} strokeDashoffset={-(b.ph + t * 1300 * b.speed * rush)} opacity={b.a * shown(t, T, 0)} />
      )))}
    </svg>
  </>);
};

// 8. the storm dies down, the sky stays as it is: the still Earth, its line of day and night fixed, the clouds thinning
const Shizuka: React.FC<P> = ({t, T, w}) => {
  const p = t / T;
  const look: WLook = {lat: 16, tilt: -8, lon: 128, sun: 1, fill: 0.1, lights: 0, atmo: 1,
    clouds: mix(1.05, 0.3, ease(seg(t, 0.1, 2.7))), cloudShift: 8 * (1 - Math.exp(-t * 0.9)), sunDir: [-0.96, 0.1, 0.27]};
  return (<>
    <Stars bright={0.95} scale={mix(1.04, 1.0, p)} />
    <Sun x={-120} y={640} size={1100} />
    <Globe w={w} cx={mix(572, 540, p)} cy={830} R={mix(352, 372, p)} look={look} />
  </>);
};

// 9. a day becomes a year: without its turning, a place on the Earth faces the Sun once in each trip round it.
// The marked place (red) keeps its way in space; it is day there only while the Earth is on the far side of it.
const Ichinen: React.FC<P> = ({t, T, w}) => {
  const sx = 540, sy = 690, rx = 350, ry = 150, sinI = ry / rx, cosI = Math.sqrt(1 - sinI * sinI);
  const s = ease(seg(t, 0.25, 2.6)), a = Math.PI / 2 - 2 * Math.PI * s;
  const ex = sx + rx * Math.cos(a), ey = sy + ry * Math.sin(a), R = 66 * (1 + 0.14 * Math.sin(a));
  const sunDir = [-Math.cos(a), Math.sin(a) * sinI, -Math.sin(a) * cosI];
  const n = [0.72, 0.1, 0.69], day = n[0] * sunDir[0] + n[1] * sunDir[1] + n[2] * sunDir[2] > 0;
  const behind = Math.sin(a) < 0;
  const earth = <Globe w={w} cx={ex} cy={ey} R={R} look={{lat: 20, tilt: 0, lon: 135, sun: 1, fill: 0.3, lights: 0, clouds: 0.8, atmo: 1.2, sunDir}} />;
  const trail: string[] = [];
  for (let i = 0; i <= 120 * s; i++) {
    const b = Math.PI / 2 - 2 * Math.PI * (i / 120);
    trail.push(`${i ? 'L' : 'M'} ${sx + rx * Math.cos(b)} ${sy + ry * Math.sin(b)}`);
  }
  const words = shown(t, T, 0.25), swap = ease(seg(t, 1.75, 2.0));
  return (<>
    <Stars bright={0.8} />
    <svg width={W} height={H} style={{position: 'absolute'}}>
      <ellipse cx={sx} cy={sy} rx={rx} ry={ry} fill="none" stroke="rgba(170,200,255,0.55)" strokeWidth={3} strokeDasharray="10 12" />
      <path d={trail.join(' ')} fill="none" stroke="rgba(255,255,255,0.9)" strokeWidth={5} strokeLinecap="round" />
    </svg>
    {behind && earth}
    <Sun x={sx} y={sy} size={430} />
    {!behind && earth}
    <svg width={W} height={H} style={{position: 'absolute'}}>
      <circle cx={ex + R * n[0]} cy={ey - R * n[1]} r={11} fill={day ? '#ffd23a' : RED} stroke="#fff" strokeWidth={4} />
      {day && <circle cx={ex + R * n[0]} cy={ey - R * n[1]} r={26} fill="none" stroke="#ffd23a" strokeWidth={4} opacity={0.8} />}
    </svg>
    <div style={{...FACE, position: 'absolute', left: 0, width: W, top: 975, display: 'flex', justifyContent: 'center', alignItems: 'baseline', gap: 24, opacity: words}}>
      <span style={{fontSize: 96}}>1日</span>
      <span style={{fontSize: 80}}>＝</span>
      <span style={{position: 'relative', display: 'inline-block', width: 330, height: 110}}>
        <span style={{position: 'absolute', left: 0, bottom: 0, width: 330, textAlign: 'center', fontSize: 96, opacity: 1 - swap}}>
          24<span style={{fontSize: 64}}>時間</span>
          <span style={{position: 'absolute', left: 10, right: 10, top: '52%', height: 10, background: RED, transform: `scaleX(${ease(seg(t, 1.6, 1.8))})`, transformOrigin: 'left'}} />
        </span>
        <span style={{position: 'absolute', left: 0, bottom: 0, width: 330, textAlign: 'center', fontSize: 124, color: RED, opacity: swap, transform: `scale(${mix(1.4, 1, swap)})`}}>1年</span>
      </span>
    </div>
  </>);
};

// the land under the sky (9, 16): a dry plain to the horizon, the bare sea floor of the new continent
// (public/earth_seabed.jpg, a stretch of the Pacific floor) laid out in perspective row by row, hazy far away
const HZ = 1010, FH = H - HZ;
let floorTex: HTMLCanvasElement | null = null;
const floorTexture = (w: World) => {
  if (floorTex) return floorTex;
  const m = w.seabed, c = document.createElement('canvas');
  c.width = m.w; c.height = m.h;
  const g = c.getContext('2d')!, img = g.createImageData(m.w, m.h);
  img.data.set(m.d);
  g.putImageData(img, 0, 0);
  return (floorTex = c);
};
const Plain: React.FC<{w: World; light: number; warm?: number; drift?: number; fog?: number[]}> =
  ({w, light, warm = 0, drift = 0, fog = [24, 20, 22]}) => {
    const cv = useRef<HTMLCanvasElement>(null);
    useLayoutEffect(() => {
      const c = cv.current;
      if (!c) return;
      if (c.width !== W) { c.width = W; c.height = FH; }
      const g = c.getContext('2d')!, tex = floorTexture(w), hc = 26;
      g.imageSmoothingEnabled = true;
      g.fillStyle = `rgb(${fog.join(',')})`;
      g.fillRect(0, 0, W, FH);
      for (let j = 2; j < FH; j++) {
        const sw = W * hc / j, z = 1000 * hc / j;            // texels across the row, texels away
        if (sw > 1880) continue;
        const cu = Math.max(320, sw / 2 + 4) + drift;
        g.drawImage(tex, cu - sw / 2, 380 + (z % 300), sw, 1, 0, j, W, 1);
      }
    });
    const f = `rgba(${fog.join(',')},`;
    return (
      <div style={{position: 'absolute', left: 0, top: HZ, width: W, height: FH, overflow: 'hidden'}}>
        <canvas ref={cv} style={{position: 'absolute', left: 0, top: 0, filter: `brightness(${light}) saturate(0.85)`}} />
        <div style={{position: 'absolute', inset: 0, background: `linear-gradient(to bottom, ${f}1) 0%, ${f}0.6) 5%, ${f}0) 22%, rgba(0,0,0,0) 60%, rgba(0,0,0,0.45) 100%)`}} />
        <div style={{position: 'absolute', inset: 0, background: `radial-gradient(ellipse 70% 30% at 84% 0%, rgba(255,150,70,${0.5 * warm}), rgba(255,150,70,0) 100%)`}} />
      </div>
    );
  };
// the stars of an open sky, laid over its colour
const SkyStars: React.FC<{opacity: number}> = ({opacity}) => (
  <div style={{position: 'absolute', inset: 0, mixBlendMode: 'screen', opacity}}><Stars bright={1.1} /></div>
);
const RIDGE = (() => {
  const r = random(7), pts: number[][] = [];
  let y = 0;
  for (let x = 0; x <= W + 30; x += 30) { y = clamp(y + (r() - 0.5) * 7, -9, 5); pts.push([x, y]); }
  return pts;
})();
const Ridge: React.FC = () => (
  <svg width={W} height={H} style={{position: 'absolute'}}>
    <path d={`M 0 ${HZ + 8} ${RIDGE.map(([x, y]) => `L ${x} ${HZ + y}`).join(' ')} L ${W} ${HZ + 8} Z`} fill="#0b0807" />
  </svg>
);
const SkyGrad: React.FC<{top: number[]; low: number[]; warm?: number; wx?: number}> = ({top, low, warm = 0, wx = 0.84}) => (
  <>
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: HZ, background: `linear-gradient(to bottom, rgb(${top.join(',')}), rgb(${low.join(',')}))`}} />
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: HZ,
      background: `radial-gradient(ellipse 55% 45% at ${wx * 100}% 100%, rgba(255,160,80,${warm}), rgba(255,120,60,${warm * 0.35}) 45%, rgba(255,120,60,0) 100%)`}} />
  </>
);
const SunDisc: React.FC<{x: number; y: number; r: number; glow?: number}> = ({x, y, r, glow = 1}) => (
  <>
    <Sun x={x} y={y} size={r * 13 * glow} />
    <div style={{position: 'absolute', left: x - r, top: y - r, width: r * 2, height: r * 2, borderRadius: '50%', background: '#fffbe8',
      boxShadow: `0 0 ${r * 0.8}px rgba(255,240,200,0.95)`}} />
  </>
);
const Compass: React.FC<{east?: number; west?: number; opacity?: number}> = ({east = 0, west = 0, opacity = 1}) => (
  <>
    <Label x={150} y={HZ + 78} size={70} color={rgb([255, 255, 255], [255, 59, 59], east)} opacity={opacity}>東</Label>
    <Label x={930} y={HZ + 78} size={70} color={rgb([255, 255, 255], [255, 59, 59], west)} opacity={opacity}>西</Label>
  </>
);

// 9. the Sun rises in the west: facing south, east on the left, west on the right; the Sun comes up on the right
const Nishi: React.FC<P> = ({t, T, w}) => {
  const up = ease(seg(t, 0.35, 2.0)), dawn = seg(t, 0, 1.6);
  return (<>
    <SkyGrad top={[3, 6, 18]} low={[rgbv(22, 70, dawn), rgbv(26, 52, dawn), rgbv(52, 70, dawn)]} warm={mix(0.15, 0.85, dawn)} />
    <SkyStars opacity={mix(1, 0.4, dawn)} />
    <SunDisc x={895} y={mix(HZ + 60, HZ - 150, up)} r={50} />
    <Ridge />
    <Plain w={w} light={mix(0.3, 0.6, dawn)} warm={dawn} />
    <Compass west={ease(seg(t, 0.5, 0.8))} opacity={shown(t, T, 0)} />
  </>);
};

// 9. … and crosses the sky for half a year, to set in the east
const Yokogiru: React.FC<P> = ({t, T, w}) => {
  const s = ease(seg(t, 0.1, 2.0)), th = Math.PI * s;
  const x = 540 + 380 * Math.cos(th), y = HZ - 470 * Math.sin(th), h = Math.sin(th);
  const months = Math.min(6, 1 + Math.floor(s * 6));
  const path: string[] = [];
  for (let i = 0; i <= 60 * s; i++) { const b = Math.PI * i / 60; path.push(`${i ? 'L' : 'M'} ${540 + 380 * Math.cos(b)} ${HZ - 470 * Math.sin(b)}`); }
  return (<>
    <SkyGrad top={[rgbv(6, 32, h), rgbv(10, 70, h), rgbv(26, 150, h)]} low={[rgbv(80, 150, h), rgbv(60, 190, h), rgbv(70, 225, h)]}
      warm={0.7 * (1 - h)} wx={x / W} />
    <SkyStars opacity={Math.pow(1 - h, 2)} />
    <svg width={W} height={H} style={{position: 'absolute'}}>
      <path d={path.join(' ')} fill="none" stroke="rgba(255,240,200,0.85)" strokeWidth={5} strokeDasharray="3 16" strokeLinecap="round" />
    </svg>
    <SunDisc x={x} y={y} r={46} />
    <Ridge />
    <Plain w={w} light={mix(0.45, 1.0, h)} warm={1 - h} fog={[rgbv(60, 150, h), rgbv(48, 170, h), rgbv(50, 200, h)]} />
    <Compass east={ease(seg(t, 1.6, 1.9))} opacity={shown(t, T, 0)} />
    <div style={{...FACE, position: 'absolute', left: 0, width: W, top: HZ + 120, textAlign: 'center', fontSize: 78, opacity: shown(t, T, 0.1)}}>
      <span style={{color: months === 6 ? RED : '#fff'}}>{months}</span>か月
    </div>
  </>);
};
const rgbv = (a: number, b: number, t: number) => Math.round(mix(a, b, clamp(t)));

// 11. the Earth bulges at the equator as it turns (the bulge drawn far larger than it is: 21 km of 6378)
const Fukurami1: React.FC<P> = ({t, T, w}) => {
  const cx = 540, cy = 800, R = 290, b = ease(seg(t, 0.85, 2.0));
  const look: WLook = {lat: 5, tilt: 0, lon: 60 - 40 * t, sun: 1, fill: 0.1, lights: 0, clouds: 0.55, atmo: 0.8, sunDir: [-0.42, 0.3, 0.86]};
  const eq = parallel(0, look.lon - 180, look.lon + 180, look, 1.003, 3);
  const words = shown(t, T, 0.85);
  return (<>
    <Stars bright={0.8} />
    <svg width={W} height={H} style={{position: 'absolute'}}>
      <ellipse cx={cx} cy={cy} rx={R * (1 + 0.17 * b)} ry={R * (1 - 0.03 * b)} fill="rgba(110,170,255,0.32)" />
    </svg>
    <Globe w={w} cx={cx} cy={cy} R={R} look={look} />
    <svg width={W} height={H} style={{position: 'absolute'}}>
      <line x1={cx} y1={cy - R - 90} x2={cx} y2={cy + R + 70} stroke="rgba(255,255,255,0.8)" strokeWidth={4} strokeDasharray="14 10" />
      <ellipse cx={cx} cy={cy - R - 46} rx={74} ry={20} fill="none" stroke="#fff" strokeWidth={6} strokeDasharray="26 16" strokeDashoffset={-t * 120} />
      {runs(eq, cx, cy, R).map((d, i) => <path key={i} d={d} fill="none" stroke={RED} strokeWidth={4} opacity={0.9} />)}
      <ellipse cx={cx} cy={cy} rx={R * (1 + 0.17 * b)} ry={R * (1 - 0.03 * b)} fill="none" stroke="#fff" strokeWidth={4} strokeDasharray="12 10" opacity={b} />
      {[-1, 1].map((sgn) => {
        const x0 = cx + sgn * (R + 8), x1 = cx + sgn * (R * (1 + 0.17 * b) + 46);
        return (<g key={sgn} opacity={words}>
          <line x1={x0} y1={cy} x2={x1} y2={cy} stroke={RED} strokeWidth={10} strokeLinecap="round" />
          <polygon points={`${x1 + sgn * 24},${cy} ${x1 - sgn * 4},${cy - 20} ${x1 - sgn * 4},${cy + 20}`} fill={RED} />
        </g>);
      })}
    </svg>
    <Label x={cx + R + 10} y={cy - 86} size={54} opacity={words} align="left">赤道</Label>
  </>);
};

// 11–12. the Earth cut in two, from pole to pole (drawn far out of scale): the rock bulges at the equator, and the
// sea on it with it (`p` 0); without the turning the sea becomes round (`p` 1): it drains from the equator, where the
// rock now stands out of it, and deepens at the poles
const C = {x: 540, y: 810}, ROCK = [345, 290], SEA = [370, 306], STILL = 330;
const Section: React.FC<{t: number; p: number; spin: number; stopped: number; flow: number; dir: 1 | -1; labels: number}> =
  ({t, p, spin, stopped, flow, dir, labels}) => {
    const a = mix(SEA[0], STILL, p), b = mix(SEA[1], STILL, p);
    // four arrows just outside the sea, along it: towards the equator (dir 1) or towards the poles (dir -1)
    const arc = (sx: number, sy: number) => {
      const from = dir > 0 ? 62 : 14, to = dir > 0 ? 18 : 64, pts: string[] = [];
      for (let i = 0; i <= 16; i++) {
        const lat = mix(from, to, i / 16) * DEG;
        pts.push(`${i ? 'L' : 'M'} ${C.x + sx * (a + 30) * Math.cos(lat)} ${C.y - sy * (b + 30) * Math.sin(lat)}`);
      }
      const end = mix(from, to, 1) * DEG, pre = mix(from, to, 0.9) * DEG;
      const ex = C.x + sx * (a + 30) * Math.cos(end), ey = C.y - sy * (b + 30) * Math.sin(end);
      const ang = Math.atan2(ey - (C.y - sy * (b + 30) * Math.sin(pre)), ex - (C.x + sx * (a + 30) * Math.cos(pre)));
      const q = (d: number, s: number) => `${ex + Math.cos(ang) * d - Math.sin(ang) * s},${ey + Math.sin(ang) * d + Math.cos(ang) * s}`;
      return {d: pts.join(' '), head: `${q(16, 0)} ${q(-12, 15)} ${q(-12, -15)}`};
    };
    return (
      <svg width={W} height={H} style={{position: 'absolute'}}>
        <defs>
          <radialGradient id="rock" cx="50%" cy="50%" r="50%">
            <stop offset="0" stopColor="#fff0b0" /><stop offset="0.18" stopColor="#ffc24a" /><stop offset="0.42" stopColor="#e8662a" />
            <stop offset="0.8" stopColor="#9a2f18" /><stop offset="1" stopColor="#5a2614" />
          </radialGradient>
          <radialGradient id="sea" cx="50%" cy="50%" r="50%">
            <stop offset="0.8" stopColor="#1d6fd0" /><stop offset="1" stopColor="#3f9bff" />
          </radialGradient>
        </defs>
        <ellipse cx={C.x} cy={C.y} rx={a} ry={b} fill="url(#sea)" />
        <ellipse cx={C.x} cy={C.y} rx={ROCK[0]} ry={ROCK[1]} fill="url(#rock)" stroke="#7a5a3a" strokeWidth={12} />
        <line x1={C.x - a - 40} y1={C.y} x2={C.x + a + 40} y2={C.y} stroke="rgba(255,255,255,0.5)" strokeWidth={3} strokeDasharray="10 10" />
        <line x1={C.x} y1={C.y - b - 96} x2={C.x} y2={C.y + b + 66} stroke="rgba(255,255,255,0.8)" strokeWidth={4} strokeDasharray="14 10" />
        <ellipse cx={C.x} cy={C.y - b - 52} rx={70} ry={18} fill="none" stroke={rgb([255, 255, 255], [255, 59, 59], stopped)} strokeWidth={6}
          strokeDasharray="26 16" strokeDashoffset={-spin * 120} />
        {[[1, 1], [-1, 1], [1, -1], [-1, -1]].map(([sx, sy], i) => {
          const r = arc(sx, sy);
          return (<g key={i} opacity={flow}>
            <path d={r.d} fill="none" stroke="#bfe0ff" strokeWidth={8} strokeLinecap="round" strokeDasharray="22 12" strokeDashoffset={-t * 90} />
            <polygon points={r.head} fill="#bfe0ff" />
          </g>);
        })}
        <text x={C.x + 90} y={C.y - b - 40} fill="#fff" fontFamily="Mincho" fontWeight={800} fontSize={46} opacity={labels}
          style={{paintOrder: 'stroke'}} stroke="rgba(0,0,12,0.9)" strokeWidth={8}>北極</text>
        <text x={C.x + 90} y={C.y + b + 62} fill="#fff" fontFamily="Mincho" fontWeight={800} fontSize={46} opacity={labels}
          style={{paintOrder: 'stroke'}} stroke="rgba(0,0,12,0.9)" strokeWidth={8}>南極</text>
        <text x={C.x + Math.max(a, ROCK[0] + 6) + 14} y={C.y - 18} fill="#fff" fontFamily="Mincho" fontWeight={800} fontSize={46} opacity={labels}
          style={{paintOrder: 'stroke'}} stroke="rgba(0,0,12,0.9)" strokeWidth={8}>赤道</text>
      </svg>
    );
  };

const Fukurami2: React.FC<P> = ({t, T}) => {
  const g = ease(seg(t, 0.9, 2.2));
  return (<>
    <Stars bright={0.7} />
    <Section t={t} p={mix(0.55, 0, g)} spin={t} stopped={0} flow={ease(seg(t, 0.9, 1.2)) * shown(t, T, 0)} dir={1} labels={shown(t, T, 0.1)} />
  </>);
};

// 12. the turning stops (止まると, 0.6–1.7 s), and the sea starts for the poles
const Nagareru1: React.FC<P> = ({t, T}) => {
  const halt = 1.0, run = Math.min(t, halt), p = ease(seg(t, 1.1, 1.95));
  return (<>
    <Stars bright={0.7} />
    <Section t={t} p={p} spin={run} stopped={ease(seg(t, halt, halt + 0.15))} flow={ease(seg(t, 1.1, 1.35)) * shown(t, T, 0)} dir={-1}
      labels={shown(t, T, 0.1)} />
  </>);
};

// 12. … on the globe itself: the sea leaves the equator and floods the north and the south
const Nagareru2: React.FC<P> = ({t, T, w}) => {
  const cx = 540, cy = 815, R = 380;
  const look: WLook = {lat: 24, tilt: -6, lon: 18 - 3 * t, sun: 1, fill: 0.1, lights: 0, clouds: 0, atmo: 1,
    level: ease(seg(t, 0.1, 1.85)), sunDir: [-0.36, 0.34, 0.87]};
  const flow = shown(t, T, 0.1);
  const arrows = [[look.lon - 28, 1], [look.lon + 28, 1], [look.lon - 28, -1], [look.lon + 28, -1]].map(([lon, sgn]) => {
    const pts: Pt[] = [];
    for (let i = 0; i <= 14; i++) pts.push(pt(sgn * mix(8, 46, i / 14), lon, look, 1.004));
    return pts;
  });
  return (<>
    <Stars bright={0.8} />
    <Globe w={w} cx={cx} cy={cy} R={R} look={look} />
    <svg width={W} height={H} style={{position: 'absolute'}}>
      {arrows.map((pts, i) => (<g key={i} opacity={flow}>
        {runs(pts, cx, cy, R).map((d, j) => <path key={j} d={d} fill="none" stroke="#cfe6ff" strokeWidth={9} strokeLinecap="round"
          strokeDasharray="24 14" strokeDashoffset={-t * 100} />)}
        <Head pts={pts} cx={cx} cy={cy} R={R} size={30} color="#cfe6ff" />
      </g>))}
    </svg>
  </>);
};

// 13. a continent all the way round the equator: the camera goes round the still Earth, a line marks the way round
const Tairiku: React.FC<P> = ({t, T, w}) => {
  const cx = 540, cy = 820, R = mix(390, 410, t / T);
  const look: WLook = {lat: 14, tilt: -8, lon: 95 + 26 * t, sun: 1, fill: 0.12, lights: 0, clouds: 0.12, atmo: 1, level: 1,
    sunDir: [-0.4, 0.35, 0.85]};
  const go = ease(seg(t, 1.0, 2.7));
  const ring = parallel(0, look.lon - 180, look.lon - 180 + 360 * go, look, 1.07, 2);
  return (<>
    <Stars bright={0.85} />
    <Globe w={w} cx={cx} cy={cy} R={R} look={look} />
    <svg width={W} height={H} style={{position: 'absolute'}}>
      {runs(ring, cx, cy, R).map((d, i) => <path key={i} d={d} fill="none" stroke="#ffd23a" strokeWidth={7} strokeLinecap="round"
        opacity={shown(t, T, 0.9)} />)}
    </svg>
  </>);
};

// 13. the two seas, in the north and in the south: the view goes from over the north to under the south
const Futatsu: React.FC<P> = ({t, w}) => {
  const tilt = ease(seg(t, 1.25, 2.45));
  const look: WLook = {lat: mix(50, -50, tilt), tilt: 0, lon: 150 + 8 * t, sun: 1, fill: 0.12, lights: 0, clouds: 0.12, atmo: 1, level: 1,
    sunDir: [-0.4, 0.3, 0.87]};
  return (<>
    <Stars bright={0.85} />
    <Globe w={w} cx={540} cy={820} R={400} look={look} />
  </>);
};

// 14. the last: night on the dry plain of the new continent; once in a year, the Sun comes up in the west; then black
const Saigo: React.FC<P> = ({t, T, w}) => {
  const up = ease(seg(t, 0.55, 1.9)), end = ease(seg(t, T - TAIL - 0.55, T - TAIL - 0.08));
  return (<>
    <SkyGrad top={[2, 3, 10]} low={[mix(12, 40, up), mix(14, 30, up), mix(32, 46, up)]} warm={mix(0.05, 0.9, up)} />
    <SkyStars opacity={mix(1, 0.6, up)} />
    <SunDisc x={880} y={mix(HZ + 70, HZ - 30, up)} r={50} glow={mix(0.6, 1, up)} />
    <Ridge />
    <Plain w={w} light={mix(0.22, 0.5, up)} warm={up} drift={t * 14} fog={[rgbv(14, 40, up), rgbv(14, 28, up), rgbv(26, 40, up)]} />
    <Label x={880} y={HZ + 80} size={66} opacity={ease(seg(t, 0.5, 0.9)) * (1 - end)}>西</Label>
    <AbsoluteFill style={{backgroundColor: '#000', opacity: end}} />
  </>);
};

// 5. everything is thrown east faster than sound: a photograph of a street (public/<photo>, kept beside the clip as its
// source) shakes, then tears away to the right, smeared ever more along its way, white streaks racing over it
// The street thrown east: the photo stands still (a slow push-in) until `from`, shakes, then is smeared and flung to
// the right (east) faster and faster, white streaks racing across. iw/ih: the photo's size on screen, ox/oy: its top
// left corner before the throw (so that what matters sits between y 430 and 1200).
type NageProps = {photo: string; from?: number; iw?: number; ih?: number; ox?: number; oy?: number};
const Nagedasu: React.FC<P & NageProps> = ({t, T, photo, from = 0.32, iw = W * 2.2, ih = H, ox = -W * 0.9, oy = 0}) => {
  const go = seg(t, from, T - TAIL), x = 2300 * go * go, smear = mix(0, 70, Math.min(1, go * 2.2));
  const shake = t > from - 0.08 && t < from + 0.35 ? 9 * Math.sin(t * 70) * seg(t, from - 0.08, from + 0.1) * (1 - seg(t, from + 0.1, from + 0.35)) : 0;
  const push = 1 + 0.05 * seg(t, 0, from);
  const rnd = random(31);
  const lines = Array.from({length: 26}, () => ({y: 300 + rnd() * 1000, len: 160 + rnd() * 420, ph: rnd(), w: 2 + rnd() * 5}));
  const cx = W / 2, cy = H * 0.42;
  return (<>
    <svg width={W} height={H} style={{position: 'absolute'}}>
      <defs><filter id="mb" x="-50%" y="0" width="200%" height="100%"><feGaussianBlur stdDeviation={`${smear} 0`} /></filter></defs>
      <g transform={`translate(${cx} ${cy}) scale(${push}) translate(${-cx} ${-cy})`}>
        <image href={staticFile(photo)} x={ox + x + shake} y={oy + shake * 0.6} width={iw} height={ih} preserveAspectRatio="none"
          filter={smear > 0.5 ? 'url(#mb)' : undefined} />
      </g>
      <defs><linearGradient id="nfoot" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#000" stopOpacity="0" />
        <stop offset="1" stopColor="#000" stopOpacity="1" /></linearGradient></defs>
      {oy + ih < H + 2 && <rect x={0} y={oy + ih - 300} width={W} height={300} fill="url(#nfoot)" />}
      {oy + ih < H + 2 && <rect x={0} y={oy + ih - 1} width={W} height={H} fill="#000" />}
      {lines.map((l, i) => {
        const lx = ((l.ph * 1600 + t * 2600 * mix(0.8, 1.3, l.ph)) % 1800) - 400;
        return <line key={i} x1={lx} y1={l.y} x2={lx + l.len} y2={l.y} stroke="#fff" strokeWidth={l.w} strokeLinecap="round"
          opacity={0.75 * ease(seg(t, from + 0.03, from + 0.38)) * (1 - ease(seg(t, T - TAIL - 0.02, T - 0.18)))} />;
      })}
    </svg>
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 45%, rgba(0,0,0,0.55) 100%)'}} />
  </>);
};

export type JitenProps = {shot: string; seconds: number; photo?: string; nage?: Omit<NageProps, 'photo'>};
export const Jiten: React.FC<JitenProps> = ({shot, photo, nage}) => {
  const frame = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  const [w, setW] = useState<World | null>(null);
  const [handle] = useState(() => delayRender('the maps of the Earth'));
  useEffect(() => { loadWorld().then((m) => { setW(m); continueRender(handle); }); }, [handle]);
  const p: P | null = w && {t: frame / fps, T: durationInFrames / fps, w};
  const shots: Record<string, React.FC<P>> = {kaiten: Kaiten, tomaru: Tomaru, tokyo: Tokyo, kansei: Kansei, kuuki: Kuuki, shizuka: Shizuka,
    ichinen: Ichinen, nishi: Nishi, yokogiru: Yokogiru, fukurami1: Fukurami1, fukurami2: Fukurami2, nagareru1: Nagareru1,
    nagareru2: Nagareru2, tairiku: Tairiku, futatsu: Futatsu, saigo: Saigo};
  const Shot = shots[shot] ?? Kaiten;
  if (shot === 'nagedasu') return (
    <AbsoluteFill style={{backgroundColor: '#000'}}>{p && <Nagedasu {...p} {...nage} photo={photo ?? 'jiten_street.jpg'} />}</AbsoluteFill>
  );
  return (
    <AbsoluteFill style={{backgroundColor: '#000'}}>
      <style>{`@font-face{font-family:Mincho;font-weight:800;src:url(${staticFile('mincho.ttf')})}`}</style>
      {p && <Shot {...p} />}
    </AbsoluteFill>
  );
};
