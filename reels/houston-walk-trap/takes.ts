// Continuous traveling camera takes, word-synced push-ins, safe elevation & non-occluding PROPS
import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {T} from '../../engine/core/clock';
import {SHOT_REAL as R} from './timeline';

export const PROPS: Props = {
  clock: [[3.0, 2.45, -3.72], [0.62, 0.62, 0.15]],
  complaints: [[6.5, 1.95, -3.72], [1.2, 0.78, 0.15]],
  map: [[-0.6, 1.95, -3.72], [1.2, 0.78, 0.15]],
  carousel: [[3.0, 0.92, 2.25], [2.2, 0.55, 0.45]],
  gate: [[-15.3, 1.55, -2.0], [1.35, 1.15, 0.55]],
  coffee: [[-10.9, 1.35, -2.4], [1.35, 0.9, 0.45]],
};

export const TAKES: Take[] = [
  {
    name: 'hook',
    why: 'Open wide with boss presenting the 6x corridor walk behind weary passengers -> push onto boss MCU',
    keys: [
      K(R.hook, ['boss', 'youngman'], 'WS', 20, 14, 44, {push: 1.06}),
      K(T('hook', 'पैदल'), 'arms:boss', 'MCU', 14, 2, 38, {move: 'arc', dur: 0.7, push: 1.08}),
    ],
  },
  {
    name: 'claims',
    why: 'Crowd stuck at empty Claim 4 -> push to 8-min clock -> pan onto red complaints bar',
    keys: [
      K(R.claims, ['man', 'boss', 'shopper2'], 'FS', -14, 8, 44, {push: 1.04}),
      K(T('claims', 'आठ'), 'prop:clock', 'MS', 8, 4, 38, {move: 'pullpush', dur: 0.65, push: 1.08}),
      K(T('claims', 'शिकायतों'), 'prop:complaints', 'MS', 10, 5, 38, {move: 'pan', dur: 0.6, push: 1.1}),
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
    why: 'Extra handlers rushing -> pull/pan onto complaints screen stuck red',
    keys: [
      K(R.double, ['man', 'cop'], 'WS', -10, 4, 44, {push: 1.05}),
      K(T('double', 'स्क्रीन'), ['shopper2', 'prop:complaints'], 'FS', 14, 6, 42, {move: 'pullpush', dur: 0.7, push: 1.06}),
    ],
  },
  {
    name: 'ask',
    why: 'Viewer question beat on boss & manager -> push onto boss right before revelation',
    keys: [
      K(R.ask, ['boss', 'youngwoman'], 'MS', 18, 6, 40, {push: 1.06}),
      K(T('ask', 'मशीन'), 'boss', 'MCU', -16, 2, 38, {move: 'arc', dur: 0.6, push: 1.08}),
    ],
  },
  {
    name: 'shift',
    why: 'Boss reveals shifted Gate map (aligned 22deg so zero crop) -> dolly map -> shock manager MCU',
    keys: [
      K(R.shift, ['boss', 'prop:map'], 'FS', 22, 8, 44, {push: 1.04}),
      K(T('shift', 'अराइवल'), 'prop:map', 'MS', 8, 5, 38, {move: 'dolly', dur: 0.55, push: 1.09}),
      K(T('shift', 'छह'), 'arms:youngwoman', 'MCU', -20, 3, 38, {move: 'pullpush', dur: 0.6, push: 1.08}),
    ],
  },
  {
    name: 'walk',
    why: 'High angle Gate A-12 -> dolly smoothly beside relaxed walker past Coffee & News -> carousel payoff',
    keys: [
      K(R.walk, ['prop:gate', 'youngman'], 'WS', 24, 11, 46, {push: 1.04}),
      K(T('walk', 'तीन'), 'youngman', 'FS', 20, 7, 42, {move: 'dolly', dur: 0.95, push: 1.06}),
      K(T('walk', 'बेल्ट'), ['shopper2', 'prop:carousel'], 'WS', 20, 14, 44, {move: 'dolly', dur: 1.0, push: 1.07}),
    ],
  },
  {
    name: 'yousee',
    why: 'Boss beside Psychology diagram & happy passengers -> dolly diagram -> push onto smiling boss',
    keys: [
      K(R.yousee, ['boss', 'prop:map'], 'FS', 22, 7, 44, {push: 1.04}),
      K(T('yousee', 'दस'), 'prop:map', 'MS', 6, 4, 38, {move: 'dolly', dur: 0.6, push: 1.08}),
      K(T('yousee', 'टाइम'), 'arms:boss', 'MCU', -16, 4, 38, {move: 'arc', dur: 0.65, push: 1.06}),
    ],
  },
  {
    name: 'sting',
    why: 'Final payoff around Claim 4 carousel -> pull onto 8:00 clock -> land on grinning boss wink',
    keys: [
      K(R.sting, ['boss', 'youngwoman', 'prop:carousel'], 'WS', 18, 12, 44, {push: 1.05}),
      K(T('sting', 'आठ'), 'prop:clock', 'MS', 8, 4, 38, {move: 'pullpush', dur: 0.55, push: 1.08}),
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
