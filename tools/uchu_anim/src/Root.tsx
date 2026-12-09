import React from 'react';
import {Composition} from 'remotion';
import {Kidou} from './Kidou';

// Every animation is 1080 x 1920 at 30 frames a second, as the videos are, and lasts at most 5 seconds
// (owner: every picture at most 5 seconds on screen).
export const Root: React.FC = () => (
  <>
    <Composition id="kidou" component={Kidou} durationInFrames={135} fps={30} width={1080} height={1920} />
  </>
);
