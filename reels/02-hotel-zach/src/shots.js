import * as THREE from 'three';
import { makeHuman } from './human.js';
import { rippleOverlay, glowSprite, sparks } from './props.js';
import { materials } from './materials.js';
import { kf, smooth, easeOut, clamp, V, cam, place, shake, ikArm } from './anim.js';
import { LINES, WORDS, TOTAL_DUR } from './timings.js';

const L = (i, fb) => (LINES[i] ? LINES[i].start : fb);
export const DURATION = TOTAL_DUR || (LINES.length ? LINES[LINES.length - 1].end + 0.8 : 52.0);

export const CAPTIONS = (() => {
  const ch = []; let cur = null;
  WORDS.forEach((w, i) => {
    const prev = WORDS[i - 1];
    const brk = !cur || cur.w.length >= 3 || (cur.t + ' ' + w.w).length > 18 || /[.,?!।—]$/.test(prev ? prev.w : '') || (prev && prev.line !== w.line);
    if (brk) { cur = { w: [w], t: w.w, s: w.s ?? w.start ?? 0, e: w.e ?? w.end ?? 0 }; ch.push(cur); }
    else { cur.w.push(w); cur.t += ' ' + w.w; cur.e = w.e ?? w.end ?? cur.e; }
  });
  return ch.map((c, idx) => {
    const next = ch[idx + 1];
    const endT = next && next.s - c.e < 0.45 ? next.s : c.e + 0.25;
    const clean = c.t.replace(/[^\p{L}\p{M}\p{N}?!%:\- ]/gu, '').trim();
    return [c.s, clean, endT];
  }).filter(x => x[1]);
})();

const tHall = L(2, 9.5);
const tPhone = L(5, 22.5);
const tShock = L(8, 36.0);
export const FADES = [
  [tHall - 0.14, tHall, tHall + 0.08, tHall + 0.22],
  [tPhone - 0.14, tPhone, tPhone + 0.08, tPhone + 0.22],
  [tShock - 0.14, tShock, tShock + 0.08, tShock + 0.22],
];

function paintTex(w, h, fn) {
  const cv = document.createElement('canvas'); cv.width = w; cv.height = h;
  fn(cv.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace;
  return t;
}

function setNightSky(scene) {
  const u = scene.userData.sky.material.uniforms;
  u.top.value.set(0x0b1022); u.mid.value.set(0x161f3d); u.horizon.value.set(0x283254); u.floorC.value.set(0x121524);
}

// Shot 0: Hotel Night Reception Desk + ₹10L Sign & 5-Rules Paper
function shot0({ makeStage }) {
  const scene = makeStage({ shadowSize: 3.5, sunDir: [-2, 6, 4], sun: 1.5 });
  setNightSky(scene);
  const M = materials();
  const guard = makeHuman('archer');
  guard.root.position.set(0, 0, -0.35);
  scene.add(guard.root);

  const floor = new THREE.Mesh(new THREE.PlaneGeometry(14, 14), new THREE.MeshStandardMaterial({ color: 0x261d1c, roughness: 0.6 }));
  floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; scene.add(floor);

  const desk = new THREE.Mesh(new THREE.BoxGeometry(2.4, 1.05, 0.72), M.wood);
  desk.position.set(0, 0.525, 0.35); desk.castShadow = true; desk.receiveShadow = true; scene.add(desk);

  const rulesTex = paintTex(512, 640, g => {
    g.fillStyle = '#efe2c8'; g.fillRect(0, 0, 512, 640);
    g.strokeStyle = '#991b1b'; g.lineWidth = 14; g.strokeRect(20, 20, 472, 600);
    g.fillStyle = '#1f2937'; g.font = 'bold 46px sans-serif'; g.textAlign = 'center';
    g.fillText('5 HOTEL RULES', 256, 95);
    g.fillStyle = '#b91c1c'; g.font = 'bold 34px monospace';
    ['1. LOCKED AT 12 AM', '2. IGNORE ROOM 309', '3. NO 3RD FLOOR', '4. BLIND GUEST KEY', '5. LEAVE BEFORE 6 AM'].forEach((s, i) => g.fillText(s, 256, 200 + i * 74));
  });
  const rulesCard = new THREE.Mesh(new THREE.BoxGeometry(0.62, 0.78, 0.02), new THREE.MeshStandardMaterial({ map: rulesTex, roughness: 0.45 }));
  rulesCard.position.set(0.58, 1.38, 0.42); rulesCard.rotation.set(-0.15, -0.35, 0); scene.add(rulesCard);

  const salTex = paintTex(512, 200, g => {
    g.fillStyle = '#0f172a'; g.fillRect(0, 0, 512, 200);
    g.strokeStyle = '#ffd447'; g.lineWidth = 10; g.strokeRect(10, 10, 492, 180);
    g.fillStyle = '#ffd447'; g.font = 'bold 58px sans-serif'; g.textAlign = 'center';
    g.fillText('₹10 LAKH / MO', 256, 118);
  });
  const salSign = new THREE.Mesh(new THREE.PlaneGeometry(1.1, 0.44), new THREE.MeshBasicMaterial({ map: salTex }));
  salSign.position.set(-0.62, 1.72, 0.35); scene.add(salSign);

  const warmLamp = new THREE.PointLight(0xffb454, 4.0, 8); warmLamp.position.set(-0.7, 1.8, 0.9); scene.add(warmLamp);
  const c = cam(38);

  return {
    scene, camera: c,
    update(lt, t) {
      const talk = Math.abs(Math.sin(t * 7)) * 0.4;
      guard.setMouth(talk);
      guard.setPose({
        chest: [Math.sin(t * 1.4) * 0.02, 0, 0],
        head: [t >= L(1, 4.5) ? -0.06 : 0.04, t >= L(1, 4.5) ? 0.32 : Math.sin(t) * 0.1, 0],
        lSh: [0.22, 0, 0.14], lEl: [-0.8, 0, 0], rSh: [0.25, 0, -0.14], rEl: [-0.9, 0, 0],
      });
      rulesCard.position.y = 1.36 + smooth(clamp((t - L(1, 4.2)) * 2.5)) * 0.18;
      salSign.visible = t < L(1, 4.5);
      const s = shake(t, 0.7, 1);
      place(c, [-0.15 + t * 0.06 + s[0], 1.52 + s[1], 2.95 - t * 0.06], [t >= L(1, 4.2) ? 0.35 : -0.1, 1.36, 0.25]);
      return { exposure: 1.05, bloom: 0.35 };
    }
  };
}

// Shot 1: Haunted 3rd Floor Corridor & Room 309 + Closed-Eye Guest
function shot1({ makeStage }) {
  const scene = makeStage({ shadowSize: 4.5, sunDir: [0, 5, 3], sun: 1.0 });
  setNightSky(scene);
  const M = materials();
  const hallFloor = new THREE.Mesh(new THREE.BoxGeometry(3.2, 0.1, 14), new THREE.MeshStandardMaterial({ color: 0x3b1218, roughness: 0.85 }));
  hallFloor.position.set(0, -0.05, -3); hallFloor.receiveShadow = true; scene.add(hallFloor);

  for (const s of [-1, 1]) {
    const wall = new THREE.Mesh(new THREE.BoxGeometry(0.15, 3.2, 14), new THREE.MeshStandardMaterial({ color: 0x262936, roughness: 0.9 }));
    wall.position.set(s * 1.6, 1.6, -3); scene.add(wall);
    for (let z = 0; z >= -9; z -= 3) {
      const door = new THREE.Mesh(new THREE.BoxGeometry(0.08, 2.2, 1.1), M.woodDark);
      door.position.set(s * 1.5, 1.1, z); scene.add(door);
    }
  }
  const p309Tex = paintTex(256, 128, g => {
    g.fillStyle = '#18181b'; g.fillRect(0, 0, 256, 128);
    g.strokeStyle = '#ffd447'; g.lineWidth = 8; g.strokeRect(8, 8, 240, 112);
    g.fillStyle = '#ff4d4d'; g.font = 'bold 68px monospace'; g.textAlign = 'center'; g.fillText('309', 128, 86);
  });
  const p309 = new THREE.Mesh(new THREE.PlaneGeometry(0.55, 0.28), new THREE.MeshBasicMaterial({ map: p309Tex }));
  p309.position.set(-1.44, 1.8, -3.0); p309.rotation.y = Math.PI / 2; scene.add(p309);

  const guest = makeHuman('archer');
  guest.root.position.set(0.35, 0, -4.5);
  scene.add(guest.root);
  const keyProp = new THREE.Mesh(new THREE.TorusGeometry(0.045, 0.012, 8, 16), M.rivet);
  scene.add(keyProp);

  const hallL = new THREE.PointLight(0xff4433, 3.2, 10); hallL.position.set(0, 2.5, -3.0); scene.add(hallL);
  const c = cam(40);

  return {
    scene, camera: c,
    update(lt, t) {
      guest.root.position.z = -4.8 + lt * 0.25;
      guest.setPose({
        chest: [0.05, 0, 0], head: [-0.08, 0, Math.sin(t * 2) * 0.04],
        rSh: [0.85, 0, -0.15], rEl: [-0.4, 0, 0],
        lHip: [Math.sin(t * 2.5) * 0.2, 0, 0], rHip: [-Math.sin(t * 2.5) * 0.2, 0, 0],
      });
      keyProp.position.set(0.58, 1.25, guest.root.position.z + 0.55);
      hallL.intensity = 2.8 + Math.sin(t * 16) * 0.6;
      const s = shake(t, 0.9, 2);
      place(c, [0.15 + s[0], 1.48 + s[1], 1.4 - lt * 0.35], [-0.35, 1.38, -3.4]);
      return { exposure: 0.95, bloom: 0.45 };
    }
  };
}

// Shot 2: 12:00 AM Clock & Reception Phone Call ("Bhaiya aap neeche kyun...")
function shot2({ makeStage }) {
  const scene = makeStage({ shadowSize: 3.0, sunDir: [-1, 4, 4], sun: 1.2 });
  setNightSky(scene);
  const M = materials();
  const guard = makeHuman('archer');
  guard.root.position.set(0.15, 0, -0.2);
  scene.add(guard.root);

  const desk = new THREE.Mesh(new THREE.BoxGeometry(2.2, 1.0, 0.75), M.woodDark);
  desk.position.set(0, 0.5, 0.42); scene.add(desk);

  // Vintage rotary phone prop on desk
  const phoneG = new THREE.Group();
  const base = new THREE.Mesh(new THREE.BoxGeometry(0.24, 0.12, 0.2), new THREE.MeshStandardMaterial({ color: 0x111115, roughness: 0.3 }));
  phoneG.add(base);
  const handset = new THREE.Mesh(new THREE.CapsuleGeometry(0.032, 0.19, 6, 12), new THREE.MeshStandardMaterial({ color: 0x09090b }));
  handset.rotation.z = Math.PI / 2; handset.position.set(0, 0.1, 0); phoneG.add(handset);
  phoneG.position.set(-0.34, 1.06, 0.42);
  scene.add(phoneG);

  // Glowing wall clock locked on 12:00
  const clockTex = paintTex(256, 256, g => {
    g.fillStyle = '#0f172a'; g.beginPath(); g.arc(128, 128, 120, 0, Math.PI * 2); g.fill();
    g.strokeStyle = '#ff4d4d'; g.lineWidth = 10; g.stroke();
    g.strokeStyle = '#ffffff'; g.lineWidth = 8;
    g.beginPath(); g.moveTo(128, 128); g.lineTo(128, 38); g.stroke();
    g.beginPath(); g.moveTo(128, 128); g.lineTo(128, 52); g.stroke();
    g.fillStyle = '#ff4d4d'; g.font = 'bold 42px monospace'; g.textAlign = 'center'; g.fillText('12:00', 128, 202);
  });
  const clock = new THREE.Mesh(new THREE.CircleGeometry(0.38, 32), new THREE.MeshBasicMaterial({ map: clockTex }));
  clock.position.set(-0.78, 1.88, -0.8); scene.add(clock);

  const ringGlow = glowSprite(0xff3b3b, 0.4); scene.add(ringGlow);
  const redL = new THREE.PointLight(0xff3333, 3.0, 6); redL.position.set(-0.4, 1.5, 0.8); scene.add(redL);
  const c = cam(34);

  return {
    scene, camera: c,
    update(lt, t) {
      const ringVib = lt < 1.8 ? Math.sin(t * 55) * 0.025 : 0;
      handset.position.y = 0.1 + Math.abs(ringVib);
      ringGlow.position.set(-0.34, 1.18, 0.45);
      ringGlow.material.opacity = lt < 2.0 ? 0.6 + 0.4 * Math.sin(t * 28) : 0.1;

      guard.setPose({
        chest: [-0.04, -0.15, 0],
        head: [-0.06, -0.25, -0.06],
      });
      if (lt >= 1.5) {
        ikArm(guard, 'l', V(-0.08, 1.52, -0.08), V(0.35, 1.25, 0.2), V(0, 0, 1));
      }
      const s = shake(t, 0.85, 3);
      place(c, [-0.55 + lt * 0.04 + s[0], 1.54 + s[1], 1.95 - lt * 0.05], [-0.15, 1.48, -0.1]);
      return { exposure: 1.0, bloom: 0.5, dof: { focus: 1.9, aperture: 0.0012, maxblur: 0.008 } };
    }
  };
}

// Shot 3: Slow-Mo Day 1 Twist + Red Ripple Overlay + Ghost Behind Guard
function shot3({ makeStage }) {
  const scene = makeStage({ shadowSize: 3.0, sunDir: [1, 4, 4], sun: 1.0 });
  setNightSky(scene);
  const guard = makeHuman('vest');
  guard.root.position.set(0, 0, 0);
  scene.add(guard.root);

  const ripple = guard.armor.plate ? rippleOverlay(guard.armor.plate) : null;
  const ghost = makeHuman('archer');
  ghost.root.position.set(-0.55, 0, -2.4);
  ghost.root.scale.setScalar(0.76);
  scene.add(ghost.root);

  const sp = sparks(55, { speed: 1.8, spread: 1.4, gravity: -1.5, color: [1, 0.22, 0.22], size: 0.025, seed: 309 });
  sp.position.set(0, 1.35, 0.15); scene.add(sp);
  const alarmL = new THREE.PointLight(0xff2222, 4.0, 8); alarmL.position.set(0, 1.8, 1.2); scene.add(alarmL);
  const c = cam(32);

  return {
    scene, camera: c,
    update(lt, t) {
      const k = smooth(clamp(lt / 2.8));
      guard.setMouth(0.85);
      guard.setPose({
        chest: [-0.08 * k, 0.08, 0],
        head: [-0.05, 0.12 * Math.sin(t * 2.2), 0],
        lSh: [0.35, 0, 0.3], lEl: [-0.6, 0, 0], rSh: [0.35, 0, -0.3], rEl: [-0.6, 0, 0],
      });
      if (ripple) {
        const u = ripple.material.uniforms;
        u.uCenter.value.set(0, 0.25, 0.14);
        u.uRadius.value = 0.04 + k * 0.9;
        u.uAmp.value = 0.95;
        u.uBlot.value = 0.35 * k;
        u.uTime.value = t;
      }
      sp.update(lt - 0.3);
      alarmL.intensity = 3.2 + 2.0 * Math.sin(t * 14);
      const s = shake(t, 1.25, 4);
      place(c, [0.45 * Math.sin(lt * 0.3) + s[0], 1.52 + s[1], 2.1 - k * 0.35], [0, 1.42, -0.25]);
      return { exposure: 1.05, bloom: 0.55 };
    }
  };
}

export const SHOTS = [
  { start: 0.0, end: tHall, build: shot0 },
  { start: tHall, end: tPhone, build: shot1 },
  { start: tPhone, end: tShock, build: shot2 },
  { start: tShock, end: DURATION, build: shot3 },
];
