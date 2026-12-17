// Story lighting + approved v7 Rick's-Clips S-curve grade & pitch black point
import type {Tod} from '../../engine/look/look';
import type {GradeParams} from '../../engine/look/ink';
import type {ColourOpts} from '../../engine/look/premium';

export const TONE = false;
export const BLACK: [number, number, number] = [0, 0, 0.006];
export const INK = {widthNear: 5.5, widthFar: 4.2, concaveGain: 0.6, farOpacity: 0.84, fadeNear: 18, fadeFar: 32};
export const DOF = 0.12;
export const VIG = 0;
export const SH = 0.85;
export const HI = 1.0;
export const MD = 0;
export const WORLD = 0.64;
export const AO = 0.56;
export const AOR = 0.35;
export const LAMP = '#fff0dc';

// Bright interior baggage hall -> golden dusk walk corridor -> crisp bright payoff
export const TOD: [number, Tod][] = [[0, 'indoor'], [25, 'golden'], [33, 'day']];

export const INTERIOR = {
  shots: ['hook', 'claims', 'mock', 'double', 'ask', 'shift', 'yousee', 'sting'],
  centre: [2.2, 2.2] as [number, number],
  pool: [2.2, 0, 1.8] as [number, number, number],
  lamp: [2.2, 3.6, 2.5] as [number, number, number],
  lampPt: [2.2, 3.5, 2.5] as [number, number, number],
  cool: [-6.0, 3.0, 1.0] as [number, number, number],
  warm: [2.2, 3.5, 4.2] as [number, number, number],
};

export const GRADE: Partial<Record<Tod, GradeParams>> = {
  indoor: {ky: [0, 0.075, 0.245, 0.55, 0.85, 0.96, 1], sat: [1.0, 1.18, 0.74], tintS: [0.008, 0.004], tintM: [0.004, -0.004], tintH: [0.0, -0.006], vig: [0, 0]},
  day: {ky: [0, 0.075, 0.245, 0.55, 0.85, 0.96, 1], sat: [1.02, 1.2, 0.76], tintS: [0.006, 0.006], tintM: [0.004, -0.003], tintH: [0.0, -0.004], vig: [0, 0]},
  golden: {ky: [0, 0.08, 0.25, 0.54, 0.84, 0.955, 1], sat: [1.05, 1.28, 0.88], tintS: [0.012, 0.008], tintM: [0.0, 0.008], tintH: [-0.008, 0.01], vig: [0, 0]},
};

export const COLOUR: Partial<Record<Tod, ColourOpts>> = {
  indoor: {vib: [0.22, 0.08, 0.3, 0.5], hue: [0.45, 0.08, 0.25, -0.3], hue2: [0.0, 0.9]},
  day: {vib: [0.24, 0.08, 0.3, 0.5], hue: [0.48, 0.1, 0.25, -0.3], hue2: [0.0, 0.9]},
  golden: {vib: [0.18, 0.08, 0.3, 0.5], hue: [0.35, 0.05, 0.2, -0.2], hue2: [-0.05, 0.86]},
};

/** Night mood 0..1: slight moody dim during [ask] & [shift] before bright payoff */
export const MOOD = (_f: number) => 0;
