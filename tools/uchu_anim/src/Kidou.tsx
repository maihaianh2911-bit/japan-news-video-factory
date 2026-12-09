import React from 'react';
import {AbsoluteFill, Easing, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';

// "kidou" (orbit): the camera starts close on the planet (public/planet.png) and draws back until its orange star
// and its orbit are seen; the planet runs round the star very close to it and passes in front of it (a transit, the
// way HD 189733b was found). Everything happens between y 450 and 1200: the label of the "uchu" frame stands above
// (y about 320) and the captions below (y about 1290).
const STAR = {x: 540, y: 860, r: 120};
const ORBIT = {a: 330, tilt: 0.29};   // the orbit seen a little from above: a flat ellipse
const PLANET_R = 62;
const SCREEN = {x: 540, y: 860};      // where the camera's middle falls on the screen

const rad = (degrees: number) => (degrees * Math.PI) / 180;

const place = (theta: number) => ({
  x: STAR.x + ORBIT.a * Math.cos(theta),
  y: STAR.y + ORBIT.a * ORBIT.tilt * Math.sin(theta),
  front: Math.sin(theta) > 0,          // the lower half of the ellipse is the half nearer to us
  depth: 1 + 0.12 * Math.sin(theta),   // a little larger when nearer
});

const arc = (from: number, to: number) => {
  const points: string[] = [];
  for (let i = 0; i <= 90; i++) {
    const p = place(from + ((to - from) * i) / 90);
    points.push(`${p.x.toFixed(1)},${p.y.toFixed(1)}`);
  }
  return points.join(' ');
};

const Orbit: React.FC<{half: 'back' | 'front'; shown: number}> = ({half, shown}) => (
  <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>
    <polyline
      points={half === 'back' ? arc(Math.PI, 2 * Math.PI) : arc(0, Math.PI)}
      fill="none"
      stroke="rgba(190,215,255,0.55)"
      strokeWidth={2.2}
      strokeDasharray="10 9"
      opacity={shown}
    />
  </svg>
);

const Star: React.FC<{frame: number; near: number}> = ({frame, near}) => {
  const {x, y, r} = STAR;
  const breathe = 1 + 0.025 * Math.sin(frame / 9);
  return (
    <>
      {/* the light around the star */}
      <div
        style={{
          position: 'absolute', left: x - r * 4, top: y - r * 4, width: r * 8, height: r * 8, borderRadius: '50%',
          background: 'radial-gradient(circle, rgba(255,170,70,0.55) 0%, rgba(255,120,30,0.22) 28%, rgba(255,90,20,0.07) 55%, rgba(0,0,0,0) 72%)',
          transform: `scale(${breathe})`,
          opacity: 0.3 + 0.7 * near,   // close on the planet the light would tint the whole sky
        }}
      />
      {/* soft rays turning slowly */}
      <div
        style={{
          position: 'absolute', left: x - r * 2.6, top: y - r * 2.6, width: r * 5.2, height: r * 5.2, borderRadius: '50%',
          background: 'repeating-conic-gradient(from 0deg, rgba(255,200,120,0.16) 0deg 4deg, rgba(255,200,120,0) 4deg 17deg)',
          filter: 'blur(6px)',
          WebkitMaskImage: 'radial-gradient(circle, black 30%, transparent 70%)',
          transform: `rotate(${frame * 0.35}deg)`,
        }}
      />
      {/* the star itself: a glowing disc with a boiling surface */}
      <svg width={r * 2} height={r * 2} style={{position: 'absolute', left: x - r, top: y - r, overflow: 'visible'}}>
        <defs>
          <radialGradient id="surface" cx="50%" cy="50%" r="50%">
            <stop offset="0%" stopColor="#fff7dc" />
            <stop offset="45%" stopColor="#ffd27a" />
            <stop offset="85%" stopColor="#ff9a2e" />
            <stop offset="100%" stopColor="#ff7a12" />
          </radialGradient>
          <filter id="grain" x="0" y="0" width="100%" height="100%">
            <feTurbulence type="fractalNoise" baseFrequency="0.045" numOctaves={3} seed={7} result="noise">
              <animate attributeName="baseFrequency" dur="1s" values="0.045" />
            </feTurbulence>
            <feColorMatrix type="matrix" values="0 0 0 0 0.6  0 0 0 0 0.25  0 0 0 0 0  0 0 0 0.55 -0.1" />
          </filter>
          <clipPath id="round">
            <circle cx={r} cy={r} r={r} />
          </clipPath>
        </defs>
        <circle cx={r} cy={r} r={r} fill="url(#surface)" style={{filter: 'drop-shadow(0 0 18px rgba(255,160,60,0.9))'}} />
        <g clipPath="url(#round)">
          <rect x={-r + ((frame * 0.8) % r)} y={-r * 0.5} width={r * 4} height={r * 3} filter="url(#grain)" opacity={0.55}
            style={{mixBlendMode: 'multiply'}} />
        </g>
      </svg>
    </>
  );
};

const Planet: React.FC<{theta: number}> = ({theta}) => {
  const p = place(theta);
  const r = PLANET_R * p.depth;
  // how much of the face turned to us the star lights: all of it behind the star, nothing in front of it
  const lit = 0.22 + 0.78 * (1 - Math.sin(theta)) / 2;   // never quite dark: the planet stays blue
  const starOnLeft = Math.cos(theta) > 0;
  const edge = Math.max(0, Math.min(100, lit * 100));
  const towards = starOnLeft ? 'right' : 'left';   // the gradient runs from the lit side to the dark side
  return (
    <div style={{position: 'absolute', left: p.x - r, top: p.y - r, width: r * 2, height: r * 2}}>
      <Img src={staticFile('planet.png')} style={{width: '100%', height: '100%', borderRadius: '50%'}} />
      <div
        style={{
          position: 'absolute', inset: 0, borderRadius: '50%',
          background: `linear-gradient(to ${towards}, rgba(0,0,8,0) ${edge - 18}%, rgba(0,0,8,0.78) ${edge + 18}%)`,
        }}
      />
      {/* the thin bright rim on the side of the star */}
      <div
        style={{
          position: 'absolute', inset: -1, borderRadius: '50%',
          boxShadow: `inset ${starOnLeft ? 5 : -5}px 0 7px rgba(255,190,120,${0.35 + 0.4 * (1 - lit)})`,
        }}
      />
    </div>
  );
};

export const Kidou: React.FC = () => {
  const frame = useCurrentFrame();
  const {durationInFrames: last} = useVideoConfig();   // the whole orbit runs over the clip, however long it is
  const theta = rad(interpolate(frame, [0, last], [-30, 200]));
  const pulled = interpolate(frame, [3, 60], [0, 1], {
    extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.cubic),
  });
  const scale = Math.pow(7, 1 - pulled) * Math.pow(1.3, pulled) * interpolate(frame, [60, Math.max(61, last)], [1, 1.06], {
    extrapolateLeft: 'clamp', extrapolateRight: 'clamp',
  });
  const planet = place(theta);
  const centre = {x: planet.x + (STAR.x - planet.x) * pulled, y: planet.y + (STAR.y - planet.y) * pulled};
  const world = {
    transform: `translate(${SCREEN.x - centre.x * scale}px, ${SCREEN.y - centre.y * scale}px) scale(${scale})`,
    transformOrigin: '0 0',
  };
  const orbitShown = interpolate(frame, [30, 62], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const front = Math.sin(theta) > 0;
  return (
    <AbsoluteFill style={{backgroundColor: '#03040a'}}>
      <Img src={staticFile('starfield.png')}
        style={{width: 1080, height: 1920, transform: `scale(${1.04 - 0.04 * pulled})`, transformOrigin: '50% 45%'}} />
      <AbsoluteFill style={world}>
        <Orbit half="back" shown={orbitShown} />
        {!front && <Planet theta={theta} />}
        <Star frame={frame} near={pulled} />
        <Orbit half="front" shown={orbitShown} />
        {front && <Planet theta={theta} />}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
