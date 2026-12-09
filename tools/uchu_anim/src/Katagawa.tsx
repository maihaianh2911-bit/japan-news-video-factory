import React from 'react';
import {AbsoluteFill, Easing, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {Disc, Sky} from './common';

// "katagawa" (one side): the planet always shows the same face to its star (on the left, just off the frame). That
// side heats up, glowing and boiling, while the other side stays black: the day side at about 1000 degrees and the
// eternal night. The planet stands between y 560 and 1160, clear of the label (y about 320) and the captions (1290).
const P = {x: 600, y: 860, r: 300};
const STAR = {x: -330, y: 860, r: 460};

export const Katagawa: React.FC = () => {
  const frame = useCurrentFrame();
  const {durationInFrames: last} = useVideoConfig();
  const heat = interpolate(frame, [4, last * 0.7], [0.08, 1], {
    extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.quad)});
  const push = interpolate(frame, [0, last], [1, 1.07]);
  const boil = frame * 1.6;
  return (
    <AbsoluteFill style={{backgroundColor: '#03040a'}}>
      <Sky />
      <AbsoluteFill style={{transform: `scale(${push})`, transformOrigin: `${P.x - 120}px ${P.y}px`}}>
        {/* the star at the left edge, and its light across the sky */}
        <div style={{position: 'absolute', left: STAR.x - STAR.r * 2.2, top: STAR.y - STAR.r * 2.2,
          width: STAR.r * 4.4, height: STAR.r * 4.4, borderRadius: '50%',
          background: 'radial-gradient(circle, rgba(255,190,90,0.9) 0%, rgba(255,140,40,0.45) 24%, rgba(255,100,20,0.12) 42%, rgba(0,0,0,0) 62%)'}} />
        <div style={{position: 'absolute', left: STAR.x - STAR.r, top: STAR.y - STAR.r, width: STAR.r * 2,
          height: STAR.r * 2, borderRadius: '50%',
          background: 'radial-gradient(circle at 60% 50%, #fff6d8 0%, #ffd27a 40%, #ff9a2e 80%, #ff7a12 100%)',
          boxShadow: '0 0 60px 20px rgba(255,150,50,0.8)'}} />
        <Disc x={P.x} y={P.y} r={P.r} light={0.5} dark={0.97}>
          {/* the day side glowing with heat, boiling a little */}
          <svg width={P.r * 2} height={P.r * 2} style={{position: 'absolute', inset: 0, borderRadius: '50%',
            mixBlendMode: 'screen', opacity: heat}}>
            <defs>
              <radialGradient id="hot" cx="8%" cy="50%" r="70%">
                <stop offset="0%" stopColor="#fff1c4" />
                <stop offset="22%" stopColor="#ffb347" />
                <stop offset="50%" stopColor="#e8521c" />
                <stop offset="80%" stopColor="#5a1206" stopOpacity="0.4" />
                <stop offset="100%" stopColor="#000" stopOpacity="0" />
              </radialGradient>
              <filter id="boil" x="0" y="0" width="100%" height="100%">
                <feTurbulence type="fractalNoise" baseFrequency="0.018 0.03" numOctaves={3} seed={3} />
                <feColorMatrix type="matrix" values="0 0 0 0 1  0 0 0 0 0.55  0 0 0 0 0.15  0 0 0 0.9 -0.25" />
              </filter>
              <clipPath id="disc"><circle cx={P.r} cy={P.r} r={P.r} /></clipPath>
            </defs>
            <g clipPath="url(#disc)">
              <rect width={P.r * 2} height={P.r * 2} fill="url(#hot)" />
              <rect x={-P.r + (boil % P.r)} y={-P.r * 0.3} width={P.r * 4} height={P.r * 2.6} filter="url(#boil)"
                opacity={0.6} style={{mixBlendMode: 'overlay'}} />
            </g>
          </svg>
        </Disc>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
