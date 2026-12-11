import React from 'react';
import {Img, staticFile} from 'remotion';

// What the animations of this folder share: the sky of the "uchu" frame (public/starfield.png, made by prep.py), the
// planet of the story cut out as a disc (public/planet.png), a little random generator that gives the same numbers on
// every render, and the easing of a value between two frames.
export const W = 1080;
export const H = 1920;

export const Sky: React.FC<{scale?: number}> = ({scale = 1}) => (
  <Img src={staticFile('starfield.png')}
    style={{position: 'absolute', width: W, height: H, transform: `scale(${scale})`, transformOrigin: '50% 45%'}} />
);

// the planet as a disc of radius r around (x, y), lit from the left (light 0: dark, 1: whole face lit); `dark` is how
// dark its night side becomes
export const Disc: React.FC<{x: number; y: number; r: number; light?: number; dark?: number; children?: React.ReactNode}> =
  ({x, y, r, light = 0.55, dark = 0.9, children}) => {
    const edge = light * 100;
    return (
      <div style={{position: 'absolute', left: x - r, top: y - r, width: r * 2, height: r * 2}}>
        <Img src={staticFile('planet.png')} style={{width: '100%', height: '100%', borderRadius: '50%'}} />
        {children}
        <div style={{
          position: 'absolute', inset: 0, borderRadius: '50%',
          background: `linear-gradient(to right, rgba(0,0,8,0) ${edge - 20}%, rgba(0,0,8,${dark}) ${edge + 18}%)`,
        }} />
        <div style={{position: 'absolute', inset: -2, borderRadius: '50%',
          boxShadow: `inset 7px 0 10px rgba(255,190,120,0.45), 0 0 ${r * 0.12}px rgba(120,170,255,0.35)`}} />
      </div>
    );
  };

export const random = (seed: number) => () => {
  seed |= 0; seed = (seed + 0x6d2b79f5) | 0;
  let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
  return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
};
