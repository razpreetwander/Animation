// Detailed stylized 3D toon Houston Airport Concourse & Baggage Claim Hall
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {lookToon} from '../../engine/look/look';
import {cl, type V3} from '../../engine/core/clock';
import type {Stage} from './stage';

const INKC = '#241726';
const FONT = '"Archivo Black", Impact, sans-serif';
const RED = '#c8432a';
const TEAL = '#2f7a82';
const GOLD = '#f2b234';

const cv = (w: number, h: number) => {
  const c = document.createElement('canvas');
  c.width = w;
  c.height = h;
  return [c, c.getContext('2d')!] as const;
};
const tx = (c: HTMLCanvasElement) => {
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 4;
  return t;
};
const txt = (
  g: CanvasRenderingContext2D,
  s: string,
  x: number,
  y: number,
  px: number,
  col: string,
  align: CanvasTextAlign = 'center',
) => {
  g.fillStyle = col;
  g.font = `900 ${px}px ${FONT}`;
  g.textAlign = align;
  g.textBaseline = 'middle';
  g.fillText(s, x, y);
};
const ink = (g: CanvasRenderingContext2D, lw: number) => {
  g.strokeStyle = INKC;
  g.lineWidth = lw;
  g.lineJoin = 'round';
  g.lineCap = 'round';
};
const rnd = (s: number) => () => ((s = (s * 16807) % 2147483647) / 2147483647);

const box = new THREE.BoxGeometry(1, 1, 1);
const cyl = new THREE.CylinderGeometry(1, 1, 1, 18);
const cone = new THREE.CylinderGeometry(0.45, 1, 1, 16);
const pl1 = new THREE.PlaneGeometry(1, 1);
const sph = new THREE.SphereGeometry(1, 14, 10);
const ico = new THREE.IcosahedronGeometry(1, 1);

const B: React.FC<{m: THREE.Material; p: V3; s: V3; r?: V3; cast?: boolean}> = ({m, p, s, r, cast = true}) => (
  <mesh geometry={box} material={m} position={p} scale={s} rotation={r} castShadow={cast} receiveShadow />
);
const C: React.FC<{m: THREE.Material; p: V3; s: V3; r?: V3; g?: THREE.BufferGeometry}> = ({m, p, s, r, g = cyl}) => (
  <mesh geometry={g} material={m} position={p} scale={s} rotation={r} castShadow receiveShadow />
);
const Q: React.FC<{m: THREE.Material; p: V3; s: [number, number]; r?: V3}> = ({m, p, s, r}) => (
  <mesh geometry={pl1} material={m} position={p} scale={[s[0], s[1], 1]} rotation={r} receiveShadow />
);

// ---------- Drawn Airport Art & Surfaces (detailed, zero flat walls) ----------
function drawTerrazzoFloor() {
  const [c, g] = cv(512, 512);
  const r = rnd(42);
  g.fillStyle = '#ddd2be';
  g.fillRect(0, 0, 512, 512);
  const specks = ['#c6b89e', '#b2a692', '#f0e6d2', '#7e9aa2', '#c8805a'];
  for (let i = 0; i < 420; i++) {
    g.fillStyle = specks[Math.floor(r() * specks.length)];
    g.beginPath();
    g.arc(r() * 512, r() * 512, 1.5 + r() * 3.5, 0, Math.PI * 2);
    g.fill();
  }
  ink(g, 3);
  g.strokeStyle = 'rgba(42,32,48,0.32)';
  for (let x = 0; x <= 512; x += 128) {
    g.beginPath();
    g.moveTo(x, 0);
    g.lineTo(x, 512);
    g.stroke();
  }
  for (let y = 0; y <= 512; y += 128) {
    g.beginPath();
    g.moveTo(0, y);
    g.lineTo(512, y);
    g.stroke();
  }
  g.fillStyle = 'rgba(47, 122, 130, 0.14)';
  g.fillRect(0, 224, 512, 64);
  const t = tx(c);
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.repeat.set(20, 13);
  return t;
}

function drawTerminalWall() {
  const [c, g] = cv(512, 512);
  g.fillStyle = '#e7dac2';
  g.fillRect(0, 0, 512, 512);
  g.fillStyle = '#538a95';
  g.fillRect(0, 0, 512, 310);
  g.fillStyle = 'rgba(255,255,255,0.09)';
  for (let x = 0; x < 512; x += 28) g.fillRect(x, 0, 6, 310);
  g.fillStyle = '#385f6a';
  g.fillRect(0, 310, 512, 16);
  g.fillStyle = '#b9935a';
  g.fillRect(0, 326, 512, 186);
  ink(g, 4);
  g.strokeStyle = '#3e291c';
  for (let x = 16; x < 512; x += 128) {
    g.strokeRect(x, 344, 96, 146);
  }
  const t = tx(c);
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.repeat.set(7, 1);
  return t;
}

function drawCeiling() {
  const [c, g] = cv(256, 256);
  const gr = g.createLinearGradient(0, 0, 0, 256);
  gr.addColorStop(0, '#a89c86');
  gr.addColorStop(1, '#8c816e');
  g.fillStyle = gr;
  g.fillRect(0, 0, 256, 256);
  g.fillStyle = '#544a40';
  for (let y = 0; y < 256; y += 128) g.fillRect(0, y, 256, 20);
  for (let x = 0; x < 256; x += 128) g.fillRect(x, 0, 14, 256);
  g.fillStyle = 'rgba(255,244,218,0.16)';
  g.fillRect(24, 28, 92, 92);
  g.fillRect(152, 156, 92, 92);
  const t = tx(c);
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.repeat.set(14, 9);
  return t;
}

function drawApronWindow(golden: boolean) {
  const [c, g] = cv(512, 320);
  const sk = g.createLinearGradient(0, 0, 0, 220);
  if (golden) {
    sk.addColorStop(0, '#4458a8');
    sk.addColorStop(0.55, '#d97a70');
    sk.addColorStop(1, '#f7ba72');
  } else {
    sk.addColorStop(0, '#4c8ed8');
    sk.addColorStop(0.65, '#9ed0f0');
    sk.addColorStop(1, '#e8eef2');
  }
  g.fillStyle = sk;
  g.fillRect(0, 0, 512, 320);
  g.fillStyle = golden ? '#ffd6a6' : '#ffffff';
  for (const [cx, cy, rr] of [[110, 62, 26], [140, 58, 32], [380, 74, 28], [412, 70, 22]]) {
    g.beginPath();
    g.arc(cx, cy, rr, 0, 7);
    g.fill();
  }
  g.fillStyle = golden ? '#6a6280' : '#7a8a9e';
  g.fillRect(0, 210, 512, 110);
  g.fillStyle = '#4e5668';
  g.fillRect(36, 120, 34, 96);
  g.fillStyle = '#384052';
  g.fillRect(26, 92, 54, 32);
  g.fillStyle = golden ? '#ffdf88' : '#7ee0ff';
  g.fillRect(32, 98, 42, 14);
  // Stylized distant airliner on tarmac
  g.fillStyle = '#faf6ee';
  g.beginPath();
  g.ellipse(300, 198, 120, 20, 0, 0, 7);
  g.fill();
  ink(g, 3);
  g.stroke();
  g.fillStyle = '#c8432a';
  g.beginPath();
  g.moveTo(395, 196);
  g.lineTo(432, 146);
  g.lineTo(448, 146);
  g.lineTo(426, 196);
  g.closePath();
  g.fill();
  g.stroke();
  g.fillStyle = '#2d5588';
  for (let x = 220; x < 370; x += 14) g.fillRect(x, 192, 8, 6);
  g.fillStyle = 'rgba(255,255,255,0.14)';
  for (let x = 0; x < 512; x += 64) g.fillRect(x, 0, 16, 320);
  ink(g, 14);
  g.strokeRect(0, 0, 512, 320);
  g.lineWidth = 8;
  for (const x of [170, 340]) {
    g.beginPath();
    g.moveTo(x, 0);
    g.lineTo(x, 320);
    g.stroke();
  }
  return tx(c);
}

function drawAirportClock(minFloat: number) {
  const [c, g] = cv(256, 256);
  g.fillStyle = '#1f2330';
  g.beginPath();
  g.arc(128, 128, 124, 0, 7);
  g.fill();
  g.fillStyle = '#fbf6e8';
  g.beginPath();
  g.arc(128, 128, 108, 0, 7);
  g.fill();
  ink(g, 5);
  g.stroke();
  for (let i = 0; i < 12; i++) {
    const a = (i / 12) * Math.PI * 2 - Math.PI / 2;
    g.lineWidth = i % 3 === 0 ? 6 : 3;
    g.beginPath();
    g.moveTo(128 + Math.cos(a) * 86, 128 + Math.sin(a) * 86);
    g.lineTo(128 + Math.cos(a) * 100, 128 + Math.sin(a) * 100);
    g.stroke();
  }
  txt(g, `${Math.round(minFloat)} MIN`, 128, 174, 24, RED);
  const ma = (minFloat / 12) * Math.PI * 2 - Math.PI / 2;
  g.strokeStyle = RED;
  g.lineWidth = 9;
  g.lineCap = 'round';
  g.beginPath();
  g.moveTo(128, 128);
  g.lineTo(128 + Math.cos(ma) * 82, 128 + Math.sin(ma) * 82);
  g.stroke();
  g.strokeStyle = INKC;
  g.lineWidth = 8;
  g.beginPath();
  g.moveTo(128, 128);
  g.lineTo(128, 72);
  g.stroke();
  g.fillStyle = INKC;
  g.beginPath();
  g.arc(128, 128, 10, 0, 7);
  g.fill();
  return tx(c);
}

function drawComplaintsScreen(levelPct: number, label: string, happy: boolean) {
  const [c, g] = cv(512, 320);
  g.fillStyle = '#181c28';
  g.fillRect(0, 0, 512, 320);
  g.fillStyle = happy ? '#1c4d40' : '#4a1c22';
  g.fillRect(14, 14, 484, 58);
  txt(g, 'PASSENGER COMPLAINTS', 256, 44, 28, '#fbf4dc');
  const bars = 8;
  const filled = Math.round((levelPct / 100) * bars);
  for (let i = 0; i < bars; i++) {
    const x = 36 + i * 56;
    const h = 48 + i * 16;
    const y = 248 - h;
    const on = i < filled;
    g.fillStyle = on ? (happy ? '#3cc484' : '#e0422d') : '#2a3040';
    g.fillRect(x, y, 42, h);
    g.strokeStyle = '#0e1018';
    g.lineWidth = 3;
    g.strokeRect(x, y, 42, h);
  }
  txt(g, label, 256, 284, 34, happy ? '#6df2a8' : '#ff7b6b');
  ink(g, 10);
  g.strokeRect(4, 4, 504, 312);
  return tx(c);
}

function drawTerminalMap(shiftK: number, psychMode: boolean) {
  const [c, g] = cv(512, 320);
  g.fillStyle = '#f8f2e2';
  g.fillRect(0, 0, 512, 320);
  if (psychMode) {
    g.fillStyle = '#243a4d';
    g.fillRect(0, 0, 512, 54);
    txt(g, 'WAITING PSYCHOLOGY', 256, 27, 26, '#fff3d6');
    g.fillStyle = '#fde2dc';
    g.fillRect(24, 72, 220, 224);
    ink(g, 4);
    g.strokeRect(24, 72, 220, 224);
    txt(g, 'IDLE STAND', 134, 108, 24, RED);
    txt(g, '1 MIN', 134, 166, 46, INKC);
    txt(g, 'FEELS LIKE 10!', 134, 238, 22, RED);

    g.fillStyle = '#dbf5eb';
    g.fillRect(268, 72, 220, 224);
    g.strokeRect(268, 72, 220, 224);
    txt(g, 'ACTIVE WALK', 378, 108, 24, TEAL);
    txt(g, '6 MIN', 378, 166, 46, INKC);
    txt(g, 'FLIES RIGHT BY', 378, 238, 22, TEAL);
    return tx(c);
  }
  g.fillStyle = '#223044';
  g.fillRect(0, 0, 512, 54);
  txt(g, shiftK > 0.2 ? 'TERMINAL MAP: 6X WALK' : 'TERMINAL MAP: OLD GATE', 256, 27, 26, GOLD);
  // Claim box at right
  g.fillStyle = TEAL;
  g.fillRect(380, 120, 104, 108);
  ink(g, 4);
  g.strokeRect(380, 120, 104, 108);
  txt(g, 'CLAIM 4', 432, 174, 22, '#fff');
  // Gate slides far left as shiftK goes 0->1
  const gx = Math.round(310 - shiftK * 270);
  g.fillStyle = '#e06040';
  g.fillRect(gx, 130, 88, 88);
  g.strokeRect(gx, 130, 88, 88);
  txt(g, 'GATE', gx + 44, 174, 22, '#fff');
  // Dotted route line
  g.strokeStyle = RED;
  g.lineWidth = 7;
  g.setLineDash([12, 10]);
  g.beginPath();
  g.moveTo(gx + 90, 174);
  g.lineTo(378, 174);
  g.stroke();
  g.setLineDash([]);
  const distTxt = shiftK > 0.5 ? '6 MIN WALK!' : '1 MIN WALK (8 MIN WAIT)';
  txt(g, distTxt, 256, 282, 26, shiftK > 0.5 ? TEAL : RED);
  ink(g, 8);
  g.strokeRect(2, 2, 508, 316);
  return tx(c);
}

function drawSign(label: string, sub: string, bg: string, fg: string) {
  const [c, g] = cv(512, 160);
  g.fillStyle = bg;
  g.fillRect(0, 0, 512, 160);
  ink(g, 10);
  g.strokeRect(4, 4, 504, 152);
  txt(g, label, 256, sub ? 62 : 80, sub ? 44 : 52, fg);
  if (sub) txt(g, sub, 256, 118, 28, GOLD);
  return tx(c);
}

function drawBeltCleats() {
  const [c, g] = cv(256, 128);
  g.fillStyle = '#262934';
  g.fillRect(0, 0, 256, 128);
  g.fillStyle = '#383d4d';
  for (let x = 0; x < 256; x += 28) g.fillRect(x, 0, 16, 128);
  g.fillStyle = '#f2b234';
  g.fillRect(0, 4, 256, 10);
  g.fillRect(0, 114, 256, 10);
  const t = tx(c);
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.repeat.set(8, 1);
  return t;
}

function drawLightPool(softBox: boolean) {
  const [c, g] = cv(256, 256);
  if (softBox) {
    g.filter = 'blur(6px)';
    g.fillStyle = '#fff';
    g.fillRect(28, 28, 200, 200);
  } else {
    const gr = g.createRadialGradient(128, 128, 0, 128, 128, 128);
    gr.addColorStop(0, 'rgba(255,255,255,1)');
    gr.addColorStop(0.5, 'rgba(255,255,255,0.65)');
    gr.addColorStop(1, 'rgba(255,255,255,0)');
    g.fillStyle = gr;
    g.fillRect(0, 0, 256, 256);
  }
  return tx(c);
}

export const useAirport = () =>
  useMemo(() => {
    const T = (o: THREE.MeshToonMaterialParameters) => lookToon(o);
    const G = (o: THREE.MeshToonMaterialParameters) => lookToon(o, 1.1);
    const Crm = (o: THREE.MeshToonMaterialParameters) => lookToon(o, 1.4);
    const A = (map: THREE.Texture, color: string) =>
      new THREE.MeshBasicMaterial({
        map,
        color,
        transparent: true,
        blending: THREE.AdditiveBlending,
        depthWrite: false,
        toneMapped: false,
        polygonOffset: true,
        polygonOffsetFactor: -2,
      });

    return {
      floor: T({map: drawTerrazzoFloor()}),
      wall: T({map: drawTerminalWall()}),
      ceil: new THREE.MeshBasicMaterial({map: drawCeiling()}),
      winDay: new THREE.MeshBasicMaterial({map: drawApronWindow(false)}),
      winGold: new THREE.MeshBasicMaterial({map: drawApronWindow(true)}),
      clocks: [1, 2, 3, 5, 6, 8].map((m) => T({map: drawAirportClock(m)})),
      compHigh: new THREE.MeshBasicMaterial({map: drawComplaintsScreen(94, 'HIGH: 94%', false)}),
      compStuck: new THREE.MeshBasicMaterial({map: drawComplaintsScreen(88, 'STILL 88%', false)}),
      compMid: new THREE.MeshBasicMaterial({map: drawComplaintsScreen(35, 'DROPPING...', false)}),
      compZero: new THREE.MeshBasicMaterial({map: drawComplaintsScreen(8, '0% HAPPY!', true)}),
      mapEarly: T({map: drawTerminalMap(0.0, false)}),
      mapShifted: T({map: drawTerminalMap(1.0, false)}),
      mapPsych: T({map: drawTerminalMap(1.0, true)}),
      claimSign: new THREE.MeshBasicMaterial({map: drawSign('BAGGAGE CLAIM 4', 'ARRIVALS', '#1a3846', '#fbf6ea')}),
      gateSign: new THREE.MeshBasicMaterial({map: drawSign('GATE A-12', 'TERMINAL WALKWAY →', '#20324c', '#fbf6ea')}),
      coffeeSign: new THREE.MeshBasicMaterial({map: drawSign('AIRPORT COFFEE', 'FRESH ROAST', '#5c2c1c', '#ffe8b8')}),
      newsSign: new THREE.MeshBasicMaterial({map: drawSign('NEWS & BOOKS', 'MAGAZINES', '#2d5c48', '#fbf6ea')}),
      belt: T({map: drawBeltCleats()}),
      steel: Crm({color: '#b8c4ce'}),
      chrome: Crm({color: '#dfe6ee'}),
      darkFrame: T({color: '#262330'}),
      wood: T({color: '#7e4e2a'}),
      walnut: T({color: '#4e2f1d'}),
      brass: G({color: '#e0ae38'}),
      benchSeat: T({color: '#325a7a'}),
      velvet: G({color: '#a82c2c'}),
      beaconOn: new THREE.MeshBasicMaterial({color: new THREE.Color(1.5, 0.9, 0.25)}),
      beaconOff: G({color: '#886020'}),
      bagColors: [
        G({color: '#d43a2c'}),
        G({color: '#2d68a8'}),
        G({color: '#e8a428'}),
        G({color: '#2f8a62'}),
        G({color: '#8e447e'}),
        G({color: '#d87032'}),
      ],
      bagStrap: T({color: '#4a3222'}),
      pot: G({color: '#c8683a'}),
      soil: T({color: '#3e2c22'}),
      leaf1: T({color: '#3e8c44'}),
      leaf2: T({color: '#2a6a38'}),
      cup: G({color: '#fbf3e0'}),
      coffee: G({color: '#3a2418'}),
      sunPatch: A(drawLightPool(true), '#fff2d8'),
      lampPool: A(drawLightPool(false), '#986c3c'),
      skyGlow: new THREE.MeshBasicMaterial({color: new THREE.Color(1.2, 1.1, 0.9)}),
    };
  }, []);

export type AirportMats = ReturnType<typeof useAirport>;

const Suitcase: React.FC<{m: AirportMats; col: THREE.Material; p: V3; ry?: number; sc?: number}> = ({m, col, p, ry = 0, sc = 1}) => (
  <group position={p} rotation={[0, ry, 0]} scale={[sc, sc, sc]}>
    <B m={col} p={[0, 0.16, 0]} s={[0.56, 0.3, 0.36]} />
    <B m={m.bagStrap} p={[-0.14, 0.16, 0]} s={[0.04, 0.32, 0.38]} />
    <B m={m.bagStrap} p={[0.14, 0.16, 0]} s={[0.04, 0.32, 0.38]} />
    <B m={m.darkFrame} p={[0, 0.34, 0]} s={[0.16, 0.05, 0.04]} />
    <B m={m.brass} p={[-0.14, 0.24, 0.19]} s={[0.05, 0.04, 0.02]} />
    <B m={m.brass} p={[0.14, 0.24, 0.19]} s={[0.05, 0.04, 0.02]} />
  </group>
);

const PalmPlant: React.FC<{m: AirportMats; p: V3}> = ({m, p}) => (
  <group position={p}>
    <C m={m.pot} p={[0, 0.22, 0]} s={[0.2, 0.44, 0.2]} />
    <C m={m.soil} p={[0, 0.44, 0]} s={[0.18, 0.02, 0.18]} />
    {[
      [0, 0.72, 0, 0.24],
      [-0.15, 0.62, 0.08, 0.18],
      [0.16, 0.64, -0.06, 0.18],
      [0.04, 0.88, 0.04, 0.16],
    ].map(([x, y, z, r], i) => (
      <mesh key={i} geometry={ico} material={i % 2 ? m.leaf1 : m.leaf2} position={[x, y, z]} scale={[r, r * 1.15, r]} castShadow />
    ))}
  </group>
);

const BeltPoint = (u: number): [number, number, number] => {
  // Oval track around (3.0, 0.56, 1.2): straight length 2.8m, end radius 0.9m
  const a = ((u % 1) + 1) % 1;
  const ang = a * Math.PI * 2;
  const x = 3.0 + Math.cos(ang) * 2.05;
  const z = 1.2 + Math.sin(ang) * 0.72;
  const ry = Math.atan2(-Math.cos(ang) * 0.72, Math.sin(ang) * 2.05);
  return [x, z, ry];
};

export const AirportSet: React.FC<{m: AirportMats; f: number; st: Stage; tod: string}> = ({m, f, st, tod}) => {
  const act = st.shot;
  const isGold = tod === 'golden';
  const winM = isGold ? m.winGold : m.winDay;

  // Clock minute selector per shot
  let clkIdx = 5; // 8 min default
  if (act === 'double') clkIdx = Math.min(5, Math.floor((st.lf / Math.max(1, st.len)) * 6));
  else if (act === 'walk') clkIdx = Math.min(5, Math.floor((st.lf / Math.max(1, st.len)) * 6));
  else if (act === 'hook' || act === 'claims') clkIdx = 5;

  // Complaints board state
  let compM = m.compHigh;
  if (act === 'double' || act === 'ask' || act === 'shift') compM = m.compStuck;
  else if (act === 'walk') compM = st.t > 0.72 ? m.compZero : m.compMid;
  else if (act === 'yousee' || act === 'sting') compM = m.compZero;

  // Map board state
  const mapM =
    act === 'yousee' ? m.mapPsych : act === 'shift' || act === 'walk' || act === 'sting' ? m.mapShifted : m.mapEarly;

  // Carousel belt & bags count
  const spinPhase = act === 'claims' || act === 'mock' ? 0.1 : f * 0.0045;
  const nBags =
    act === 'claims' || act === 'mock' ? 0 : act === 'double' ? 2 : act === 'ask' || act === 'shift' ? 1 : 8;
  const flashBeacon = act === 'walk' || act === 'sting' || act === 'double' ? (Math.floor(f / 6) % 2 === 0) : false;

  return (
    <group>
      {/* Main terrazzo floor & coffered unlit vaulted ceiling (enclosed beyond widest camera frustum) */}
      <B m={m.floor} p={[-4.0, -0.05, 8.0]} s={[52.0, 0.1, 34.0]} cast={false} />
      <B m={m.ceil} p={[-4.0, 6.2, 8.0]} s={[52.0, 0.12, 34.0]} cast={false} />

      {/* Floor light pools under skylights and lamps */}
      {[-13.5, -8.5, -3.5, 2.5, 7.2].map((px, idx) => (
        <mesh
          key={'sunp' + idx}
          geometry={pl1}
          material={m.sunPatch}
          position={[px, 0.008, 2.2]}
          rotation={[-Math.PI / 2, 0, 0.15]}
          scale={[2.8, 3.4, 1]}
          renderOrder={2}
        />
      ))}
      <mesh
        geometry={pl1}
        material={m.lampPool}
        position={[3.0, 0.01, 4.4]}
        rotation={[-Math.PI / 2, 0, 0]}
        scale={[4.8, 4.0, 1]}
        renderOrder={2}
      />

      {/* Walls: back terminal wall + west/east/south enclosing walls */}
      <B m={m.wall} p={[-4.0, 3.1, -4.2]} s={[42.0, 6.2, 0.18]} />
      <B m={m.wall} p={[-4.0, 3.1, 24.5]} s={[42.0, 6.2, 0.18]} />
      <B m={m.wall} p={[-24.0, 3.1, 10.0]} s={[0.2, 6.2, 30.0]} />
      <B m={m.wall} p={[16.0, 3.1, 10.0]} s={[0.2, 6.2, 30.0]} />
      <B m={m.walnut} p={[-4.0, 0.08, -4.08]} s={[40.0, 0.16, 0.06]} />

      {/* Panoramic terminal glass windows along north wall */}
      {[-13.5, -8.5, -3.8, 3.0, 8.0].map((wx, i) => (
        <group key={'win' + i} position={[wx, 3.1, -4.06]}>
          <B m={m.darkFrame} p={[0, 0, -0.02]} s={[3.2, 2.25, 0.06]} />
          <Q m={winM} p={[0, 0, 0.02]} s={[3.0, 2.08]} />
        </group>
      ))}

      {/* Wall structural columns between windows & clear of Map/Complaints displays */}
      {[-16.2, -11.0, -6.2, -2.05, 4.95, 10.2].map((cx, i) => (
        <B key={'col' + i} m={m.steel} p={[cx, 3.1, -3.95]} s={[0.38, 6.2, 0.35]} />
      ))}

      {/* Hero Info Boards & Clock mounted cleanly above dado rail */}
      <group position={[3.0, 2.45, -3.86]}>
        <C m={m.darkFrame} p={[0, 0, -0.02]} s={[0.62, 0.08, 0.62]} r={[Math.PI / 2, 0, 0]} />
        <Q m={m.clocks[clkIdx]} p={[0, 0, 0.03]} s={[1.12, 1.12]} />
      </group>
      <group position={[6.5, 1.95, -3.86]}>
        <B m={m.darkFrame} p={[0, 0, -0.02]} s={[2.45, 1.52, 0.08]} />
        <Q m={compM} p={[0, 0, 0.03]} s={[2.3, 1.38]} />
      </group>
      <group position={[-0.6, 1.95, -3.86]}>
        <B m={m.darkFrame} p={[0, 0, -0.02]} s={[2.45, 1.52, 0.08]} />
        <Q m={mapM} p={[0, 0, 0.03]} s={[2.3, 1.38]} />
      </group>

      {/* Oval Baggage Carousel + Claim 4 Gantry + Rotating Suitcases */}
      <group>
        <B m={m.steel} p={[3.0, 0.25, 1.2]} s={[4.4, 0.5, 2.0]} />
        <C m={m.steel} p={[0.8, 0.25, 1.2]} s={[1.0, 0.5, 1.0]} />
        <C m={m.steel} p={[5.2, 0.25, 1.2]} s={[1.0, 0.5, 1.0]} />
        <B m={m.belt} p={[3.0, 0.53, 1.2]} s={[4.3, 0.08, 1.88]} />
        <C m={m.belt} p={[0.8, 0.53, 1.2]} s={[0.94, 0.08, 0.94]} />
        <C m={m.belt} p={[5.2, 0.53, 1.2]} s={[0.94, 0.08, 0.94]} />
        <B m={m.chrome} p={[3.0, 0.6, 1.2]} s={[2.6, 0.16, 0.52]} />
        {/* Carousel beacon post */}
        <C m={m.darkFrame} p={[3.0, 0.85, 1.2]} s={[0.08, 0.45, 0.08]} />
        <C m={flashBeacon ? m.beaconOn : m.beaconOff} p={[3.0, 1.12, 1.2]} s={[0.14, 0.16, 0.14]} g={sph} />
        {/* Overhead CLAIM 4 gantry */}
        <B m={m.darkFrame} p={[2.1, 5.05, 1.2]} s={[0.06, 2.3, 0.06]} />
        <B m={m.darkFrame} p={[3.9, 5.05, 1.2]} s={[0.06, 2.3, 0.06]} />
        <B m={m.darkFrame} p={[3.0, 3.62, 1.2]} s={[2.8, 0.66, 0.26]} />
        <Q m={m.claimSign} p={[3.0, 3.62, 1.34]} s={[2.65, 0.56]} />

        {/* Dynamic Suitcases riding the carousel oval */}
        {Array.from({length: nBags}, (_, i) => {
          const [bx, bz, bry] = BeltPoint(spinPhase + i / Math.max(1, nBags));
          return (
            <Suitcase
              key={'bag' + i}
              m={m}
              col={m.bagColors[i % m.bagColors.length]}
              p={[bx, 0.57, bz]}
              ry={bry + (i % 2 ? 0.18 : -0.14)}
              sc={0.95}
            />
          );
        })}
      </group>

      {/* Passenger Waiting Bench right behind grandma (z=3.0 -> grandma at z=3.3) */}
      <group position={[-4.0, 0, 3.0]}>
        <B m={m.benchSeat} p={[0, 0.41, 0]} s={[1.65, 0.07, 0.42]} />
        <B m={m.benchSeat} p={[0, 0.66, -0.18]} s={[1.65, 0.22, 0.06]} />
        {[-0.65, 0.65].map((lx) => (
          <group key={lx}>
            <B m={m.darkFrame} p={[lx, 0.2, -0.14]} s={[0.06, 0.4, 0.06]} />
            <B m={m.darkFrame} p={[lx, 0.2, 0.14]} s={[0.06, 0.4, 0.06]} />
          </group>
        ))}
      </group>

      {/* Zone B: Long 6x Terminal Concourse (x = -16 .. -5) */}
      {/* Gate A-12 Arrival Portal & Desk */}
      <group position={[-15.3, 0, -2.9]}>
        <B m={m.walnut} p={[0, 0.55, 0]} s={[1.7, 1.1, 0.8]} />
        <B m={m.chrome} p={[0, 1.12, 0]} s={[1.78, 0.06, 0.88]} />
        <B m={m.darkFrame} p={[-0.6, 1.25, 0.15]} s={[0.38, 0.24, 0.26]} />
        <B m={m.darkFrame} p={[0, 2.75, -0.8]} s={[2.6, 0.72, 0.22]} />
        <Q m={m.gateSign} p={[0, 2.75, -0.68]} s={[2.45, 0.6]} />
      </group>
      {/* Brass Stanchions along Gate entrance */}
      {[-14.6, -13.4].map((sx, i) => (
        <group key={'st' + i} position={[sx, 0, 1.6]}>
          <C m={m.brass} p={[0, 0.04, 0]} s={[0.16, 0.08, 0.16]} />
          <C m={m.brass} p={[0, 0.48, 0]} s={[0.035, 0.88, 0.035]} />
          <C m={m.brass} p={[0, 0.94, 0]} s={[0.06, 0.06, 0.06]} g={sph} />
        </group>
      ))}
      <B m={m.velvet} p={[-14.0, 0.82, 1.6]} s={[1.15, 0.05, 0.05]} />

      {/* Airport Coffee Bar (-10.9, z=-3.2) */}
      <group position={[-10.9, 0, -3.2]}>
        <B m={m.walnut} p={[0, 0.52, 0]} s={[2.8, 1.04, 0.95]} />
        <B m={m.wood} p={[0, 1.06, 0]} s={[2.92, 0.08, 1.05]} />
        <B m={m.darkFrame} p={[-0.7, 1.32, -0.1]} s={[0.52, 0.46, 0.36]} />
        <C m={m.steel} p={[0.3, 1.26, 0.05]} s={[0.16, 0.34, 0.16]} />
        {[-0.15, 0.65, 0.88].map((cx, ci) => (
          <C key={ci} m={m.cup} p={[cx, 1.18, 0.25]} s={[0.06, 0.14, 0.06]} />
        ))}
        <B m={m.darkFrame} p={[0, 2.22, -0.35]} s={[2.5, 0.56, 0.18]} />
        <Q m={m.coffeeSign} p={[0, 2.22, -0.25]} s={[2.35, 0.46]} />
      </group>

      {/* Newsstand & Magazines Rack (-6.9, z=-3.3) */}
      <group position={[-6.9, 0, -3.3]}>
        <B m={m.wood} p={[0, 0.68, 0]} s={[2.0, 1.36, 0.72]} />
        {[0, 1, 2, 3].map((k) => (
          <B
            key={k}
            m={m.bagColors[k]}
            p={[-0.68 + k * 0.45, 0.92, 0.38]}
            s={[0.34, 0.42, 0.04]}
            r={[-0.18, 0, 0]}
          />
        ))}
        <B m={m.darkFrame} p={[0, 1.9, -0.2]} s={[1.85, 0.44, 0.16]} />
        <Q m={m.newsSign} p={[0, 1.9, -0.11]} s={[1.72, 0.36]} />
      </group>

      {/* Potted Terminal Palms for foreground/background depth */}
      <PalmPlant m={m} p={[-4.8, 0, 2.9]} />
      <PalmPlant m={m} p={[7.8, 0, 2.9]} />
      <PalmPlant m={m} p={[-13.0, 0, -2.5]} />
      <PalmPlant m={m} p={[-0.8, 0, 2.8]} />

      {/* Parked Spare Suitcases near Claim hall & gate for lived-in detail */}
      <Suitcase m={m} col={m.bagColors[1]} p={[6.8, 0, 3.6]} ry={-0.35} sc={0.95} />
      <Suitcase m={m} col={m.bagColors[3]} p={[-14.2, 0, 3.0]} ry={0.25} sc={0.9} />

      {/* Overhead Hanging Terminal Pendant Lights */}
      {[-13.5, -9.0, -4.5, 0.5, 5.2].map((lx, i) => (
        <group key={'lmp' + i} position={[lx, 6.2, 2.2]}>
          <C m={m.darkFrame} p={[0, -1.15, 0]} s={[0.02, 2.3, 0.02]} />
          <C m={m.steel} p={[0, -2.32, 0]} s={[0.24, 0.16, 0.24]} g={cone} />
          <C m={m.skyGlow} p={[0, -2.4, 0]} s={[0.09, 0.09, 0.09]} g={sph} />
        </group>
      ))}
    </group>
  );
};
