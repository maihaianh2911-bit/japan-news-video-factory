import React, {useEffect, useLayoutEffect, useRef, useState} from 'react';
import {AbsoluteFill, Img, continueRender, delayRender, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {H, Sky, W, random} from './common';
import {HALO, Look, Maps, clamp, drawEarth, ease, loadMaps, mix, seg} from './earth';

// "What if the Earth lost the Sun" (trial of 11/12/2026): the clips of one story, one `shot` each. The frame draws
// its own tag (y 196), label (y 318) and captions (y 1290) over a clip, and the hook in the middle (y 970-1410), so
// what matters of a clip stays between y 430 and y 1200 (the two clips under a hook: above y 960).
//
// The time of a clip (`seconds`) is the time its picture has on screen plus the half second in which the next picture
// fades in over it (news/render.py, PHOTO_FADE): a shorter clip is slowed down, and its end is seen only under that
// fade. So what a clip tells is over half a second before its end (`T - TAIL`), and its figures fade out there, or
// they show through the next picture. The first half second of a clip fades in over the picture before it.
export const TAIL = 0.5;
// words and figures drawn in a clip: in after the fade from the picture before, out before the next one shows
export const shown = (t: number, T: number, late = 0.2) => ease(seg(t, late, late + 0.3)) * (1 - ease(seg(t, T - TAIL - 0.02, T - 0.18)));

export const RED = '#ff3b3b';
export const glow = '0 0 14px rgba(0,0,12,0.95), 0 0 30px rgba(0,0,12,0.85), 0 4px 6px rgba(0,0,0,0.9)';
export const FACE: React.CSSProperties = {fontFamily: 'Mincho', fontWeight: 800, color: '#fff', textShadow: glow};

const Earth: React.FC<{maps: Maps; cx: number; cy: number; R: number; look: Look; opacity?: number}> =
  ({maps, cx, cy, R, look, opacity = 1}) => {
    const cv = useRef<HTMLCanvasElement>(null);
    const r = Math.max(4, Math.round(R));
    useLayoutEffect(() => { if (cv.current) drawEarth(cv.current, maps, r, look); });
    const half = Math.ceil(r * HALO);
    return <canvas ref={cv} style={{position: 'absolute', left: cx - half, top: cy - half, opacity}} />;
  };

// the Sun as a glow around (x, y); `size` is the width of the whole glow
export const Sun: React.FC<{x: number; y: number; size: number; opacity?: number}> = ({x, y, size, opacity = 1}) => (
  <div style={{position: 'absolute', left: x - size / 2, top: y - size / 2, width: size, height: size, opacity,
    background: 'radial-gradient(circle closest-side, rgba(255,250,235,1) 0%, rgba(255,226,160,0.9) 12%, rgba(255,170,70,0.42) 33%, rgba(255,120,40,0.12) 64%, rgba(255,120,40,0) 96%)'}} />
);

export const Stars: React.FC<{bright?: number; dx?: number; scale?: number}> = ({bright = 1, dx = 0, scale = 1}) => (
  <div style={{position: 'absolute', inset: 0, filter: `brightness(${bright})`, transform: `translateX(${dx}px)`}}><Sky scale={scale} /></div>
);

const Temp: React.FC<{v: number; opacity?: number}> = ({v, opacity = 1}) => {
  const n = Math.round(v);
  return (
    <div style={{...FACE, position: 'absolute', left: 0, width: W, top: 452, display: 'flex', justifyContent: 'center', alignItems: 'baseline', gap: 22, opacity}}>
      <span style={{fontSize: 62}}>平均気温</span>
      <span style={{fontSize: 150, lineHeight: 1, color: n < 0 ? RED : '#fff', minWidth: 370, textAlign: 'right'}}>{n < 0 ? '−' : ''}{Math.abs(n)}</span>
      <span style={{fontSize: 84}}>度</span>
    </div>
  );
};

type P = {t: number; T: number; maps: Maps};
const turn = (t: number, from: number) => from - t * 2.2;      // the globe turns east, Japan near the middle
const DAY: Omit<Look, 'lon'> = {sun: 1, fill: 0, lights: 0.9, ice: 0, clouds: 1, atmo: 1};
const ICE: Omit<Look, 'lon'> = {sun: 0, fill: 0.92, lights: 0, ice: 1.12, clouds: 0, atmo: 0};

// 1. the hook: from the first frames the Earth comes off its orbit. The view stays with the Earth; the Sun and the
// orbit fall away behind it (towards the point V), a trail marks the way it has come, and the sunlight on it fades
const Hajime: React.FC<P> = ({t, T, maps}) => {
  const go = 1 - Math.pow(1 - seg(t, 0.08, 2.5), 3), drift = ease(t / T);
  const s = mix(1, 0.24, go), V = [96, 548], S0 = [26, 410], E0 = [548, 726];
  const at = (p: number[]) => [V[0] + s * (p[0] - V[0]), V[1] + s * (p[1] - V[1])];
  const sun = at(S0), from = at(E0), orbit = Math.hypot(E0[0] - S0[0], E0[1] - S0[1]) * s;
  const ex = mix(E0[0], 612, drift), ey = mix(E0[1], 716, drift);
  const snap = seg(t, 0.08, 0.6);
  return (<>
    <Stars bright={mix(0.5, 1.05, go)} dx={-go * 96} scale={1.22} />
    <Sun x={sun[0]} y={sun[1]} size={1300 * mix(1, 0.3, go)} />
    <svg width={W} height={H} style={{position: 'absolute'}}>
      <circle cx={sun[0]} cy={sun[1]} r={orbit} fill="none" stroke="rgba(170,200,255,0.75)" strokeWidth={4} strokeDasharray="14 14" />
      <line x1={from[0]} y1={from[1]} x2={ex} y2={ey} stroke={RED} strokeWidth={16} opacity={0.42 * go} strokeLinecap="round" />
      <line x1={from[0]} y1={from[1]} x2={ex} y2={ey} stroke="rgba(255,255,255,0.95)" strokeWidth={4} opacity={Math.min(1, go * 3)} strokeLinecap="round" />
      <circle cx={from[0]} cy={from[1]} r={mix(10, 20, go)} fill={RED} stroke="#fff" strokeWidth={4} opacity={Math.min(1, go * 4)} />
      <circle cx={E0[0]} cy={E0[1]} r={mix(226, 400, snap)} fill="none" stroke="#fff" strokeWidth={mix(10, 1, snap)} opacity={0.8 * Math.sin(Math.PI * snap)} />
    </svg>
    <Earth maps={maps} cx={ex} cy={ey} R={mix(228, 218, drift)} look={{...DAY, sun: mix(1, 0.5, go), lights: mix(0.9, 1.15, go), lon: turn(t, 152)}} />
  </>);
};

// 2. the hook: the Earth leaves its orbit along a straight line; the view draws back as it flies off
const Tobidasu: React.FC<P> = ({t, T, maps}) => {
  const sx = 370, sy = 700, rx = 300, ry = 128, leave = 0.6;
  const a0 = 205 * Math.PI / 180, a1 = 270 * Math.PI / 180;
  const a = mix(a0, a1, clamp(t / leave));
  const speed = (a1 - a0) / leave * rx;                           // pixels a second at the top of the orbit
  const out = Math.max(0, t - leave), far = ease(seg(t, leave, T - TAIL));
  const ex = t < leave ? sx + rx * Math.cos(a) : sx + speed * out, ey = t < leave ? sy + ry * Math.sin(a) : sy - ry - out * 26;
  const scale = mix(1, 0.52, far);
  return (<>
    <Stars bright={0.9} />
    <div style={{position: 'absolute', inset: 0, transform: `scale(${scale})`, transformOrigin: `${sx}px ${sy}px`}}>
      <svg width={W * 2} height={H} style={{position: 'absolute', overflow: 'visible'}}>
        <ellipse cx={sx} cy={sy} rx={rx} ry={ry} fill="none" stroke="rgba(170,200,255,0.7)" strokeWidth={4 / scale} strokeDasharray="12 12" />
        {t > leave && <line x1={sx} y1={sy - ry} x2={ex} y2={ey} stroke={RED} strokeWidth={12 / scale} opacity={0.4} />}
        {t > leave && <line x1={sx} y1={sy - ry} x2={ex} y2={ey} stroke="rgba(255,255,255,0.95)" strokeWidth={4 / scale} />}
      </svg>
      <Sun x={sx} y={sy} size={760} />
      <Earth maps={maps} cx={ex} cy={ey} R={mix(50, 58, far) / scale} look={{...DAY, lon: 150, atmo: 1.4}} />
    </div>
  </>);
};

// 3. sunlight needs 8 minutes 19 seconds to reach the Earth (a hard cut follows: its tail is not seen)
const Hikari: React.FC<P> = ({t, T, maps}) => {
  const y = 820, x0 = 240, x1 = 872, end = T - TAIL, go = seg(t, 0.35, end - 0.75);
  const px = mix(x0, x1, go), secs = Math.round(499 * go), hit = seg(t, end - 0.75, end - 0.5) * (1 - seg(t, end - 0.5, end - 0.2));
  const words = ease(seg(t, 0.2, 0.5));
  return (<>
    <Stars bright={0.8} />
    <Sun x={110} y={y} size={620} />
    <svg width={W} height={H} style={{position: 'absolute'}}>
      <defs><linearGradient id="tail" x1="0" x2="1"><stop offset="0" stopColor="rgba(255,230,150,0)" /><stop offset="1" stopColor="rgba(255,244,200,1)" /></linearGradient></defs>
      <line x1={x0} y1={y} x2={x1} y2={y} stroke="rgba(200,215,255,0.45)" strokeWidth={3} strokeDasharray="8 12" />
      <rect x={Math.max(x0, px - 190)} y={y - 5} width={px - Math.max(x0, px - 190)} height={10} rx={5} fill="url(#tail)" />
      <circle cx={px} cy={y} r={15} fill="#fff8dc" />
      <circle cx={px} cy={y} r={34} fill="rgba(255,236,170,0.35)" />
      <circle cx={950} cy={y} r={mix(70, 120, hit)} fill="rgba(255,240,190,0.5)" opacity={hit} />
    </svg>
    <Earth maps={maps} cx={950} cy={y} R={62} look={{...DAY, lon: 140, atmo: 1.3}} />
    <div style={{...FACE, position: 'absolute', left: 0, width: W, top: 520, textAlign: 'center', fontSize: 170, lineHeight: 1, letterSpacing: 4, opacity: words}}>
      {Math.floor(secs / 60)}<span style={{fontSize: 80}}>分</span><span style={{color: RED}}>{String(secs % 60).padStart(2, '0')}</span><span style={{fontSize: 80}}>秒</span>
    </div>
    <div style={{...FACE, position: 'absolute', left: 0, width: W, top: 905, textAlign: 'center', fontSize: 52, color: '#cfdcff', opacity: words}}>太陽から地球まで 約1億5000万km</div>
  </>);
};

// 4. eight minutes later: the sunlight stops, the cities glow on a black Earth, the stars come out
const Kieru: React.FC<P> = ({t, maps}) => {
  const snap = 1.62, off = ease(seg(t, snap, snap + 0.14));
  return (<>
    <Stars bright={mix(0.5, 1.4, off)} scale={1 + t * 0.006} />
    <Sun x={130} y={390} size={1300} opacity={1 - off} />
    <Earth maps={maps} cx={540} cy={830} R={326 + t * 4} look={{lon: turn(t, 146), sun: 1 - off, fill: 0.16 * off, lights: mix(0.9, 1.35, off), ice: 0, clouds: 1, atmo: mix(1, 0.55, off)}} />
  </>);
};

// 5. the countdown: the dark Earth and the four steps of the story
const Countdown: React.FC<P> = ({t, T, maps}) => {
  const steps = ['8分', '1週間', '1年', '数百年'], x0 = 150, x1 = 930, y = 1085;
  const go = seg(t, 0.3, T - TAIL - 0.3), words = shown(t, T, 0.1);
  return (<>
    <Stars bright={1.3} />
    <Earth maps={maps} cx={540} cy={720} R={250} look={{lon: turn(t, 142), sun: 0, fill: 0.2, lights: 1.5, ice: 0, clouds: 1, atmo: 0.55, cold: 1}} />
    <svg width={W} height={H} style={{position: 'absolute', opacity: words}}>
      <line x1={x0} y1={y} x2={x1} y2={y} stroke="rgba(255,255,255,0.3)" strokeWidth={6} strokeLinecap="round" />
      <line x1={x0} y1={y} x2={mix(x0, x1, go)} y2={y} stroke={RED} strokeWidth={8} strokeLinecap="round" />
      {steps.map((_, i) => {
        const on = go >= i / 3 - 0.001;
        return <circle key={i} cx={mix(x0, x1, i / 3)} cy={y} r={on ? 17 : 12} fill={on ? RED : '#8a8fa3'} stroke="#fff" strokeWidth={on ? 4 : 0} />;
      })}
    </svg>
    {steps.map((s, i) => {
      const on = ease(seg(go, i / 3 - 0.04, i / 3 + 0.04));
      return <div key={s} style={{...FACE, position: 'absolute', left: mix(x0, x1, i / 3) - 150, width: 300, top: 992, textAlign: 'center', fontSize: mix(46, 58, on),
        color: on > 0.5 ? '#fff' : '#8a8fa3', opacity: words}}>{s}</div>;
    })}
  </>);
};

// 6-8. the Earth freezes: the average temperature runs down, the ice comes from the poles, the cities go out
const Kooru: React.FC<P & {step: 1 | 2 | 3}> = ({t, T, maps, step}) => {
  const from = step === 1 ? 138 : step === 2 ? 131 : 124;
  let temp: number, look: Omit<Look, 'lon'>;
  // no sunlight any more: the land and the open sea stay dim and blue (`cold`), the ice is what shows as it spreads
  if (step === 1) {
    temp = mix(15, -1, ease(seg(t, 0.4, 2.4)));
    look = {sun: 0, fill: mix(0.3, 0.84, ease(seg(t, 0, 1.6))), lights: mix(1.5, 0.7, ease(seg(t, 0.6, T))), ice: 0.36 * ease(seg(t, 0.3, T - TAIL)), clouds: mix(1, 0.7, t / T), atmo: 0.6, cold: 1};
  } else if (step === 2) {
    temp = mix(-1, -70, ease(seg(t, 0.3, 1.75)));
    look = {sun: 0, fill: 0.86, lights: 0.7 * (1 - ease(seg(t, 0, 1.8))), ice: mix(0.36, 0.82, ease(seg(t, 0, T - TAIL))), clouds: mix(0.7, 0.3, t / T), atmo: 0.6, cold: 1};
  } else {
    temp = mix(-70, -200, ease(seg(t, 1.6, 3.3)));
    look = {sun: 0, fill: mix(0.86, 0.92, t / T), lights: 0, ice: mix(0.82, 1.12, ease(seg(t, 0.2, 3.3))), clouds: 0.3 * (1 - ease(seg(t, 0, 2.5))), atmo: 0.6, cold: 1};
  }
  return (<>
    <Stars bright={1.3} />
    <Earth maps={maps} cx={540} cy={905} R={285} look={{...look, lon: turn(t, from)}} />
    <Temp v={temp} opacity={shown(t, T)} />
  </>);
};

// the frozen ground at night, its horizon a wide curve
const Ground: React.FC<{top: number; light?: number}> = ({top, light = 1}) => (
  <svg width={W} height={H} style={{position: 'absolute'}}>
    <defs>
      <linearGradient id="ice" x1="0" x2="0" y1="0" y2="1">
        <stop offset="0" stopColor={`rgb(${118 * light},${148 * light},${190 * light})`} />
        <stop offset="0.035" stopColor={`rgb(${52 * light},${72 * light},${106 * light})`} />
        <stop offset="0.14" stopColor={`rgb(${22 * light},${33 * light},${54 * light})`} />
        <stop offset="1" stopColor="rgb(4,7,14)" />
      </linearGradient>
    </defs>
    <circle cx={540} cy={top + 2600} r={2600} fill="url(#ice)" />
    <circle cx={540} cy={top + 2600} r={2600} fill="none" stroke="rgba(215,232,255,0.6)" strokeWidth={3} />
    {[70, 170, 300].map((d, i) => <ellipse key={i} cx={[300, 760, 470][i]} cy={top + d + 40} rx={[420, 380, 560][i]} ry={[10, 12, 16][i]} fill={`rgba(150,180,220,${0.10 * light})`} />)}
  </svg>
);

// 9. a year later the Sun is one small point of light over the ice
const Ten: React.FC<P> = ({t, T}) => {
  const p = ease(t / T), r = mix(20, 6, p), x = 610, y = 660;
  return (<>
    <Stars bright={1.35} scale={1 + t * 0.004} />
    <div style={{position: 'absolute', left: x - 260, top: y - 260, width: 520, height: 520, opacity: mix(0.9, 0.5, p),
      background: 'radial-gradient(circle, rgba(255,246,220,0.95) 0%, rgba(255,236,190,0.35) 7%, rgba(255,230,170,0.08) 22%, rgba(255,230,170,0) 50%)', transform: `scale(${mix(1, 0.5, p)})`}} />
    <svg width={W} height={H} style={{position: 'absolute'}}>
      <circle cx={x} cy={y} r={r} fill="#fffbe8" />
      <line x1={x - mix(120, 44, p)} y1={y} x2={x + mix(120, 44, p)} y2={y} stroke="rgba(255,248,220,0.55)" strokeWidth={2} />
      <line x1={x} y1={y - mix(120, 44, p)} x2={x} y2={y + mix(120, 44, p)} stroke="rgba(255,248,220,0.55)" strokeWidth={2} />
    </svg>
    <Ground top={1035} light={mix(1, 0.72, p)} />
    <div style={{position: 'absolute', left: x - 70, top: 1045, width: 140, height: 520, opacity: mix(0.5, 0.2, p), filter: 'blur(26px)',
      background: 'linear-gradient(to bottom, rgba(255,244,214,0.9), rgba(255,244,214,0))'}} />
  </>);
};

// 10. the air itself freezes: the blue rim sinks onto the ice as fine white dust
const Taiki: React.FC<P> = ({t, T, maps}) => {
  const rnd = random(7), cx = 540, cy = 1690, R = 940, end = T - TAIL, gone = ease(seg(t, 0.3, end - 0.1));
  const up = -Math.PI / 2, wide = 0.66;                          // the part of the edge that is in the frame
  const dust = Array.from({length: 230}, () => ({a: up + (rnd() * 2 - 1) * wide, far: 1.012 + rnd() * 0.075, at: rnd() * (end - 1.2), size: 2.5 + rnd() * 4.5}));
  return (<>
    <Stars bright={1.3} />
    <Earth maps={maps} cx={cx} cy={cy} R={R} look={{...ICE, lon: turn(t, 118), ice: 1.12, fill: 0.8, atmo: 2.6 * (1 - gone), haze: 0.7}} />
    <svg width={W} height={H} style={{position: 'absolute'}}>
      <defs><filter id="fine"><feGaussianBlur stdDeviation="1.2" /></filter></defs>
      <g filter="url(#fine)">
        {dust.map((d, i) => {
          const p = seg(t, d.at, d.at + 1.15), rr = R * mix(d.far, 0.997, p * p);
          return <circle key={i} cx={cx + rr * Math.cos(d.a)} cy={cy + rr * Math.sin(d.a)} r={d.size} fill="#eaf4ff" opacity={Math.sin(Math.PI * p) * 0.95} />;
        })}
      </g>
    </svg>
    <div style={{position: 'absolute', left: 0, width: W, top: 790, height: H - 790, background: 'linear-gradient(to bottom, rgba(2,4,10,0), rgba(2,4,10,0.2) 14%, rgba(2,4,10,0.52) 34%, rgba(2,4,10,0.8) 68%, rgba(2,4,10,0.88))'}} />
  </>);
};

// 11. nitrogen and oxygen fall as snow on the frozen ground
const Yuki: React.FC<P> = ({t}) => {
  const rnd = random(11), top = 1010;
  const flakes = Array.from({length: 300}, () => ({x: rnd() * W, y0: rnd(), v: 150 + rnd() * 330, size: 2.2 + rnd() * 5, sway: rnd() * 6.28, land: top + 10 + rnd() * 330}));
  return (<>
    <Stars bright={0.6} />
    <Ground top={top} light={mix(0.9, 1.15, ease(t / 2.5))} />
    <svg width={W} height={H} style={{position: 'absolute'}}>
      <defs><filter id="soft"><feGaussianBlur stdDeviation="1.6" /></filter></defs>
      <g filter="url(#soft)">
        {flakes.map((f, i) => {
          const span = f.land + 80, y = ((f.y0 * span + f.v * (t + 3)) % span) - 80;
          return <ellipse key={i} cx={f.x + Math.sin(f.sway + t * 1.3) * 9} cy={y} rx={f.size} ry={f.size * (1.3 + f.v / 260)} fill={i % 3 ? '#f2f8ff' : '#bfe0ff'}
            opacity={0.95 * clamp((f.land - y) / 50) * clamp((y + 80) / 200)} />;
        })}
      </g>
    </svg>
  </>);
};

// 12. a ball of ice without air
const Koori: React.FC<P> = ({t, T, maps}) => {
  const back = 1 - Math.pow(1 - seg(t, 0, T - TAIL), 2.6);
  return (<>
    <Stars bright={1.3} scale={mix(1.16, 1, back)} />
    <Earth maps={maps} cx={mix(430, 540, back)} cy={mix(1010, 800, back)} R={mix(640, 236, back)} look={{...ICE, lon: 122 - t * 9}} />
  </>);
};

// 13. the frozen Earth cut open: under the ice and the sea its centre is still hot
const Naka: React.FC<P> = ({t, T, maps}) => {
  const cx = 540, cy = 800, R = 292, a0 = -28 * Math.PI / 180, a1 = 78 * Math.PI / 180, open = ease(seg(t, 0.1, 0.9));
  const b = mix(a0, a1, open);
  const wedge = `M ${cx} ${cy} L ${cx + R * Math.cos(a0)} ${cy + R * Math.sin(a0)} A ${R} ${R} 0 0 1 ${cx + R * Math.cos(b)} ${cy + R * Math.sin(b)} Z`;
  const beat = 0.5 + 0.5 * Math.sin(t * 5.2);
  return (<>
    <Stars bright={1.2} />
    <Earth maps={maps} cx={cx} cy={cy} R={R} look={{...ICE, lon: turn(t, 108)}} />
    <svg width={W} height={H} style={{position: 'absolute'}}>
      <defs>
        <radialGradient id="in" cx={cx} cy={cy} r={R} gradientUnits="userSpaceOnUse">
          <stop offset="0" stopColor="#fffbe0" /><stop offset="0.16" stopColor="#ffd866" /><stop offset="0.34" stopColor="#ff9a2e" />
          <stop offset="0.52" stopColor="#e8501a" /><stop offset="0.56" stopColor="#8a2a14" /><stop offset="0.9" stopColor="#4a160f" />
          <stop offset="0.935" stopColor="#3a120e" /><stop offset="0.94" stopColor="#0a2f6e" /><stop offset="0.972" stopColor="#0d3f8f" />
          <stop offset="0.975" stopColor="#eaf4ff" /><stop offset="1" stopColor="#ffffff" />
        </radialGradient>
        <clipPath id="cut"><path d={wedge} /></clipPath>
        <filter id="hot"><feGaussianBlur stdDeviation="18" /></filter>
      </defs>
      <g clipPath="url(#cut)" opacity={open > 0 ? 1 : 0}>
        <circle cx={cx} cy={cy} r={R} fill="url(#in)" />
        <circle cx={cx} cy={cy} r={R * mix(0.3, 0.42, beat)} fill="#fff1b0" opacity={mix(0.35, 0.7, beat)} filter="url(#hot)" />
        {[0, 1, 2].map((i) => {
          const p = ((t * 0.55 + i / 3) % 1);
          return <circle key={i} cx={cx} cy={cy} r={R * mix(0.3, 0.93, p)} fill="none" stroke="#ffcf7a" strokeWidth={5} opacity={0.55 * Math.sin(Math.PI * p)} />;
        })}
      </g>
      <path d={wedge} fill="none" stroke="rgba(255,255,255,0.75)" strokeWidth={3} opacity={open} />
    </svg>
    <div style={{position: 'absolute', left: cx - 40, top: cy - 30, width: R * 1.3, height: R * 1.3, borderRadius: '50%', opacity: 0.22 * open * mix(0.7, 1, beat), filter: 'blur(60px)', background: '#ff8a2a'}} />
  </>);
};

// 14. under the ice and the black sea: heat from the centre of the Earth rises through a vent on the sea floor
const Netsu: React.FC<P> = ({t}) => {
  const rnd = random(23), iceTop = 468, iceFoot = 600, floor = 1090, vx = 540, vent = 235;
  const smoke = Array.from({length: 90}, () => ({at: rnd() * 2.2, dx: (rnd() - 0.5), v: 130 + rnd() * 150, size: 12 + rnd() * 30}));
  const life = Array.from({length: 70}, () => ({a: rnd() * 6.28, d: 70 + rnd() * 300, y: rnd(), ph: rnd() * 6.28, size: 2 + rnd() * 3}));
  const beat = 0.5 + 0.5 * Math.sin(t * 4.4);
  return (<>
    <Stars bright={1.1} />
    <div style={{position: 'absolute', left: 0, width: W, top: iceTop, height: H - iceTop, background: `linear-gradient(to bottom, #f3f9ff 0px, #cfe4f7 50px, #86b2da ${iceFoot - iceTop - 8}px, #0a2750 ${iceFoot - iceTop + 14}px, #051329 ${iceFoot - iceTop + 170}px, #01040b ${floor - iceTop - 60}px, #01040b 100%)`}} />
    <svg width={W} height={H} style={{position: 'absolute'}}>
      <defs>
        <radialGradient id="heat" cx={vx} cy={floor + 1700} r={1800} gradientUnits="userSpaceOnUse">
          <stop offset="0" stopColor="#ffe9a0" /><stop offset="0.36" stopColor="#ff7a22" /><stop offset="0.6" stopColor="#8a240e" /><stop offset="0.84" stopColor="#2b0d08" /><stop offset="1" stopColor="#140706" />
        </radialGradient>
        <linearGradient id="pipe" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stopColor="#3a1c12" /><stop offset="1" stopColor="#170a07" /></linearGradient>
        <filter id="puff"><feGaussianBlur stdDeviation="10" /></filter>
        <filter id="warm"><feGaussianBlur stdDeviation="50" /></filter>
      </defs>
      {[150, 330, 610, 770, 960].map((x, i) => <line key={i} x1={x} y1={iceTop + 6} x2={x + (i % 2 ? 34 : -28)} y2={iceFoot - 12} stroke="rgba(120,160,200,0.6)" strokeWidth={3} />)}
      <ellipse cx={vx} cy={floor - vent + 40} rx={mix(240, 280, beat)} ry={200} fill="#ff6a1a" opacity={mix(0.20, 0.32, beat)} filter="url(#warm)" />
      <g filter="url(#puff)">
        {smoke.map((s, i) => {
          const p = ((t + 3 - s.at) % 2.2) / 2.2, y = floor - vent - 8 - p * s.v * 1.5;
          return <circle key={i} cx={vx + s.dx * (26 + p * 210)} cy={y} r={s.size * (0.55 + p)} fill={p < 0.18 ? '#7a3f1e' : '#14171d'} opacity={0.9 * (1 - p)} />;
        })}
      </g>
      <path d={`M 0 ${floor} Q 250 ${floor - 30} ${vx - 150} ${floor - 4} L ${W} ${floor + 4} L ${W} ${H} L 0 ${H} Z`} fill="url(#heat)" />
      <path d={`M ${vx - 96} ${floor + 6} L ${vx - 40} ${floor - vent} L ${vx + 36} ${floor - vent - 10} L ${vx + 104} ${floor + 6} Z`} fill="url(#pipe)" />
      <path d={`M ${vx + 150} ${floor + 6} L ${vx + 186} ${floor - 110} L ${vx + 226} ${floor - 104} L ${vx + 270} ${floor + 6} Z`} fill="url(#pipe)" />
      <path d={`M ${vx - 36} ${floor - vent + 4} L ${vx + 32} ${floor - vent - 6} L ${vx + 22} ${floor - vent + 46} L ${vx - 24} ${floor - vent + 50} Z`} fill="#ffb347" opacity={mix(0.6, 0.95, beat)} />
      {life.map((m, i) => {
        const x = vx + Math.cos(m.a) * m.d + Math.sin(t * 1.1 + m.ph) * 8, y = floor - 30 - m.y * 300 + Math.cos(t * 0.9 + m.ph) * 8;
        return <circle key={i} cx={x} cy={y} r={m.size} fill="#b9ffd9" opacity={0.3 + 0.6 * (0.5 + 0.5 * Math.sin(t * 3 + m.ph))} />;
      })}
    </svg>
  </>);
};

// 15. the frozen Earth, alone, drifting on
const Samayou: React.FC<P> = ({t, T, maps}) => {
  const p = t / T;
  return (<>
    <Stars bright={1.3} dx={-p * 90} scale={1.2} />
    <Earth maps={maps} cx={mix(330, 690, p)} cy={mix(930, 730, p)} R={mix(168, 96, ease(p))} look={{...ICE, lon: turn(t, 104)}} />
  </>);
};

// 16. … for ever, through the dark galaxy (public/ginga.jpg: a real photograph of the Milky Way)
const Ginga: React.FC<P & {photo: boolean}> = ({t, T, maps, photo}) => {
  const p = t / T;
  return (<>
    {photo
      ? <Img src={staticFile('ginga.jpg')} style={{position: 'absolute', width: W, height: H, objectFit: 'cover', transform: `scale(${mix(1.16, 1.04, p)})`, filter: 'brightness(0.74) contrast(1.08)'}} />
      : <Stars bright={1.3} scale={mix(1.16, 1.04, p)} />}
    <Earth maps={maps} cx={mix(450, 660, p)} cy={mix(860, 740, p)} R={mix(30, 12, ease(p))} look={{...ICE, lon: 100, fill: 1.0}} />
    <AbsoluteFill style={{backgroundColor: '#000', opacity: ease(seg(t, T - TAIL - 1.0, T - TAIL - 0.12))}} />
  </>);
};

export type TaiyoProps = {shot: string; seconds: number; photo?: boolean};
export const Taiyo: React.FC<TaiyoProps> = ({shot, photo = false}) => {
  const frame = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  const [maps, setMaps] = useState<Maps | null>(null);
  const [handle] = useState(() => delayRender('the maps of the Earth'));
  useEffect(() => { loadMaps().then((m) => { setMaps(m); continueRender(handle); }); }, [handle]);
  const p: P | null = maps && {t: frame / fps, T: durationInFrames / fps, maps};
  return (
    <AbsoluteFill style={{backgroundColor: '#000'}}>
      <style>{`@font-face{font-family:Mincho;font-weight:800;src:url(${staticFile('mincho.ttf')})}`}</style>
      {p && (
        shot === 'hajime' ? <Hajime {...p} /> : shot === 'tobidasu' ? <Tobidasu {...p} /> : shot === 'hikari' ? <Hikari {...p} />
        : shot === 'kieru' ? <Kieru {...p} /> : shot === 'countdown' ? <Countdown {...p} />
        : shot === 'kooru1' ? <Kooru {...p} step={1} /> : shot === 'kooru2' ? <Kooru {...p} step={2} /> : shot === 'kooru3' ? <Kooru {...p} step={3} />
        : shot === 'ten' ? <Ten {...p} /> : shot === 'taiki' ? <Taiki {...p} /> : shot === 'yuki' ? <Yuki {...p} /> : shot === 'koori' ? <Koori {...p} />
        : shot === 'naka' ? <Naka {...p} /> : shot === 'netsu' ? <Netsu {...p} /> : shot === 'samayou' ? <Samayou {...p} /> : <Ginga {...p} photo={photo} />
      )}
    </AbsoluteFill>
  );
};
