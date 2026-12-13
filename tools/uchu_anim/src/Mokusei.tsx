import React, {useEffect, useLayoutEffect, useRef, useState} from 'react';
import {AbsoluteFill, Img, continueRender, delayRender, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {H, Sky, W, random} from './common';
import {clamp, ease, mix, seg} from './earth';
import {FOG, JLook, JMap, drawJupiter, loadJupiter} from './jupiter';

// "What if you jumped into Jupiter in a spacesuit" (issue #207, 13/12/2026): the clips of one story, one `shot`
// each, built as the model video of 11/12/2026 (Taiyo.tsx): one thing runs through the video, here the astronaut
// (cut out of NASA's photograph of Bruce McCandless II, 1984: public/astronaut.png) falling through Jupiter, drawn
// from the Cassini map (public/jupiter.jpg). The frame draws its tag (y 196), label (y 318-430) and captions
// (y 1210-1330) over a clip, and over the first scene the hook from y 975: what matters stays between y 430 and
// y 1200 (under the hook: above y 960). A clip lasts its time on screen plus the half second in which the next
// picture fades in over it (TAIL): what it tells is over by T - TAIL, and its words fade out before it.
const TAIL = 0.5;
const shown = (t: number, T: number, late = 0.2) => ease(seg(t, late, late + 0.3)) * (1 - ease(seg(t, T - TAIL - 0.02, T - 0.18)));

const RED = '#ff3b3b';
const glow = '0 0 14px rgba(0,0,12,0.95), 0 0 30px rgba(0,0,12,0.85), 0 4px 6px rgba(0,0,0,0.9)';
const FACE: React.CSSProperties = {fontFamily: 'Mincho', fontWeight: 800, color: '#fff', textShadow: glow};
// the astronaut lit by the red heat of the deep
const WARM = 'sepia(0.85) saturate(2.4) hue-rotate(-18deg) brightness(0.92)';

type P = {t: number; T: number; map: JMap};

const Jupiter: React.FC<{map: JMap; cx: number; cy: number; R: number; look: JLook; opacity?: number}> =
  ({map, cx, cy, R, look, opacity = 1}) => {
    const cv = useRef<HTMLCanvasElement>(null);
    useLayoutEffect(() => { if (cv.current) drawJupiter(cv.current, map, cx, cy, R, look); });
    return <canvas ref={cv} width={W} height={H} style={{position: 'absolute', left: 0, top: 0, opacity}} />;
  };

const Stars: React.FC<{bright?: number; dx?: number; scale?: number}> = ({bright = 1, dx = 0, scale = 1}) => (
  <div style={{position: 'absolute', inset: 0, filter: `brightness(${bright})`, transform: `translateX(${dx}px)`}}><Sky scale={scale} /></div>
);

// the astronaut, its centre at (x, y), h pixels high
const Astro: React.FC<{x: number; y: number; h: number; rot?: number; filter?: string; opacity?: number; sx?: number}> =
  ({x, y, h, rot = 0, filter, opacity = 1, sx = 1}) => (
    <div style={{position: 'absolute', left: x, top: y, opacity, transform: `translate(-50%, -50%) rotate(${rot}deg) scaleX(${sx})`}}>
      <Img src={staticFile('astronaut.png')} style={{height: h, display: 'block', filter}} />
    </div>
  );

// a layer of cloud: a seamless cloud of noise, tiled (`size` pixels a tile, around the point (W/2, 820) so that a
// growing size reads as a fall into it), moved by (x, y), in one colour, `alpha` at most
const Fog: React.FC<{tex?: 1 | 2; size: number; x?: number; y?: number; color: string; alpha?: number; blur?: number}> =
  ({tex = 1, size, x = 0, y = 0, color, alpha = 1, blur = 0}) => {
    const cv = useRef<HTMLCanvasElement>(null);
    useLayoutEffect(() => {
      const c = cv.current;
      if (!c) return;
      const g = c.getContext('2d')!, im = FOG[tex - 1];
      g.globalCompositeOperation = 'source-over';
      g.clearRect(0, 0, W, H);
      const pat = g.createPattern(im, 'repeat')!;
      pat.setTransform(new DOMMatrix().translate(W / 2 + x, 820 + y).scale(size / im.width));
      g.fillStyle = pat;
      g.fillRect(0, 0, W, H);
      g.globalCompositeOperation = 'source-in';
      g.fillStyle = color;
      g.fillRect(0, 0, W, H);
      g.globalCompositeOperation = 'source-over';
    });
    return <canvas ref={cv} width={W} height={H} style={{position: 'absolute', left: 0, top: 0, opacity: alpha, filter: blur ? `blur(${blur}px)` : undefined}} />;
  };

const Glow: React.FC<{x: number; y: number; size: number; color: string; opacity?: number}> = ({x, y, size, color, opacity = 1}) => (
  <div style={{position: 'absolute', left: x - size / 2, top: y - size / 2, width: size, height: size, opacity,
    background: `radial-gradient(circle closest-side, ${color} 0%, ${color.replace(/[\d.]+\)$/, '0.35)')} 35%, rgba(0,0,0,0) 100%)`}} />
);

// a stroke of lightning: a jagged line from a to b (midpoint displacement) and its branches
const zig = (rnd: () => number, a: number[], b: number[], rough: number, n = 6): number[][] => {
  let pts = [a, b], d = rough;
  for (let i = 0; i < n; i++) {
    const next = [pts[0]];
    for (let j = 1; j < pts.length; j++) {
      const p = pts[j - 1], q = pts[j], nx = -(q[1] - p[1]), ny = q[0] - p[0], l = Math.hypot(nx, ny) || 1, off = (rnd() * 2 - 1) * d;
      next.push([(p[0] + q[0]) / 2 + nx / l * off, (p[1] + q[1]) / 2 + ny / l * off], q);
    }
    pts = next; d *= 0.55;
  }
  return pts;
};
const boltPaths = (seed: number, a: number[], b: number[], rough: number, branches: number) => {
  const rnd = random(seed), main = zig(rnd, a, b, rough), len = Math.hypot(b[0] - a[0], b[1] - a[1]);
  const dir = Math.atan2(b[1] - a[1], b[0] - a[0]), paths = [{pts: main, w: 1}];
  for (let i = 0; i < branches; i++) {
    const p = main[Math.floor(mix(0.15, 0.8, rnd()) * main.length)], ang = dir + (rnd() < 0.5 ? -1 : 1) * mix(0.35, 0.9, rnd());
    const l = len * mix(0.18, 0.42, rnd());
    paths.push({pts: zig(rnd, p, [p[0] + Math.cos(ang) * l, p[1] + Math.sin(ang) * l], rough * 0.45, 5), w: 0.5});
  }
  return paths;
};
const Bolt: React.FC<{seed: number; a: number[]; b: number[]; rough: number; branches: number; on: number; width?: number}> =
  ({seed, a, b, rough, branches, on, width = 7}) => {
    if (on <= 0.01) return null;
    const paths = boltPaths(seed, a, b, rough, branches), d = (pts: number[][]) => pts.map((p, i) => `${i ? 'L' : 'M'}${p[0].toFixed(1)} ${p[1].toFixed(1)}`).join(' ');
    return (
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, opacity: on}}>
        <defs><filter id={`bg${seed}`} x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="14" /></filter></defs>
        <g filter={`url(#bg${seed})`}>{paths.map((p, i) => <path key={i} d={d(p.pts)} fill="none" stroke="rgba(150,185,255,0.95)" strokeWidth={width * 5 * p.w} strokeLinejoin="round" />)}</g>
        {paths.map((p, i) => <path key={i} d={d(p.pts)} fill="none" stroke="#f4f8ff" strokeWidth={width * p.w} strokeLinejoin="round" strokeLinecap="round" />)}
      </svg>
    );
  };

// streaks rushing up past the faller
const Streaks: React.FC<{t: number; seed: number; n: number; speed: number; color: string; alpha?: number}> = ({t, seed, n, speed, color, alpha = 0.4}) => {
  const rnd = random(seed);
  const s = Array.from({length: n}, () => ({x: rnd() * W, y0: rnd(), l: 80 + rnd() * 260, w: 1.5 + rnd() * 3, v: 0.6 + rnd() * 0.8}));
  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, opacity: alpha}}>
      {s.map((k, i) => {
        const span = H + k.l, y = H - ((k.y0 * span + t * speed * k.v) % span);
        return <line key={i} x1={k.x} y1={y} x2={k.x} y2={y + k.l} stroke={color} strokeWidth={k.w} strokeLinecap="round" />;
      })}
    </svg>
  );
};

// 1. the hook: from the first frame the astronaut dives away from us at Jupiter
const Tobikomu: React.FC<P> = ({t, T, map}) => {
  const go = ease(seg(t, 0, T - TAIL)), fall = 1 - Math.pow(1 - seg(t, 0, T - TAIL + 0.2), 1.7);
  const ax = mix(830, 590, fall), ay = mix(700, 735, fall), ah = mix(500, 44, Math.pow(fall, 0.62));
  return (<>
    <Stars bright={1.15} scale={mix(1.12, 1.24, go)} />
    <Jupiter map={map} cx={540} cy={mix(705, 690, go)} R={mix(290, 330, go)} look={{lon: 30 + t * 5, sun: 1}} />
    <svg width={W} height={H} style={{position: 'absolute'}}>
      <line x1={mix(1000, 900, fall)} y1={mix(560, 640, fall)} x2={ax} y2={ay} stroke="rgba(255,255,255,0.55)" strokeWidth={mix(10, 3, fall)} strokeLinecap="round" opacity={Math.min(1, fall * 4)} />
    </svg>
    <Astro x={ax} y={ay} h={ah} rot={mix(-150, -160, fall)} />
  </>);
};

// 2. the hook: closer, the cloud tops below; a stopwatch runs, and stops on a question mark
const Jikan: React.FC<P> = ({t, T, map}) => {
  const p = ease(seg(t, 0, T - TAIL)), stop = T - TAIL - 0.95;
  const secs = Math.floor(Math.pow(Math.min(t, stop), 1.6) * 260), q = seg(t, stop, stop + 0.15);
  const words = shown(t, T, 0.1);
  return (<>
    <Stars bright={1} />
    <Jupiter map={map} cx={540} cy={mix(1900, 1850, p)} R={mix(1050, 1110, p)} look={{lon: 70 + t * 3, lat: 24, sun: 1, dir: [-0.35, 0.62, 0.7]}} />
    <Astro x={mix(512, 548, p)} y={mix(700, 760, p)} h={mix(120, 72, p)} rot={135} />
    <div style={{...FACE, position: 'absolute', left: 0, width: W, top: 452, textAlign: 'center', fontSize: 150, lineHeight: 1, opacity: words, letterSpacing: 4}}>
      {q < 0.5
        ? <>{String(Math.floor(secs / 60) % 100).padStart(2, '0')}<span style={{fontSize: 76}}>分</span>{String(secs % 60).padStart(2, '0')}<span style={{fontSize: 76}}>秒</span></>
        : <><span style={{color: RED}}>？</span><span style={{fontSize: 76}}>分</span></>}
    </div>
  </>);
};

// 3. "never": an endless fall, the sign of infinity over it
const Eien: React.FC<P> = ({t, T}) => {
  const words = shown(t, T, 0.15), inf = ease(seg(t, 0.25, 0.9));
  return (<>
    <AbsoluteFill style={{background: 'linear-gradient(to bottom, #120a06, #2a160b 60%, #3a1d0c)'}} />
    <Fog tex={1} size={900} y={-t * 520} color="rgb(140,96,60)" alpha={0.55} />
    <Fog tex={2} size={1300} x={120} y={-t * 300} color="rgb(90,60,40)" alpha={0.6} />
    <Streaks t={t} seed={3} n={46} speed={1700} color="rgba(255,236,210,0.9)" alpha={0.35} />
    <Astro x={540 + Math.sin(t * 1.7) * 14} y={960 + Math.sin(t * 2.3) * 8} h={230} rot={120 + t * 26} filter="brightness(0.85) sepia(0.3)" />
    <div style={{...FACE, position: 'absolute', left: 0, width: W, top: 470, textAlign: 'center', fontSize: 300, lineHeight: 1, opacity: words * inf,
      transform: `scale(${mix(0.8, 1, inf)})`, color: '#fff'}}>∞</div>
  </>);
};

// 4. into the cloud tops: Jupiter's own clouds (the map) seen from above, coming up fast; a haze of cloud closes in
const Kumo: React.FC<P> = ({t, T}) => {
  const p = seg(t, 0, T), zoom = mix(1, 1.9, Math.pow(p, 1.4)), mw = 9720;
  const into = ease(seg(t, T - TAIL - 1.1, T - TAIL));
  return (<>
    <div style={{position: 'absolute', inset: 0, transform: `scale(${zoom})`, transformOrigin: '540px 820px'}}>
      <Img src={staticFile('jupiter.jpg')} style={{position: 'absolute', width: mw, height: mw / 2, left: 540 - mw * 0.31, top: 820 - mw / 2 * 0.36, filter: 'contrast(1.15) saturate(1.2)'}} />
    </div>
    <Fog tex={1} size={mix(700, 2600, Math.pow(p, 1.3))} color="rgb(238,226,206)" alpha={mix(0.15, 0.9, into)} />
    <Astro x={545} y={mix(800, 830, p)} h={mix(170, 100, p)} rot={140} opacity={1 - into * 0.6} />
  </>);
};

// 5. deeper: the clouds rise past, the light from above fades away
const Kurayami: React.FC<P> = ({t, T}) => {
  const dark = ease(seg(t, 0.2, T - TAIL));
  return (<>
    <AbsoluteFill style={{background: '#0d0907'}} />
    <Glow x={540} y={300} size={1900} color="rgba(255,244,214,1)" opacity={mix(1, 0, dark)} />
    <Glow x={540} y={300} size={700} color="rgba(255,252,236,1)" opacity={mix(0.9, 0, dark)} />
    <Fog tex={2} size={1200} y={-t * 380} color={`rgb(${mix(170, 70, dark)},${mix(140, 52, dark)},${mix(110, 38, dark)})`} alpha={0.85} />
    <Fog tex={1} size={800} x={200} y={-t * 620} color={`rgb(${mix(120, 40, dark)},${mix(96, 30, dark)},${mix(74, 22, dark)})`} alpha={0.7} />
    <Astro x={540} y={mix(830, 880, dark)} h={mix(320, 300, dark)} rot={135 + t * 8} filter={`brightness(${mix(1, 0.2, dark)})`} />
    <AbsoluteFill style={{background: '#000', opacity: mix(0, 0.12, dark)}} />
  </>);
};

// 6. pitch dark, like ink poured over everything
const Sumi: React.FC<P> = ({t, T}) => {
  const ink = ease(seg(t, 0.15, T - TAIL - 0.05));
  return (<>
    <AbsoluteFill style={{background: '#160f0a'}} />
    <Fog tex={2} size={1100} y={-t * 160} color="rgb(70,52,38)" alpha={mix(0.8, 0.25, ink)} />
    <Astro x={540} y={880} h={300} rot={143 + t * 6} filter="brightness(0.2)" opacity={1 - ink * 0.85} />
    <Fog tex={1} size={mix(500, 1700, ink)} x={-80} y={-200} color="rgb(0,0,0)" alpha={Math.min(1, ink * 1.4)} />
    <Fog tex={2} size={mix(600, 2000, ink)} x={140} y={120} color="rgb(0,0,0)" alpha={Math.min(1, ink * 1.2)} />
    <AbsoluteFill style={{background: '#000', opacity: mix(0.12, 0.9, ink)}} />
  </>);
};

// 7. in the dark, for an instant, a flash: a stroke of lightning lights the clouds
const Inazuma: React.FC<P> = ({t}) => {
  const f = (a: number, d: number) => Math.exp(-Math.max(0, t - a) / d) * (t >= a ? 1 : 0);
  const flash = Math.min(1, f(0.7, 0.09) + 0.7 * f(0.86, 0.07) + 0.85 * f(1.02, 0.16));
  return (<>
    <AbsoluteFill style={{background: '#040406'}} />
    <Fog tex={2} size={1300} y={-t * 60} color="rgb(26,28,40)" alpha={0.8} />
    <Fog tex={1} size={1000} x={60} y={-t * 90} color="rgb(205,220,255)" alpha={flash * 0.85} />
    <Glow x={600} y={760} size={1500} color="rgba(190,210,255,0.9)" opacity={flash * 0.7} />
    <Bolt seed={5} a={[420, 440]} b={[700, 1130]} rough={120} branches={5} on={flash} />
  </>);
};

// 8. lightning hundreds of times stronger than the Earth's: the whole deck of clouds lit, stroke after stroke, and
// the astronaut a small shape in front of it
const Kyodai: React.FC<P> = ({t, T}) => {
  const f = (a: number, d: number) => (t >= a ? Math.exp(-(t - a) / d) : 0);
  const s1 = f(0.15, 0.22), s2 = f(0.55, 0.2), s3 = f(0.9, 0.3), s4 = f(1.35, 0.35);
  const all = Math.min(1, s1 + s2 + s3 + s4), end = 1 - ease(seg(t, T - TAIL - 0.3, T - TAIL));
  return (<>
    <AbsoluteFill style={{background: '#05060a'}} />
    <Fog tex={2} size={1500} y={-t * 50} color="rgb(30,34,52)" alpha={0.9} />
    <Fog tex={1} size={1100} color="rgb(215,226,255)" alpha={all * 0.95 * end} />
    <Glow x={540} y={780} size={2000} color="rgba(200,220,255,0.95)" opacity={all * 0.85 * end} />
    <Bolt seed={11} a={[160, 430]} b={[520, 1180]} rough={150} branches={6} on={s1 * end} width={9} />
    <Bolt seed={17} a={[930, 450]} b={[560, 1150]} rough={150} branches={6} on={s2 * end} width={9} />
    <Bolt seed={23} a={[600, 430]} b={[300, 1190]} rough={170} branches={8} on={s3 * end} width={11} />
    <Bolt seed={29} a={[260, 450]} b={[880, 1170]} rough={180} branches={9} on={s4 * end} width={12} />
    <Astro x={760} y={1020} h={80} rot={135} filter="brightness(0)" />
  </>);
};

// 9. "and here everything turns round": the cold blue above gives way to a red heat rising from below, and the
// falling astronaut turns over
const Gyakuten: React.FC<P> = ({t, T}) => {
  const p = ease(seg(t, 0.2, T - TAIL - 0.2));
  return (<>
    <AbsoluteFill style={{background: '#06080f'}} />
    <Fog tex={2} size={1200} y={-t * 200} color="rgb(40,60,110)" alpha={mix(0.7, 0.1, p)} />
    <Glow x={540} y={mix(2500, 1250, p)} size={2600} color="rgba(255,110,36,0.95)" opacity={mix(0.5, 1, p)} />
    <Fog tex={1} size={1000} y={-t * 260} color="rgb(255,140,60)" alpha={p * 0.45} />
    <Astro x={540} y={820} h={320} rot={mix(140, -40, p)} filter={`brightness(${mix(0.35, 0.9, p)}) ${p > 0.3 ? WARM : ''}`} />
  </>);
};

// 10. the temperature: from the cold of the cloud tops (−150 度) it shoots up
const Ondo: React.FC<P> = ({t, T}) => {
  const rise = ease(seg(t, 1.35, 2.75)), words = shown(t, T, 0.15);
  const top = 500, low = 1000, bulb = 1105, level = mix(low, top - 30, rise);
  const col = `rgb(${mix(80, 255, rise)},${mix(150, 70, rise)},${mix(255, 40, rise)})`;
  return (<>
    <AbsoluteFill style={{background: '#05070d'}} />
    <Fog tex={2} size={1100} y={-t * 140} color="rgb(50,80,140)" alpha={mix(0.6, 0.05, rise)} />
    <div style={{position: 'absolute', left: 0, width: W, top: 0, height: H, opacity: rise,
      background: 'radial-gradient(ellipse 70% 45% at 50% 70%, rgba(255,110,30,0.75), rgba(120,20,5,0.4) 55%, rgba(0,0,0,0) 100%)'}} />
    <svg width={W} height={H} style={{position: 'absolute', opacity: words}}>
      <rect x={490} y={top - 60} width={100} height={bulb - top + 60} rx={50} fill="rgba(255,255,255,0.12)" stroke="#fff" strokeWidth={6} />
      <circle cx={540} cy={bulb} r={78} fill={col} stroke="#fff" strokeWidth={6} />
      <rect x={515} y={level} width={50} height={bulb - level} rx={25} fill={col} />
      {Array.from({length: 9}, (_, i) => <line key={i} x1={600} x2={i % 2 ? 628 : 650} y1={mix(low, top, i / 8)} y2={mix(low, top, i / 8)} stroke="#fff" strokeWidth={4} />)}
      {[0, 1, 2].map((i) => {
        const a = ((t * 1.4 + i / 3) % 1);
        return <path key={i} d={`M ${770} ${mix(980, 560, a) + 40} l 40 -46 l 40 46`} fill="none" stroke={RED} strokeWidth={14} strokeLinecap="round" strokeLinejoin="round" opacity={rise * Math.sin(Math.PI * a)} />;
      })}
    </svg>
    <div style={{...FACE, position: 'absolute', left: 140, width: 330, top: low - 40, textAlign: 'right', fontSize: 66, color: '#bcd4ff', opacity: words * (1 - rise * 0.85)}}>−150度</div>
  </>);
};

// 11. the pressure closes in on the body from every side
const Atsuryoku: React.FC<P> = ({t, T}) => {
  const p = ease(seg(t, 0.2, T - TAIL)), r = mix(250, 185, p) + Math.sin(t * 9) * 6, n = 16, words = shown(t, T, 0.1);
  return (<>
    <AbsoluteFill style={{background: '#140603'}} />
    <Fog tex={1} size={1000} y={-t * 90} color="rgb(150,60,20)" alpha={0.65} />
    <Glow x={540} y={820} size={1300} color="rgba(255,120,40,0.6)" opacity={0.6} />
    <Astro x={540} y={820} h={mix(330, 300, p)} rot={-40} sx={mix(1, 0.9, p)} filter={WARM} />
    <svg width={W} height={H} style={{position: 'absolute', opacity: words}}>
      <circle cx={540} cy={820} r={r + 36} fill="none" stroke="rgba(255,200,150,0.5)" strokeWidth={4} strokeDasharray="10 14" />
      {Array.from({length: n}, (_, i) => {
        const a = i / n * Math.PI * 2, c = Math.cos(a), s = Math.sin(a), r0 = r + 118, r1 = r + 46;
        return (<g key={i}>
          <line x1={540 + c * r0} y1={820 + s * r0} x2={540 + c * r1} y2={820 + s * r1} stroke="#fff" strokeWidth={10} strokeLinecap="round" />
          <path d={`M ${540 + c * r1 - s * 22 + c * 18} ${820 + s * r1 + c * 22 + s * 18} L ${540 + c * (r1 - 26)} ${820 + s * (r1 - 26)} L ${540 + c * r1 + s * 22 + c * 18} ${820 + s * r1 - c * 22 + s * 18}`}
            fill="none" stroke="#fff" strokeWidth={10} strokeLinecap="round" strokeLinejoin="round" />
        </g>);
      })}
    </svg>
  </>);
};

// 12. thousands of kilometres down, the line between the gas above and the liquid below melts away
const Sakaime: React.FC<P> = ({t, T}) => {
  const melt = ease(seg(t, 1.6, T - TAIL - 0.1)), words = shown(t, T, 0.15), y = 830, band = mix(6, 760, melt);
  return (<>
    <AbsoluteFill style={{background: `linear-gradient(to bottom, #3a1a0a 0px, #7a3a14 ${y - band / 2}px, #4a160a ${y + band / 2}px, #200805 ${H}px)`}} />
    <Fog tex={1} size={900} x={-t * 60} y={-t * 30} color="rgb(240,170,100)" alpha={0.42} />
    <svg width={W} height={H} style={{position: 'absolute'}}>
      {Array.from({length: 7}, (_, i) => {
        const yy = y + 60 + i * 48, w = Math.sin(t * 2 + i) * 30;
        return <path key={i} d={`M -20 ${yy} Q 270 ${yy - 14 + w / 3} 540 ${yy} T 1100 ${yy}`} fill="none" stroke="rgba(255,190,130,0.28)" strokeWidth={3} opacity={1 - melt} />;
      })}
      <line x1={0} x2={W} y1={y} y2={y} stroke="#ffe2b8" strokeWidth={6} opacity={(1 - melt) * 0.95} />
    </svg>
    <div style={{...FACE, position: 'absolute', left: 120, width: 300, top: 680, textAlign: 'center', fontSize: 80, opacity: words * (1 - melt)}}>気体</div>
    <div style={{...FACE, position: 'absolute', left: 120, width: 300, top: 900, textAlign: 'center', fontSize: 80, opacity: words * (1 - melt)}}>液体</div>
    <Astro x={700} y={mix(560, 760, ease(seg(t, 0, T - TAIL)))} h={190} rot={135} filter={WARM} />
  </>);
};

// 13. swimming through a fog of glowing hot hydrogen
const Kiri: React.FC<P> = ({t, T}) => {
  const p = seg(t, 0, T);
  return (<>
    <AbsoluteFill style={{background: '#3a0c03'}} />
    <Fog tex={2} size={1300} x={t * 70} y={-t * 40} color="rgb(255,120,30)" alpha={0.85} />
    <Fog tex={1} size={900} x={-t * 120} y={t * 30} color="rgb(255,214,140)" alpha={0.55} blur={2} />
    <Astro x={mix(400, 660, p)} y={820 + Math.sin(t * 2.4) * 22} h={340} rot={45 + Math.sin(t * 2.4) * 6} filter={WARM} />
    <Fog tex={2} size={1700} x={-t * 160} y={300} color="rgb(255,170,80)" alpha={0.35} />
  </>);
};

// 14. Jupiter cut open: down to 20,000 km
const Nimankm: React.FC<P> = ({t, T, map}) => {
  const cx = 540, cy = 790, R = 345, a = 30 * Math.PI / 180, open = ease(seg(t, 0.05, 0.6)), go = ease(seg(t, 0.4, 1.15)), words = shown(t, T, 0.15);
  const a0 = -18 * Math.PI / 180, a1 = 82 * Math.PI / 180, b = mix(a0, a1, open), deep = 1 - 20000 / 71492;
  const wedge = `M ${cx} ${cy} L ${cx + R * Math.cos(a0)} ${cy + R * Math.sin(a0)} A ${R} ${R} 0 0 1 ${cx + R * Math.cos(b)} ${cy + R * Math.sin(b)} Z`;
  const r = mix(1, deep, go), dx = cx + R * r * Math.cos(a), dy = cy + R * r * Math.sin(a);
  return (<>
    <Stars bright={1.1} />
    <Jupiter map={map} cx={cx} cy={cy} R={R} look={{lon: 200 - t * 4, sun: 1}} />
    <svg width={W} height={H} style={{position: 'absolute'}}>
      <defs>
        <radialGradient id="jin" cx={cx} cy={cy} r={R} gradientUnits="userSpaceOnUse">
          <stop offset="0" stopColor="#fff3d0" /><stop offset="0.16" stopColor="#ffc46a" /><stop offset="0.2" stopColor="#c9cfe0" />
          <stop offset={deep - 0.01} stopColor="#8e98b8" /><stop offset={deep + 0.01} stopColor="#b8642c" /><stop offset="0.96" stopColor="#d9a46a" /><stop offset="1" stopColor="#f2d9b0" />
        </radialGradient>
        <clipPath id="jcut"><path d={wedge} /></clipPath>
      </defs>
      <g clipPath="url(#jcut)"><circle cx={cx} cy={cy} r={R} fill="url(#jin)" /></g>
      <path d={wedge} fill="none" stroke="rgba(255,255,255,0.8)" strokeWidth={3} opacity={open} />
      <g opacity={words}>
        <line x1={cx + R * Math.cos(a)} y1={cy + R * Math.sin(a)} x2={dx} y2={dy} stroke={RED} strokeWidth={9} strokeLinecap="round" />
        <circle cx={dx} cy={dy} r={16} fill={RED} stroke="#fff" strokeWidth={5} />
      </g>
    </svg>
    <div style={{...FACE, position: 'absolute', left: dx - 330, width: 300, top: dy - 46, textAlign: 'right', fontSize: 74, opacity: words * ease(seg(t, 0.95, 1.2))}}>2万km</div>
  </>);
};

// 15. pressure two million times the Earth's, 10,000 degrees
const Kyokugen: React.FC<P> = ({t, T}) => {
  const words = shown(t, T, 0.05), pr = ease(seg(t, 0.05, 0.55)), te = ease(seg(t, 0.6, 1.85));
  const temp = Math.round(10000 * te);
  return (<>
    <AbsoluteFill style={{background: 'radial-gradient(ellipse 80% 55% at 50% 60%, #ffcf7a 0%, #ff8a2a 30%, #a8300c 62%, #300804 100%)'}} />
    <Fog tex={1} size={1000} x={t * 80} y={-t * 60} color="rgb(255,236,180)" alpha={0.45} />
    <AbsoluteFill style={{background: 'radial-gradient(ellipse 60% 30% at 50% 38%, rgba(40,6,0,0.55), rgba(40,6,0,0) 100%)'}} />
    <div style={{...FACE, position: 'absolute', left: 0, width: W, top: 470, textAlign: 'center', opacity: words}}>
      <div style={{fontSize: 62}}>圧力 地球の</div>
      <div style={{fontSize: 170, lineHeight: 1.05, color: '#fff'}}>{Math.round(200 * pr)}<span style={{fontSize: 96}}>万倍</span></div>
    </div>
    <div style={{...FACE, position: 'absolute', left: 0, width: W, top: 800, textAlign: 'center', opacity: words * ease(seg(t, 0.5, 0.75))}}>
      <div style={{fontSize: 62}}>温度</div>
      <div style={{fontSize: 170, lineHeight: 1.05, color: te >= 1 ? '#fff' : '#ffe9c0'}}>
        {te >= 1 ? <>1<span style={{fontSize: 96}}>万度</span></> : <>{temp.toLocaleString('en-US')}<span style={{fontSize: 96}}>度</span></>}
      </div>
    </div>
  </>);
};

// the hydrogen molecules (two atoms each) in a box that closes in on them
type Mol = {x: number; y: number; a: number; ph: number; v: number};
const mols = (n: number): Mol[] => { const rnd = random(41); return Array.from({length: n}, () => ({x: rnd(), y: rnd(), a: rnd() * 6.28, ph: rnd() * 6.28, v: 0.5 + rnd()})); };
const Molecules: React.FC<{t: number; bw: number; bh: number; size: number; jitter: number; opacity?: number}> = ({t, bw, bh, size, jitter, opacity = 1}) => (
  <svg width={W} height={H} style={{position: 'absolute', opacity}}>
    <defs><radialGradient id="atom" cx="35%" cy="35%" r="65%"><stop offset="0" stopColor="#ffffff" /><stop offset="0.5" stopColor="#9fd0ff" /><stop offset="1" stopColor="#2d5fa8" /></radialGradient></defs>
    {mols(42).map((m, i) => {
      const x = 540 + (m.x - 0.5) * (bw - size * 3) + Math.sin(t * 6 * m.v + m.ph) * jitter, y = 820 + (m.y - 0.5) * (bh - size * 3) + Math.cos(t * 5 * m.v + m.ph) * jitter;
      const a = m.a + t * m.v * 2, dx = Math.cos(a) * size * 0.55, dy = Math.sin(a) * size * 0.55;
      return <g key={i}><circle cx={x - dx} cy={y - dy} r={size} fill="url(#atom)" /><circle cx={x + dx} cy={y + dy} r={size} fill="url(#atom)" /></g>;
    })}
  </svg>
);

// 16. crushed by that pressure
const Oshitsubusu: React.FC<P> = ({t, T}) => {
  const p = ease(seg(t, 0.15, T - TAIL - 0.1)), bw = mix(900, 520, p), bh = mix(700, 430, p), words = shown(t, T, 0.1);
  const arrows = [[-1, 0], [1, 0], [0, -1], [0, 1]];
  return (<>
    <AbsoluteFill style={{background: 'radial-gradient(ellipse 70% 50% at 50% 43%, #3a1408, #120402 80%)'}} />
    <Molecules t={t} bw={bw} bh={bh} size={mix(26, 20, p)} jitter={mix(14, 5, p)} />
    <svg width={W} height={H} style={{position: 'absolute', opacity: words}}>
      <rect x={540 - bw / 2} y={820 - bh / 2} width={bw} height={bh} fill="none" stroke="rgba(255,255,255,0.75)" strokeWidth={5} />
      {arrows.map(([ax, ay], i) => {
        const ex = 540 + ax * (bw / 2 + 30), ey = 820 + ay * (bh / 2 + 30), sx = ex + ax * 120, sy = ey + ay * 120;
        return (<g key={i}>
          <line x1={sx} y1={sy} x2={ex} y2={ey} stroke={RED} strokeWidth={16} strokeLinecap="round" />
          <path d={`M ${ex + ax * 34 - ay * 34} ${ey + ay * 34 - ax * 34} L ${ex} ${ey} L ${ex + ax * 34 + ay * 34} ${ey + ay * 34 + ax * 34}`} fill="none" stroke={RED} strokeWidth={16} strokeLinecap="round" strokeLinejoin="round" />
        </g>);
      })}
    </svg>
  </>);
};

// 17. the hydrogen becomes a liquid metal that carries electricity
const Kinzoku: React.FC<P> = ({t, T}) => {
  const melt = ease(seg(t, 0.05, 1.0)), spark = seg(t, 0.75, T - TAIL), end = 1 - ease(seg(t, T - TAIL - 0.25, T - TAIL));
  const rx = mix(260, 470, melt), ry = mix(215, 300, melt);
  const arc = (k: number) => Math.max(0, Math.sin((t * 7 + k * 1.7) % Math.PI)) * (spark > 0 ? 1 : 0) * end;
  return (<>
    <AbsoluteFill style={{background: 'radial-gradient(ellipse 70% 50% at 50% 43%, #2a1208, #0c0302 80%)'}} />
    <Molecules t={t} bw={520} bh={430} size={20} jitter={5} opacity={1 - melt} />
    <svg width={W} height={H} style={{position: 'absolute'}}>
      <defs>
        <radialGradient id="metal" cx="40%" cy="32%" r="75%">
          <stop offset="0" stopColor="#ffffff" /><stop offset="0.18" stopColor="#e6ebf2" /><stop offset="0.45" stopColor="#8d97a6" />
          <stop offset="0.7" stopColor="#4a505c" /><stop offset="0.9" stopColor="#a8b2c2" /><stop offset="1" stopColor="#5a3020" />
        </radialGradient>
      </defs>
      <ellipse cx={540} cy={830} rx={rx + Math.sin(t * 3) * 10} ry={ry + Math.cos(t * 3.4) * 8} fill="url(#metal)" opacity={melt} />
      {[0, 1, 2].map((i) => <ellipse key={i} cx={540} cy={830} rx={(rx * (0.3 + ((t * 0.5 + i / 3) % 1) * 0.7))} ry={ry * (0.3 + ((t * 0.5 + i / 3) % 1) * 0.7)}
        fill="none" stroke="rgba(255,255,255,0.35)" strokeWidth={3} opacity={melt * Math.sin(Math.PI * ((t * 0.5 + i / 3) % 1))} />)}
    </svg>
    <Bolt seed={61 + Math.floor(t * 8)} a={[330, 760]} b={[760, 900]} rough={60} branches={3} on={arc(0)} width={5} />
    <Bolt seed={71 + Math.floor(t * 8)} a={[720, 690]} b={[380, 960]} rough={60} branches={3} on={arc(1)} width={5} />
    <Bolt seed={81 + Math.floor(t * 8)} a={[430, 640]} b={[650, 1020]} rough={60} branches={2} on={arc(2)} width={4} />
  </>);
};

// the sea of liquid metal: a wide shining surface whose horizon is a curve, ripples running on it
const Sea: React.FC<{t: number; top: number; hitX?: number; hit?: number}> = ({t, top, hitX = 540, hit = -1}) => (
  <svg width={W} height={H} style={{position: 'absolute'}}>
    <defs>
      <linearGradient id="sea" x1="0" x2="0" y1="0" y2="1">
        <stop offset="0" stopColor="#ffe6c4" /><stop offset="0.012" stopColor="#d9c3a8" /><stop offset="0.06" stopColor="#8e8a8c" />
        <stop offset="0.18" stopColor="#5b5d66" /><stop offset="0.4" stopColor="#2c2e36" /><stop offset="1" stopColor="#0d0e12" />
      </linearGradient>
    </defs>
    <path d={`M -40 ${top + 30} Q 540 ${top - 30} 1120 ${top + 30} L 1120 ${H} L -40 ${H} Z`} fill="url(#sea)" />
    {Array.from({length: 10}, (_, i) => {
      const y = top + 40 + i * i * 9 + ((t * 30) % 20), w = 0.5 + i * 0.15;
      return <path key={i} d={`M -40 ${y} Q 270 ${y - 8 * w + Math.sin(t * 2 + i) * 5} 540 ${y} T 1120 ${y}`} fill="none" stroke={i % 3 ? 'rgba(255,170,100,0.32)' : 'rgba(235,240,255,0.4)'} strokeWidth={2 + i * 0.5} />;
    })}
    {hit >= 0 && [0, 0.25, 0.5].map((d, i) => {
      const p = clamp((hit - d) / 1.2);
      return p > 0 && p < 1 ? <ellipse key={i} cx={hitX} cy={top + 6} rx={40 + p * 420} ry={8 + p * 70} fill="none" stroke="#fff6e6" strokeWidth={5 * (1 - p)} opacity={1 - p} /> : null;
    })}
  </svg>
);

// 18. pushed back by the sea of liquid metal, and held there
const Oshikaesu: React.FC<P> = ({t, T}) => {
  const top = 1000, touch = 0.62;
  let y: number;
  if (t < touch) y = mix(520, top - 70, Math.pow(t / touch, 1.6));
  else if (t < touch + 0.7) y = mix(top - 70, 830, ease((t - touch) / 0.7));
  else y = 830 + Math.sin((t - touch - 0.7) * 3.2) * 18 * Math.exp(-(t - touch - 0.7) * 2.2);
  return (<>
    <AbsoluteFill style={{background: 'linear-gradient(to bottom, #120504, #3a1408 70%, #5a2410)'}} />
    <Fog tex={2} size={1300} x={t * 40} y={-400} color="rgb(200,100,40)" alpha={0.4} />
    <Glow x={540} y={top} size={1500} color="rgba(255,190,120,0.7)" opacity={0.45} />
    <Sea t={t} top={top} hit={t - touch} />
    <Astro x={540} y={y} h={240} rot={-40 + (t > touch ? mix(0, 12, ease(seg(t, touch, touch + 0.8))) : 0)} filter={WARM} />
  </>);
};

// 19. deep inside the giant, floating
const Tadayou: React.FC<P> = ({t, T}) => {
  const p = ease(seg(t, 0, T)), rnd = random(91);
  const motes = Array.from({length: 60}, () => ({x: rnd() * W, y: 420 + rnd() * 820, s: 2 + rnd() * 4, ph: rnd() * 6.28}));
  return (<>
    <AbsoluteFill style={{background: 'radial-gradient(ellipse 90% 60% at 50% 85%, #7a2c0a 0%, #3e1206 55%, #220904 100%)'}} />
    <Fog tex={1} size={1400} x={t * 30} y={-t * 20} color="rgb(170,76,26)" alpha={0.6} />
    <svg width={W} height={H} style={{position: 'absolute'}}>
      {motes.map((m, i) => <circle key={i} cx={m.x + Math.sin(t * 0.8 + m.ph) * 16} cy={m.y - t * 14} r={m.s} fill="#ffd9a0" opacity={0.25 + 0.35 * Math.sin(t * 2 + m.ph) ** 2} />)}
    </svg>
    <Astro x={540} y={mix(800, 820, p)} h={mix(320, 220, p)} rot={-40 + t * 9} filter={WARM} />
  </>);
};

// 20. Jupiter from far, turning, and you somewhere deep inside it, for ever; into black
const Kyojin: React.FC<P> = ({t, T, map}) => {
  const p = ease(seg(t, 0, T - TAIL - 0.6)), R = mix(1150, 250, Math.pow(p, 0.8)), cy = mix(1700, 780, Math.pow(p, 0.8)), beat = 0.5 + 0.5 * Math.sin(t * 4);
  return (<>
    <Stars bright={1.2} scale={mix(1.2, 1.05, p)} />
    <Jupiter map={map} cx={540} cy={cy} R={R} look={{lon: 260 - t * 6, lat: mix(30, 8, p), sun: 1, amb: 0.04}} />
    <Glow x={540 + R * 0.08} y={cy + R * 0.12} size={R * 0.5} color="rgba(255,236,200,0.9)" opacity={(0.3 + 0.35 * beat) * p} />
    <AbsoluteFill style={{backgroundColor: '#000', opacity: ease(seg(t, T - TAIL - 1.0, T - TAIL - 0.12))}} />
  </>);
};

export type MokuseiProps = {shot: string; seconds: number};
const SHOTS: Record<string, React.FC<P>> = {tobikomu: Tobikomu, jikan: Jikan, eien: Eien, kumo: Kumo, kurayami: Kurayami, sumi: Sumi,
  inazuma: Inazuma, kyodai: Kyodai, gyakuten: Gyakuten, ondo: Ondo, atsuryoku: Atsuryoku, sakaime: Sakaime, kiri: Kiri,
  nimankm: Nimankm, kyokugen: Kyokugen, oshitsubusu: Oshitsubusu, kinzoku: Kinzoku, oshikaesu: Oshikaesu, tadayou: Tadayou, kyojin: Kyojin};

export const Mokusei: React.FC<MokuseiProps> = ({shot}) => {
  const frame = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  const [map, setMap] = useState<JMap | null>(null);
  const [handle] = useState(() => delayRender('the map of Jupiter'));
  useEffect(() => { loadJupiter().then((m) => { setMap(m); continueRender(handle); }); }, [handle]);
  const Shot = SHOTS[shot];
  return (
    <AbsoluteFill style={{backgroundColor: '#000'}}>
      <style>{`@font-face{font-family:Mincho;font-weight:800;src:url(${staticFile('mincho.ttf')})}`}</style>
      {map && Shot && <Shot t={frame / fps} T={durationInFrames / fps} map={map} />}
    </AbsoluteFill>
  );
};
