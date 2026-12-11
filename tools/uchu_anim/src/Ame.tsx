import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame} from 'remotion';
import {random} from './common';

// "ame" (rain): inside the planet's blue sky, molten glass drives sideways in the wind, glinting: near drops large and
// fast, far ones small and slow, a few big shards flying past the camera, the clouds torn along. No planet here: the
// camera is in the storm.
const W = 1080;
const H = 1920;
const rnd = random(29);
const DROPS = Array.from({length: 340}, () => {
  const z = 0.3 + rnd() * 0.7;                       // 1: nearest
  return {z, x: rnd() * (W + 900), y: rnd() * H, len: (70 + rnd() * 170) * z, width: (2 + rnd() * 6) * z,
    speed: (1900 + rnd() * 1700) * z, glint: rnd() * Math.PI * 2, warm: rnd() < 0.3};
});
const SHARDS = Array.from({length: 12}, () => ({x: rnd() * (W + 1400), y: 250 + rnd() * (H - 500),
  size: 30 + rnd() * 50, speed: 3600 + rnd() * 1800, spin: (rnd() - 0.5) * 30,
  points: Array.from({length: 4}, (_, k) => [Math.cos(k * 1.7 + rnd()) * (0.4 + rnd()), Math.sin(k * 1.7 + rnd()) * (0.4 + rnd())])}));
const DIP = 0.22;   // the drops fall a little as they fly: about 12 degrees under the horizontal

export const Ame: React.FC = () => {
  const frame = useCurrentFrame();
  const t = frame / 30;
  const shake = Math.sin(frame * 1.7) * 3;
  const angle = (Math.atan(DIP) * 180) / Math.PI;
  return (
    <AbsoluteFill style={{background: 'linear-gradient(to bottom, #020616 0%, #08204d 28%, #164489 52%, #123a78 72%, #040c22 100%)'}}>
      {/* the clouds of the storm, torn along to the right */}
      <svg width={W} height={H} style={{position: 'absolute', inset: 0}}>
        <defs>
          <filter id="cloud" x="0" y="0" width="100%" height="100%">
            <feTurbulence type="fractalNoise" baseFrequency="0.0016 0.011" numOctaves={4} seed={5} />
            <feColorMatrix type="matrix" values="0 0 0 0 0.62  0 0 0 0 0.78  0 0 0 0 1  0 0 0 1.3 -0.55" />
          </filter>
        </defs>
        <rect x={-W * 2 + ((t * 900) % (W * 2))} y={0} width={W * 4} height={H} filter="url(#cloud)" opacity={0.55} />
      </svg>
      {/* the hot light of the day side on the left */}
      <div style={{position: 'absolute', left: -560, top: 260, width: 1200, height: 1400, borderRadius: '50%',
        background: 'radial-gradient(circle, rgba(255,140,60,0.4), rgba(255,90,30,0.1) 45%, rgba(0,0,0,0) 70%)'}} />
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: shake}}>
        <defs>
          <linearGradient id="tail" x1="0" x2="1" y1="0" y2="0">
            <stop offset="0%" stopColor="#bfe6ff" stopOpacity="0" />
            <stop offset="70%" stopColor="#dff4ff" stopOpacity="0.8" />
            <stop offset="100%" stopColor="#ffffff" stopOpacity="1" />
          </linearGradient>
          <linearGradient id="tailWarm" x1="0" x2="1" y1="0" y2="0">
            <stop offset="0%" stopColor="#ffb070" stopOpacity="0" />
            <stop offset="70%" stopColor="#ffd3a0" stopOpacity="0.85" />
            <stop offset="100%" stopColor="#fff4e0" stopOpacity="1" />
          </linearGradient>
          <linearGradient id="glass" x1="0" x2="1" y1="0" y2="1">
            <stop offset="0%" stopColor="#ffffff" stopOpacity="0.95" />
            <stop offset="55%" stopColor="#a9dcff" stopOpacity="0.55" />
            <stop offset="100%" stopColor="#5aa0ff" stopOpacity="0.25" />
          </linearGradient>
          <filter id="soft"><feGaussianBlur stdDeviation="0.7" /></filter>
          <filter id="far"><feGaussianBlur stdDeviation="2" /></filter>
          <filter id="fast"><feGaussianBlur stdDeviation="9 1.5" /></filter>
          <filter id="glow"><feGaussianBlur stdDeviation="3" result="b" /><feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge></filter>
        </defs>
        {DROPS.map((d, i) => {
          const x = ((d.x + t * d.speed) % (W + 900)) - 450;
          const y = (d.y + x * DIP + H) % H;
          const glint = 0.6 + 0.4 * Math.sin(d.glint + frame * 0.9);
          return (
            <g key={i} transform={`translate(${x} ${y}) rotate(${angle})`} opacity={(0.4 + 0.6 * d.z) * glint}
              filter={d.z < 0.5 ? 'url(#far)' : d.z > 0.85 ? 'url(#glow)' : 'url(#soft)'}>
              <rect x={-d.len} y={-d.width / 2} width={d.len} height={d.width} rx={d.width / 2}
                fill={d.warm ? 'url(#tailWarm)' : 'url(#tail)'} />
              <circle cx={0} cy={0} r={d.width * 0.95} fill={d.warm ? '#fff1dc' : '#ffffff'} />
            </g>
          );
        })}
        {SHARDS.map((s, i) => {
          const x = ((s.x + t * s.speed) % (W + 1400)) - 700;
          const y = s.y + x * DIP;
          const pts = s.points.map(([px, py]) => `${(px * s.size).toFixed(1)},${(py * s.size).toFixed(1)}`).join(' ');
          return (
            <g key={`s${i}`} transform={`translate(${x} ${y}) rotate(${angle + s.spin * t * 6})`} filter="url(#fast)" opacity={0.85}>
              <polygon points={pts} fill="url(#glass)" stroke="#ffffff" strokeWidth={2} />
            </g>
          );
        })}
      </svg>
      <div style={{position: 'absolute', inset: 0, opacity: interpolate(frame, [0, 6], [1, 0], {extrapolateRight: 'clamp'}),
        backgroundColor: '#000'}} />
    </AbsoluteFill>
  );
};
