import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {Disc, Sky, random} from './common';

// "kaze" (wind): streaks race across the planet from its hot day side (left) to its night side (right) and fly off
// its edge: a wind of over 2 km a second. The planet stands between y 520 and 1200, clear of the label and captions.
const P = {x: 540, y: 860, r: 340};
const rnd = random(11);
const STREAKS = Array.from({length: 34}, () => {
  const lat = (rnd() * 2 - 1) * 0.92;              // sine of the latitude
  return {lat, len: 80 + rnd() * 220, gap: 180 + rnd() * 380, width: 2 + rnd() * 6,
    speed: 0.75 + rnd() * 0.6, phase: rnd() * 1000, alpha: 0.3 + rnd() * 0.55};
});

// a band of latitude seen on the disc: from the left limb to the right one, bowed a little (the planet is round),
// then on past the right limb as a wisp
const band = (lat: number) => {
  const half = P.r * Math.sqrt(1 - lat * lat);
  const y = P.y + P.r * lat;
  const bow = P.r * 0.2 * Math.sqrt(1 - lat * lat);
  return `M ${P.x - half - 30} ${y} Q ${P.x} ${y + bow} ${P.x + half} ${y} T ${P.x + half + 420} ${y - 18 * lat}`;
};

export const Kaze: React.FC = () => {
  const frame = useCurrentFrame();
  const {durationInFrames: last} = useVideoConfig();
  const rush = interpolate(frame, [0, last * 0.4], [0.55, 1], {extrapolateRight: 'clamp'});
  const push = interpolate(frame, [0, last], [1.02, 1.1]);
  const t = frame / 30;
  return (
    <AbsoluteFill style={{backgroundColor: '#03040a'}}>
      <Sky />
      <AbsoluteFill style={{transform: `scale(${push})`, transformOrigin: `${P.x}px ${P.y}px`}}>
        <Disc x={P.x} y={P.y} r={P.r} light={0.62} dark={0.82} />
        <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
          <defs>
            <linearGradient id="fade" x1="0" x2="1" y1="0" y2="0">
              <stop offset="0%" stopColor="#ffd9a8" />
              <stop offset="45%" stopColor="#ffffff" />
              <stop offset="100%" stopColor="#9fd0ff" />
            </linearGradient>
            <filter id="blur"><feGaussianBlur stdDeviation="2.2" /></filter>
          </defs>
          {STREAKS.map((s, i) => (
            <path key={i} d={band(s.lat)} fill="none" stroke="url(#fade)" strokeWidth={s.width} strokeLinecap="round"
              strokeDasharray={`${s.len} ${s.gap}`}
              strokeDashoffset={-(s.phase + t * 1500 * s.speed * rush)}
              opacity={s.alpha} filter="url(#blur)" />
          ))}
        </svg>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
