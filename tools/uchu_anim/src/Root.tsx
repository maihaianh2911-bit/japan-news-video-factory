import React from 'react';
import {Composition} from 'remotion';
import {Ame} from './Ame';
import {Kaze} from './Kaze';
import {Katagawa} from './Katagawa';
import {Kidou} from './Kidou';

// Every animation is 1080 x 1920 at 30 frames a second, as the videos are, and lasts at most 5 seconds (owner: every
// picture at most 5 seconds on screen): its length is given as {"seconds": …} (render.sh --props), 4.5 by default.
type Props = {seconds: number};
const length = ({props}: {props: Props}) => ({durationInFrames: Math.round(Math.min(5, props.seconds) * 30)});
const common = {fps: 30, width: 1080, height: 1920, durationInFrames: 135, defaultProps: {seconds: 4.5},
  calculateMetadata: length} as const;

export const Root: React.FC = () => (
  <>
    {/* the orbit: the camera draws back from the planet to its star (trial of 9/12/2026) */}
    <Composition id="kidou" component={Kidou} {...common} />
    {/* one side always to the star: the day side glows with heat, the other stays black */}
    <Composition id="katagawa" component={Katagawa} {...common} />
    {/* wind streaks racing across the planet from the day side to the night side */}
    <Composition id="kaze" component={Kaze} {...common} />
    {/* molten glass driving sideways through a blue sky */}
    <Composition id="ame" component={Ame} {...common} />
  </>
);
