// Continuous traveling camera takes, word-synced push-ins, low/high angles, kicks & flashes
import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {T} from '../../engine/core/clock';
import {SHOT_REAL as R} from './timeline';

export const PROPS: Props = {
  clock: [[3.0, 2.45, -3.86], [0.65, 0.65, 0.2]],
  complaints: [[6.5, 1.95, -3.86], [1.2, 0.78, 0.2]],
  map: [[-0.6, 1.95, -3.86], [1.2, 0.78, 0.2]],
  carousel: [[3.0, 0.6, 1.2], [2.4, 0.75, 1.15]],
  gate: [[-15.3, 1.5, -2.9], [1.4, 1.2, 0.9]],
  coffee: [[-10.9, 1.3, -3.2], [1.4, 0.95, 0.6]],
};

export const TAKES: Take[] = [
  {
    name: 'hook',
    why: 'Open mid-stride with boss revealing the crazy 6x walk corridor behind weary passengers',
    keys: [
      K(R.hook, ['boss', 'youngman'], 'WS', 22, 16, 44, {push: 1.06}),
      K(T('hook', 'पैदल'), 'arms:boss', 'MCU', 14, -6, 38, {move: 'arc', dur: 0.75, push: 1.08}),
    ],
  },
  {
    name: 'claims',
    why: 'Crowd stuck at empty Claim 4 -> push to 8-min clock -> whip/pan onto red complaints bar',
    keys: [
      K(R.claims, ['man', 'boss', 'shopper2'], 'FS', -18, 6, 44, {push: 1.04}),
      K(T('claims', 'आठ'), 'prop:clock', 'MS', 8, -4, 38, {move: 'pullpush', dur: 0.65, push: 1.08}),
      K(T('claims', 'शिकायतों'), 'prop:complaints', 'MS', 12, 2, 38, {move: 'pan', dur: 0.6, push: 1.1}),
    ],
  },
  {
    name: 'mock',
    why: 'Ops manager mocks boss in tight 2-shot then push in on her sarcastic shrug',
    keys: [
      K(R.mock, ['boss', 'youngwoman'], 'MS', -16, 4, 40, {push: 1.05}),
      K(T('mock', 'इंतज़ार'), 'arms:youngwoman', 'MCU', -24, -5, 38, {move: 'arc', dur: 0.7, push: 1.08}),
    ],
  },
  {
    name: 'double',
    why: 'Low-angle extra handlers rushing -> push to complaints screen still stuck red',
    keys: [
      K(R.double, ['man', 'mechanic'], 'WS', -14, -6, 44, {push: 1.05}),
      K(T('double', 'स्क्रीन'), ['shopper2', 'prop:complaints'], 'MS', 18, 4, 40, {move: 'pullpush', dur: 0.7, push: 1.08}),
    ],
  },
  {
    name: 'ask',
    why: 'Mood question cut onto puzzling boss & skeptical manager before lightbulb sparks',
    keys: [
      K(R.ask, ['boss', 'youngwoman'], 'MS', 20, 6, 40, {push: 1.06}),
      K(T('ask', 'मशीन'), 'boss', 'MCU', -18, -4, 36, {move: 'arc', dur: 0.6, push: 1.08}),
    ],
  },
  {
    name: 'shift',
    why: 'Boss slams shift onto terminal map 6x -> push onto shocked manager face',
    keys: [
      K(R.shift, ['boss', 'prop:map'], 'MS', 14, 4, 40, {push: 1.05}),
      K(T('shift', 'अराइवल'), 'prop:map', 'MS', 6, 2, 38, {move: 'dolly', dur: 0.55, push: 1.1}),
      K(T('shift', 'छह'), 'arms:youngwoman', 'MCU', -22, -4, 38, {move: 'pullpush', dur: 0.6, push: 1.1}),
    ],
  },
  {
    name: 'walk',
    why: 'High angle Gate A-12 -> dolly alongside relaxed walkers past coffee -> carousel payoff',
    keys: [
      K(R.walk, ['prop:gate', 'youngman'], 'WS', 26, 18, 46, {push: 1.04}),
      K(T('walk', 'तीन'), ['youngman', 'prop:coffee'], 'FS', 18, 8, 44, {move: 'dolly', dur: 1.1, push: 1.05}),
      K(T('walk', 'बेल्ट'), ['shopper2', 'prop:carousel'], 'WS', 22, 16, 44, {move: 'dolly', dur: 1.1, push: 1.08}),
    ],
  },
  {
    name: 'yousee',
    why: 'Low angle boss explaining waiting psychology beside dual diagram + cheering grandma',
    keys: [
      K(R.yousee, ['boss', 'prop:map'], 'MS', 16, -6, 40, {push: 1.05}),
      K(T('yousee', 'दस'), 'prop:map', 'MS', 4, 2, 38, {move: 'dolly', dur: 0.6, push: 1.09}),
      K(T('yousee', 'टाइम'), 'arms:boss', 'MCU', -18, 4, 38, {move: 'arc', dur: 0.65, push: 1.06}),
    ],
  },
  {
    name: 'sting',
    why: 'Payoff wide with 0% happy complaints & spinning bags -> push onto grinning boss & clock',
    keys: [
      K(R.sting, ['boss', 'youngwoman', 'prop:carousel'], 'WS', 18, 12, 42, {push: 1.05}),
      K(T('sting', 'आठ'), 'prop:clock', 'MS', 8, 0, 38, {move: 'pullpush', dur: 0.55, push: 1.08}),
      K(T('sting', 'इंतज़ार'), 'arms:boss', 'MCU', -14, -4, 38, {move: 'arc', dur: 0.65, push: 1.08}),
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
