// Solid geometry boxes [x0, x1, y0, y1, z0, z1, name] for CAMIN / OCCL / LOGIC checks.
type Box = [number, number, number, number, number, number, string];

export const SOLIDS: Box[] = [
  [-24.4, 16.4, 0, 6.2, -4.5, -4.05, 'terminal north wall'],
  [-24.4, -23.8, 0, 6.2, -5.0, 24.5, 'terminal west wall'],
  [15.8, 16.4, 0, 6.2, -5.0, 24.5, 'terminal east wall'],
  [-24.4, 16.4, 6.1, 6.6, -5.0, 24.5, 'terminal ceiling'],
  [0.35, 5.65, 0, 0.7, 0.0, 2.4, 'carousel unit'],
  [1.45, 4.55, 3.25, 4.05, 0.85, 1.55, 'claim gantry'],
  [-12.6, -9.2, 0, 2.35, -3.95, -2.75, 'coffee kiosk'],
  [-8.2, -5.6, 0, 2.2, -3.95, -2.95, 'newsstand'],
  [-16.4, -14.2, 0, 1.35, -3.9, -2.5, 'gate desk'],
];

export const LOGIC_SOLIDS: Box[] = SOLIDS.filter(
  (b) => b[6] !== 'terminal ceiling' && b[6] !== 'claim gantry',
);

export const GATE_WAIVERS: {key: string; kind: string; why: string}[] = [];
