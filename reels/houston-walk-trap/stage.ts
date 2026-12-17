// Frame-driven character & prop choreography for 'Why the Airport Made Passengers Walk 6x Farther'
import {shotAt, W, cl} from '../../engine/core/clock';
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
      const wx1 = -11.5 + t * 6.5;
      const wx2 = -13.0 + t * 6.5;
      const c1 = Math.max(8, W('hook', 'छह'));
      const c2 = Math.max(c1 + 6, W('hook', 'पैदल'));
      P.push({
        who: 'boss',
        p: [0.6, 0, 4.7],
        ...seq(lf, [[0, 'present', 'proud'], [c1, 'point', 'smirk'], [c2, 'present', 'grin']]),
        gaze: 'cam',
      });
      P.push({who: 'youngman', p: [wx1, 0, 4.4], act: 'tiredWalk', expr: 'tired', pace: 1.35, dir: 1, view: 'side'});
      P.push({who: 'woman', p: [wx2, 0, 5.5], act: 'tiredWalk', expr: 'worried', pace: 1.3, dir: 1, view: 'side'});
      P.push({who: 'grandma', p: [-4.0, 0, 4.9], sit: true, act: 'idle', expr: 'tired', gaze: 'cam'});
      break;
    }

    case 'claims': {
      const c1 = Math.max(10, W('claims', 'आठ'));
      const c2 = Math.max(c1 + 6, W('claims', 'शिकायतों'));
      P.push({who: 'grandma', p: [-4.0, 0, 4.9], sit: true, act: 'slump', expr: 'tired', gaze: [3.0, 1.0, 1.2]});
      P.push({
        who: 'man',
        p: [-5.6, 0, 4.7],
        ...seq(lf, [[0, 'cross', 'angry'], [c1, 'point', 'angry']]),
        pointUp: true,
        gaze: [3.0, 2.45, -3.86],
      });
      P.push({
        who: 'boss',
        p: [0.5, 0, 4.7],
        ...seq(lf, [[0, 'think', 'worried'], [c2, 'lookSide', 'worried']]),
        gaze: [6.5, 1.95, -3.86],
      });
      P.push({who: 'youngwoman', p: [2.4, 0, 4.6], act: 'idle', expr: 'smirk', gaze: [0.5, 1.2, 4.7]});
      P.push({who: 'shopper2', p: [4.2, 0, 4.8], act: 'slump', expr: 'angry', gaze: [6.5, 1.95, -3.86]});
      break;
    }

    case 'mock': {
      const m1 = Math.max(14, W('mock', 'थके'));
      const m2 = Math.max(m1 + 8, W('mock', 'इंतज़ार'));
      P.push({who: 'grandma', p: [-4.0, 0, 4.9], sit: true, act: 'idle', expr: 'tired'});
      P.push({who: 'boss', p: [0.5, 0, 4.7], act: 'idle', expr: 'worried', gaze: [2.4, 1.2, 4.6]});
      P.push({
        who: 'youngwoman',
        p: [2.4, 0, 4.6],
        ...seq(lf, [[0, 'idle', 'smirk'], [4, 'talk', 'smug'], [m1, 'shrug', 'smirk'], [m2, 'talk', 'smug']]),
        talk: lf >= m1 - 4,
        gaze: [0.5, 1.2, 4.7],
      });
      P.push({who: 'man', p: [-5.6, 0, 4.7], act: 'cross', expr: 'angry', gaze: [3.0, 2.45, -3.86]});
      P.push({who: 'shopper2', p: [4.2, 0, 4.8], act: 'tired', expr: 'angry', gaze: [2.4, 1.2, 4.6]});
      break;
    }

    case 'double': {
      const hx1 = -1.6 + Math.sin(lf * 0.14) * 1.1;
      const hx2 = 5.4 - Math.sin(lf * 0.14) * 1.1;
      P.push({who: 'man', p: [hx1, 0, 3.4], act: 'walk', expr: 'worried', pace: 1.75, view: 'side', dir: Math.cos(lf * 0.14) >= 0 ? 1 : -1});
      P.push({who: 'cop', p: [hx2, 0, 3.4], act: 'walk', expr: 'worried', pace: 1.75, view: 'side', dir: Math.cos(lf * 0.14) <= 0 ? 1 : -1});
      P.push({who: 'grandma', p: [-4.0, 0, 4.9], sit: true, act: 'idle', expr: 'tired'});
      P.push({
        who: 'boss',
        p: [0.5, 0, 4.7],
        ...seq(lf, [[0, 'think', 'worried'], [Math.max(16, W('double', 'स्क्रीन')), 'lookSide', 'sad']]),
        gaze: [6.5, 1.95, -3.86],
      });
      P.push({who: 'youngwoman', p: [2.4, 0, 4.6], act: 'cross', expr: 'smug', gaze: [6.5, 1.95, -3.86]});
      P.push({who: 'shopper2', p: [4.2, 0, 4.8], act: 'slump', expr: 'angry', gaze: [6.5, 1.95, -3.86]});
      break;
    }

    case 'ask': {
      P.push({who: 'grandma', p: [-4.0, 0, 4.9], sit: true, act: 'idle', expr: 'tired'});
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
      const sw = Math.max(8, W('shift', 'अराइवल'));
      const gw = Math.max(sw + 8, W('shift', 'छह'));
      P.push({who: 'grandma', p: [-4.0, 0, 4.9], sit: true, act: 'idle', expr: 'surprised'});
      P.push({
        who: 'boss',
        p: [0.6, 0, 4.7],
        ...seq(lf, [[0, 'eureka', 'grin'], [sw, 'point', 'proud'], [gw, 'present', 'grin']]),
        pointUp: true,
        gaze: [-0.6, 1.95, -3.86],
      });
      P.push({
        who: 'youngwoman',
        p: [2.6, 0, 4.6],
        ...seq(lf, [[0, 'idle', 'smirk'], [sw, 'lookSide', 'surprised'], [gw, 'shrug', 'shock']]),
        gaze: [-0.6, 1.95, -3.86],
      });
      break;
    }

    case 'walk': {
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
      const y1 = Math.max(10, W('yousee', 'दस'));
      const y2 = Math.max(y1 + 8, W('yousee', 'टाइम'));
      P.push({who: 'grandma', p: [-4.0, 0, 4.9], sit: true, act: 'cheer', expr: 'happy'});
      P.push({
        who: 'boss',
        p: [0.6, 0, 4.7],
        ...seq(lf, [[0, 'present', 'happy'], [y1, 'point', 'proud'], [y2, 'present', 'grin']]),
        pointUp: true,
        gaze: 'cam',
      });
      P.push({who: 'youngwoman', p: [2.6, 0, 4.6], act: 'idle', expr: 'happy', gaze: [0.6, 1.2, 4.7]});
      P.push({who: 'youngman', p: [-1.1, 0, 4.4], act: 'idle', expr: 'grin', gaze: [3.0, 0.8, 1.2]});
      break;
    }

    case 'sting':
    default: {
      const iw = Math.max(8, W('sting', 'इंतज़ार'));
      P.push({who: 'grandma', p: [-4.0, 0, 4.9], sit: true, act: 'idle', expr: 'happy'});
      P.push({who: 'youngman', p: [-1.1, 0, 4.4], act: 'cheer', expr: 'grin', gaze: [3.0, 0.8, 1.2]});
      P.push({
        who: 'boss',
        p: [0.6, 0, 4.7],
        ...seq(lf, [[0, 'proud', 'proud'], [iw, 'wink', 'grin']]),
        gaze: 'cam',
      });
      P.push({who: 'youngwoman', p: [2.6, 0, 4.6], act: 'cheer', expr: 'grin', gaze: 'cam'});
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
