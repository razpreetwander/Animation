// Continuous traveling camera takes, word-synced push-ins, safe elevation & non-occluding PROPS
import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {T} from '../../engine/core/clock';
import {SHOT_REAL as R} from './timeline';

export const PROPS: Props = {
  clock: [[3.0, 2.45, -3.72], [0.68, 0.68, 0.15]],
  complaints: [[6.5, 1.95, -3.72], [1.4, 0.86, 0.15]],
  map: [[-0.6, 1.95, -3.72], [1.4, 0.86, 0.15]],
  carousel: [[3.0, 0.92, 2.25], [2.2, 0.55, 0.45]],
  gate: [[-15.3, 1.55, -2.0], [1.35, 1.15, 0.55]],
  coffee: [[-10.9, 1.35, -2.4], [1.35, 0.9, 0.45]],
};

export const TAKES: Take[] = [
  {
    name: 'hook',
    why: 'Open inside concourse with boss presenting the 6x corridor walk behind weary passengers -> push onto boss MCU',
    keys: [
      K(R.hook, ['boss', 'youngman'], 'FS', 12, 6, 48, {push: 1.05}),
      K(T('hook', 'पैदल'), 'arms:boss', 'MCU', 14, 2, 38, {move: 'arc', dur: 0.7, push: 1.08}),
    ],
  },
  {
    name: 'claims',
    why: 'Crowd stuck at empty Claim 4 -> push to 8-min clock -> pan cleanly onto red complaints bar',
    keys: [
      K(R.claims, ['man', 'boss', 'shopper2'], 'FS', -10, 6, 48, {push: 1.04}),
      K(T('claims', 'आठ'), 'prop:clock', 'MS', 5, 3, 38, {move: 'pullpush', dur: 0.65, push: 1.03}),
      K(T('claims', 'शिकायतों'), 'prop:complaints', 'MS', 4, 4, 40, {move: 'pan', dur: 0.6, push: 1.0}),
    ],
  },
  {
    name: 'mock',
    why: 'Ops manager mocks boss in crisp 2-shot -> arc onto her smug shrug',
    keys: [
      K(R.mock, ['boss', 'youngwoman'], 'MS', -16, 6, 40, {push: 1.05}),
      K(T('mock', 'इंतज़ार'), 'arms:youngwoman', 'MCU', -20, 2, 38, {move: 'arc', dur: 0.7, push: 1.08}),
    ],
  },
  {
    name: 'double',
    why: 'Extra handlers rushing in concourse -> pull/pan cleanly onto red complaints monitor',
    keys: [
      K(R.double, ['man', 'cop'], 'FS', 0, 5, 48, {push: 1.04}),
      K(T('double', 'स्क्रीन'), 'prop:complaints', 'MS', 4, 4, 40, {move: 'pullpush', dur: 0.7, push: 1.0}),
    ],
  },
  {
    name: 'ask',
    why: 'Viewer question beat on boss & manager -> push onto puzzling boss',
    keys: [
      K(R.ask, ['boss', 'youngwoman'], 'MS', 16, 6, 40, {push: 1.06}),
      K(T('ask', 'मशीन'), 'boss', 'MCU', 8, 2, 38, {move: 'arc', dur: 0.6, push: 1.08}),
    ],
  },
  {
    name: 'shift',
    why: 'Boss reveals shifted Gate map -> dolly straight onto 6x map -> shock manager MS',
    keys: [
      K(R.shift, ['boss', 'youngwoman'], 'MS', 14, 6, 42, {push: 1.05}),
      K(T('shift', 'अराइवल'), 'prop:map', 'MS', 3, 4, 40, {move: 'dolly', dur: 0.55, push: 1.0}),
      K(T('shift', 'छह'), 'youngwoman', 'MS', 8, 3, 38, {move: 'pullpush', dur: 0.6, push: 1.06}),
    ],
  },
  {
    name: 'walk',
    why: 'Gate A-12 start -> dolly beside relaxed walker past Coffee & News -> Claim 4 suitcases payoff',
    keys: [
      K(R.walk, ['prop:gate', 'youngman'], 'FS', 20, 8, 48, {push: 1.04}),
      K(T('walk', 'तीन'), 'youngman', 'FS', 18, 6, 44, {move: 'dolly', dur: 0.95, push: 1.05}),
      K(T('walk', 'बेल्ट'), ['shopper2', 'boss'], 'FS', 12, 6, 48, {move: 'dolly', dur: 1.0, push: 1.05}),
    ],
  },
  {
    name: 'yousee',
    why: 'Boss & happy passengers -> dolly onto Psychology diagram -> push onto smiling boss',
    keys: [
      K(R.yousee, ['boss', 'youngwoman'], 'MS', 12, 6, 42, {push: 1.04}),
      K(T('yousee', 'दस'), 'prop:map', 'MS', 3, 4, 40, {move: 'dolly', dur: 0.6, push: 1.0}),
      K(T('yousee', 'टाइम'), 'arms:boss', 'MCU', -14, 4, 38, {move: 'arc', dur: 0.65, push: 1.06}),
    ],
  },
  {
    name: 'sting',
    why: 'Final payoff around Claim 4 carousel -> pull onto 8:00 clock -> land on grinning boss wink',
    keys: [
      K(R.sting, ['youngman', 'boss', 'youngwoman'], 'FS', 12, 6, 48, {push: 1.04}),
      K(T('sting', 'आठ'), 'prop:clock', 'MS', 5, 3, 38, {move: 'pullpush', dur: 0.55, push: 1.03}),
      K(T('sting', 'इंतज़ार'), 'arms:boss', 'MCU', -14, 3, 38, {move: 'arc', dur: 0.65, push: 1.08}),
    ],
  },
];

export const KICKS: Kick[] = [
  {t: T('claims', 'पहाड़'), a: 1.0, z: 0.022},
  {t: T('double', 'दोगुने'), a: 1.1, z: 0.025},
  {t: T('shift', 'नहीं'), a: 1.4, z: 0.032},
  {t: T('walk', 'बैग'), a: 1.1, z: 0.024},
  {t: T('sting', 'आठ'), a: 1.2, z: 0.026},
];

export const WHIPS: Whip[] = [];

export const FLASHES: Flash[] = [{t: T('shift', 'अराइवल'), a: 0.35}];
