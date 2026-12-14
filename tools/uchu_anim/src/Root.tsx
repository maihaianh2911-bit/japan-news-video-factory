import React from 'react';
import {Composition} from 'remotion';
import {Ame} from './Ame';
import {Kaze} from './Kaze';
import {Katagawa} from './Katagawa';
import {Kidou} from './Kidou';
import {Jiten, JitenProps} from './Jiten';
import {Mokusei, MokuseiProps} from './Mokusei';
import {Taiyo, TaiyoProps} from './Taiyo';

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
    {/* "what if the Earth lost the Sun" (trial of 11/12/2026): the Earth drawn as a lit sphere from NASA's maps
        (prep_earth.py), one clip a `shot`: --props='{"shot": "kieru", "seconds": 2.7}' */}
    <Composition id="taiyo" component={Taiyo} fps={30} width={1080} height={1920} durationInFrames={90}
      defaultProps={{shot: 'kieru', seconds: 3, photo: false} as TaiyoProps}
      calculateMetadata={({props}) => ({durationInFrames: Math.round(Math.min(5, props.seconds) * 30)})} />
    {/* "what if you jumped into Jupiter" (issue #207, 13/12/2026): Jupiter drawn from the Cassini map and an astronaut
        cut out of NASA's photograph (prep_jupiter.py), one clip a `shot`: --props='{"shot": "kumo", "seconds": 2.6}' */}
    <Composition id="mokusei" component={Mokusei} fps={30} width={1080} height={1920} durationInFrames={90}
      defaultProps={{shot: 'tobikomu', seconds: 3} as MokuseiProps}
      calculateMetadata={({props}) => ({durationInFrames: Math.round(Math.min(5, props.seconds) * 30)})} />
    {/* "what if the Earth stopped turning" (issue #216, 14/12/2026): the Earth of earth.ts seen from any latitude, its
        clouds sliding over a stopped ground and its sea settling into two polar oceans (world.ts, prep_jiten.py) */}
    <Composition id="jiten" component={Jiten} fps={30} width={1080} height={1920} durationInFrames={90}
      defaultProps={{shot: 'kaiten', seconds: 3} as JitenProps}
      calculateMetadata={({props}) => ({durationInFrames: Math.round(Math.min(5, props.seconds) * 30)})} />
  </>
);
