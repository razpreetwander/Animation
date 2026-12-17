// Frame-driven character & prop choreography for 'Why the Airport Made Passengers Walk 6x Farther'
import {shotAt, W, cl, type V3} from '../../engine/core/clock';
import {autoGaze} from '../../engine/core/staging';
import {PersonP, seq} from '../../engine/chars/rig';
import type {CarP, MeterP, Things} from '../../engine/kits/downtown/street';
import type {CartP} from '../../engine/kits/grocery/store';

export type Stage = {
  people: PersonP[];
  carts: CartP[];
  extra: string[];
  cars: CarP[];
  meters: MeterP[];
  things: Things;
  clock: number;
  nStoryCars: number;
  shot: string;
  lf: number;
  len: number;
  t: number;
};

export function stage(f: number): Stage {
  const s = shotAt(f);
  const {name, lf, len, t} = s;
  const P: PersonP[] = [];

  switch (name) {
    case 'hook': {
      // Travelers already trekking far across the long corridor while boss gestures proudly
      const wx1 = -11.5 + t * 6.5;
      const wx2 = -13.0 + t * 6.5;
      P.push({
        who: 'boss',
        p: [0.6, 0, 4.7],
        ...seq(lf, [[0, 'present', 'proud'], [Math.max(8, W('hook', 'छह')), 'point', 'smirk'], [Math.max(18, W('hook', 'पैदल')), 'present', 'grin']]),
        gaze: 'cam',
      });
      P.push({who: 'youngman', p: [wx1, 0, 4.4], act: 'tiredWalk', expr: 'tired', pace: 1.35, dir: 1, view: 'side'});
      P.push({who: 'woman', p: [wx2, 0, 5.5], act: 'tiredWalk', expr: 'worried', pace: 1.3, dir: 1, view: 'side'});
      P.push({who: 'grandma', p: [-2.2, 0, 5.0], sit: true, act: 'idle', expr: 'tired', gaze: 'cam'});
      break;
    }

    case 'claims': {
      // Impatient crowd stuck waiting 8 minutes at Claim 4 staring at empty belt & red complaints board
      P.push({who: 'grandma', p: [-2.2, 0, 5.0], sit: true, act: 'slump', expr: 'tired', gaze: [3.0, 1.0, 1.2]});
      P.push({
        who: 'man',
        p: [-3.9, 0, 4.7],
        ...seq(lf, [[0, 'cross', 'angry'], [Math.max(12, W('claims', 'आठ')), 'point', 'angry']]),
        pointUp: true,
        gaze: [3.0, 2.45, -3.86],
      });
      P.push({
        who: 'boss',
        p: [0.5, 0, 4.7],
        ...seq(lf, [[0, 'think', 'worried'], [Math.max(20, W('claims', 'शिकायतों')), 'lookSide', 'worried']]),
        gaze: [6.5, 1.95, -3.86],
      });
      P.push({who: 'youngwoman', p: [2.4, 0, 4.6], act: 'idle', expr: 'smirk', gaze: [0.5, 1.2, 4.7]});
      P.push({who: 'shopper2', p: [4.2, 0, 4.8], act: 'slump', expr: 'angry', gaze: [6.5, 1.95, -3.86]});
      break;
    }

    case 'mock': {
      // Operations manager mocks the boss in lively quoted Hindi dialogue
      P.push({who: 'grandma', p: [-2.2, 0, 5.0], sit: true, act: 'idle', expr: 'tired'});
      P.push({who: 'boss', p: [0.5, 0, 4.7], act: 'idle', expr: 'worried', gaze: [2.4, 1.2, 4.6]});
      P.push({
        who: 'youngwoman',
        p: [2.4, 0, 4.6],
        ...seq(lf, [[0, 'idle', 'smirk'], [4, 'talk', 'smug'], [Math.max(16, W('mock', 'थके')), 'shrug', 'smirk'], [Math.max(30, W('mock', 'इंतज़ार')), 'talk', 'smug']]),
        talk: lf >= W('mock', 'थके') - 4,
        gaze: [0.5, 1.2, 4.7],
      });
      P.push({who: 'man', p: [-3.9, 0, 4.7], act: 'cross', expr: 'angry', gaze: [3.0, 2.45, -3.86]});
      P.push({who: 'shopper2', p: [4.2, 0, 4.8], act: 'tired', expr: 'angry', gaze: [2.4, 1.2, 4.6]});
      break;
    }

    case 'double': {
      // Extra crew hustle fast across the middle aisle (z=3.4), yet complaints screen stays stuck high!
      const hx1 = -1.6 + Math.sin(lf * 0.14) * 1.1;
      const hx2 = 5.4 - Math.sin(lf * 0.14) * 1.1;
      P.push({who: 'man', p: [hx1, 0, 3.4], act: 'walk', expr: 'worried', pace: 1.75, view: 'side', dir: Math.cos(lf * 0.14) >= 0 ? 1 : -1});
      P.push({who: 'mechanic', p: [hx2, 0, 3.4], act: 'walk', expr: 'worried', pace: 1.75, view: 'side', dir: Math.cos(lf * 0.14) <= 0 ? 1 : -1});
      P.push({who: 'grandma', p: [-2.2, 0, 5.0], sit: true, act: 'idle', expr: 'tired'});
      P.push({
        who: 'boss',
        p: [0.5, 0, 4.7],
        ...seq(lf, [[0, 'think', 'worried'], [Math.max(18, W('double', 'स्क्रीन')), 'lookSide', 'sad']]),
        gaze: [6.5, 1.95, -3.86],
      });
      P.push({who: 'youngwoman', p: [2.4, 0, 4.6], act: 'cross', expr: 'smug', gaze: [6.5, 1.95, -3.86]});
      P.push({who: 'shopper2', p: [4.2, 0, 4.8], act: 'slump', expr: 'angry', gaze: [6.5, 1.95, -3.86]});
      break;
    }

    case 'ask': {
      // Viewer question beat: boss ponders deeply then eyes catch a bright idea spark!
      P.push({who: 'grandma', p: [-2.2, 0, 5.0], sit: true, act: 'idle', expr: 'tired'});
      P.push({
        who: 'boss',
        p: [0.5, 0, 4.7],
        ...seq(lf, [[0, 'think', 'worried'], [Math.max(10, W('ask', 'मशीन')), 'lookSide', 'surprised']]),
        gaze: [-0.6, 1.95, -3.86],
      });
      P.push({who: 'youngwoman', p: [2.4, 0, 4.6], act: 'shrug', expr: 'smirk', gaze: 'cam'});
      break;
    }

    case 'shift': {
      // Eureka moment: boss points excitedly at the terminal map shifting Gate 6x farther; youngwoman SHOCKED!
      const sw = W('shift', 'अराइवल');
      const gw = W('shift', 'छह');
      P.push({who: 'grandma', p: [-2.2, 0, 5.0], sit: true, act: 'idle', expr: 'surprised'});
      P.push({
        who: 'boss',
        p: [0.6, 0, 4.7],
        ...seq(lf, [[0, 'eureka', 'grin'], [sw, 'point', 'proud'], [gw, 'present', 'grin']]),
        pointUp: true,
        gaze: [-0.6, 1.95, -3.86],
      });
      P.push({
        who: 'youngwoman',
        p: [2.5, 0, 4.6],
        ...seq(lf, [[0, 'idle', 'smirk'], [sw, 'lookSide', 'surprised'], [gw, 'shrug', 'shock']]),
        gaze: [-0.6, 1.95, -3.86],
      });
      break;
    }

    case 'walk': {
      // Monday arrival: travelers walk briskly 6 minutes through sunlit shops toward Claim 4 carousel
      const prog = cl(t, 0, 1);
      const yx = -14.8 + prog * 14.0;
      const wx = -15.9 + prog * 14.0;
      const sx = -13.4 + prog * 14.0;
      const kx = -17.1 + prog * 13.8;
      P.push({who: 'shopper2', p: [sx, 0, 3.5], act: 'walk', expr: 'happy', pace: 1.45, dir: 1, view: 'side', gaze: [3.0, 0.8, 1.2]});
      P.push({who: 'youngman', p: [yx, 0, 4.4], act: 'walk', expr: 'happy', pace: 1.45, dir: 1, view: 'side', gaze: [-10.9, 1.8, -3.2]});
      P.push({who: 'kid', p: [kx, 0, 5.0], act: 'walk', expr: 'grin', pace: 1.65, dir: 1, view: 'side'});
      P.push({who: 'woman', p: [wx, 0, 5.7], act: 'walk', expr: 'happy', pace: 1.4, dir: 1, view: 'side'});
      P.push({who: 'boss', p: [4.3, 0, 4.8], act: 'proud', expr: 'grin', gaze: [0.6, 1.2, 4.4]});
      break;
    }

    case 'yousee': {
      // Psychological insight shot beside Waiting Psychology diagram + celebrating passengers
      P.push({who: 'grandma', p: [-2.2, 0, 5.0], sit: true, act: 'cheer', expr: 'happy'});
      P.push({
        who: 'boss',
        p: [0.6, 0, 4.7],
        ...seq(lf, [[0, 'present', 'happy'], [Math.max(12, W('yousee', 'दस')), 'point', 'proud'], [Math.max(24, W('yousee', 'टाइम')), 'present', 'grin']]),
        pointUp: true,
        gaze: 'cam',
      });
      P.push({who: 'youngwoman', p: [2.5, 0, 4.6], act: 'idle', expr: 'happy', gaze: [0.6, 1.2, 4.7]});
      P.push({who: 'youngman', p: [-0.8, 0, 4.4], act: 'idle', expr: 'grin', gaze: [3.0, 0.8, 1.2]});
      break;
    }

    case 'sting':
    default: {
      // Final punchline: clock still reads 8:00, complaints are 0%, everyone beams!
      const iw = W('sting', 'इंतज़ार');
      P.push({who: 'grandma', p: [-2.2, 0, 5.0], sit: true, act: 'idle', expr: 'happy'});
      P.push({who: 'youngman', p: [-0.8, 0, 4.4], act: 'cheer', expr: 'grin', gaze: [3.0, 0.8, 1.2]});
      P.push({
        who: 'boss',
        p: [0.6, 0, 4.7],
        ...seq(lf, [[0, 'proud', 'proud'], [iw, 'wink', 'grin']]),
        gaze: 'cam',
      });
      P.push({who: 'youngwoman', p: [2.5, 0, 4.6], act: 'cheer', expr: 'grin', gaze: 'cam'});
      break;
    }
  }

  autoGaze(P, []);
  return {
    people: P,
    carts: [],
    extra: name === 'walk' ? ['sunsweep'] : [],
    cars: [],
    meters: [],
    things: {},
    clock: 9 + f / 30 / 60,
    nStoryCars: 0,
    shot: name,
    lf,
    len,
    t,
  };
}
