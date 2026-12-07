import * as THREE from 'three';
import { makeHuman } from './human.js';
import { sparks, glowSprite } from './props.js';
import { materials } from './materials.js';
import { smooth, clamp, V, cam, place, shake, ikArm } from './anim.js';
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
    const clean = c.t.replace(/[^\p{L}\p{M}\p{N}?!%:\-$ ]/gu, '').trim();
    return [c.s, clean, endT];
  }).filter(x => x[1]);
})();

const tLily = L(3, 14.0);
const tHosp = L(5, 22.5);
const tBox = L(7, 32.0);
export const FADES = [
  [tLily - 0.14, tLily, tLily + 0.08, tLily + 0.22],
  [tHosp - 0.14, tHosp, tHosp + 0.08, tHosp + 0.22],
  [tBox - 0.14, tBox, tBox + 0.08, tBox + 0.22],
];

function paintTex(w, h, fn) {
  const cv = document.createElement('canvas'); cv.width = w; cv.height = h;
  fn(cv.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace;
  return t;
}

function buildWoodenBox(M) {
  const g = new THREE.Group();
  const base = new THREE.Mesh(new THREE.BoxGeometry(0.38, 0.16, 0.26), M.wood);
  base.castShadow = true; g.add(base);
  const band = new THREE.Mesh(new THREE.BoxGeometry(0.39, 0.03, 0.27), M.rivet);
  band.position.y = 0.02; g.add(band);
  const lidG = new THREE.Group(); lidG.position.set(0, 0.08, -0.13);
  const lid = new THREE.Mesh(new THREE.BoxGeometry(0.38, 0.06, 0.26), M.woodDark);
  lid.position.set(0, 0.03, 0.13); lid.castShadow = true; lidG.add(lid);
  g.add(lidG);
  g.lid = lidG;
  return g;
}

// Shot 0: $80M Blackwood Marble Mansion & Cold Siblings Alexander/Ethan/Victoria
function shot0({ makeStage }) {
  const scene = makeStage({ shadowSize: 4.5, sunDir: [-3, 7, 5], sun: 2.2 });
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(24, 24), new THREE.MeshStandardMaterial({ color: 0xe6e0d4, roughness: 0.5 }));
  floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; scene.add(floor);

  // Mansion marble pillars behind
  const pillarM = new THREE.MeshStandardMaterial({ color: 0xf4efe6, roughness: 0.35 });
  for (const x of [-1.8, -0.6, 0.6, 1.8]) {
    const col = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.19, 3.6, 16), pillarM);
    col.position.set(x, 1.8, -2.5); col.castShadow = true; scene.add(col);
  }
  const crestTex = paintTex(512, 160, g => {
    g.fillStyle = '#0f172a'; g.fillRect(0, 0, 512, 160);
    g.strokeStyle = '#ffd447'; g.lineWidth = 8; g.strokeRect(8, 8, 496, 144);
    g.fillStyle = '#ffd447'; g.font = 'bold 42px sans-serif'; g.textAlign = 'center';
    g.fillText('$80M BLACKWOOD ESTATE', 256, 94);
  });
  const crest = new THREE.Mesh(new THREE.PlaneGeometry(2.6, 0.8), new THREE.MeshBasicMaterial({ map: crestTex }));
  crest.position.set(0, 2.7, -2.35); scene.add(crest);

  const richard = makeHuman('archer'); richard.root.position.set(-0.55, 0, -0.3); richard.root.rotation.y = 0.25; scene.add(richard.root);
  const you = makeHuman('archer'); you.root.position.set(0.35, 0, 0.25); you.root.rotation.y = -0.35; scene.add(you.root);
  const alex = makeHuman('archer'); alex.root.position.set(-1.3, 0, 0.6); alex.root.rotation.y = 0.8; scene.add(alex.root);
  const ethan = makeHuman('archer'); ethan.root.position.set(1.2, 0, 0.7); ethan.root.rotation.y = -0.8; scene.add(ethan.root);

  const c = cam(38);
  return {
    scene, camera: c,
    update(lt, t) {
      const talk = Math.abs(Math.sin(t * 7)) * 0.35;
      richard.setMouth(talk);
      richard.setPose({ chest: [0.02, 0, 0], lSh: [0.2, 0, 0.25], rSh: [0.25, 0, -0.25] });
      you.setPose({ chest: [0.04, 0, 0], head: [0.06, -0.15, 0], lSh: [0.1, 0, 0.14], rSh: [0.1, 0, -0.14] });
      alex.setPose({ lSh: [0.6, 0, 0.3], rSh: [0.6, 0, -0.3], head: [0, -0.45, 0] });
      ethan.setPose({ lSh: [0.6, 0, 0.3], rSh: [0.6, 0, -0.3], head: [0, 0.45, 0] });
      const kSib = smooth(clamp((t - L(2, 9.0)) / 1.5));
      alex.root.visible = ethan.root.visible = t > L(2, 9.0) - 0.5;
      const s = shake(t, 0.75, 1);
      place(c, [0.15 * kSib + s[0], 1.58 + s[1], 4.2 - lt * 0.08], [0, 1.38, -0.4]);
      return { exposure: 1.08, bloom: 0.28 };
    }
  };
}

// Shot 1: Hero & Little Sister Lily Bicycle Lawn Bond
function shot1({ makeStage }) {
  const scene = makeStage({ shadowSize: 4.0, sunDir: [4, 7, 5], sun: 2.3 });
  const lawn = new THREE.Mesh(new THREE.PlaneGeometry(24, 24), new THREE.MeshStandardMaterial({ color: 0x4ca65c, roughness: 0.9 }));
  lawn.rotation.x = -Math.PI / 2; lawn.receiveShadow = true; scene.add(lawn);

  const lily = makeHuman('archer'); lily.root.scale.setScalar(0.66); scene.add(lily.root);
  const hero = makeHuman('archer'); scene.add(hero.root);

  // Clean 3D Bicycle under Lily
  const bike = new THREE.Group();
  const wheelGeo = new THREE.TorusGeometry(0.24, 0.03, 10, 24);
  const wheelMat = new THREE.MeshStandardMaterial({ color: 0x1e293b });
  const frameMat = new THREE.MeshStandardMaterial({ color: 0xff5b7f, metalness: 0.5, roughness: 0.3 });
  const fw = new THREE.Mesh(wheelGeo, wheelMat); fw.position.set(0.36, 0.24, 0);
  const rw = new THREE.Mesh(wheelGeo, wheelMat); rw.position.set(-0.36, 0.24, 0);
  const bar = new THREE.Mesh(new THREE.CylinderGeometry(0.025, 0.025, 0.72, 10), frameMat);
  bar.rotation.z = Math.PI / 2; bar.position.set(0, 0.48, 0);
  bike.add(fw, rw, bar);
  scene.add(bike);

  const c = cam(38);
  return {
    scene, camera: c,
    update(lt, t) {
      const rideX = -1.1 + lt * 0.32;
      bike.position.set(rideX, 0, 0.3);
      fw.rotation.z = rw.rotation.z = -lt * 4.5;
      lily.root.position.set(rideX, 0.28, 0.3); lily.root.rotation.y = Math.PI / 2;
      lily.setMouth(0.45);
      lily.setPose({ lSh: [0.9, 0, 0.1], rSh: [0.9, 0, -0.1], lHip: [-0.4, 0, 0], rHip: [-0.4, 0, 0] });

      hero.root.position.set(rideX - 0.55, 0, -0.05); hero.root.rotation.y = Math.PI / 2;
      const w = Math.sin(t * 7) * 0.35;
      hero.setMouth(0.3);
      hero.setPose({
        lHip: [w, 0, 0], rHip: [-w, 0, 0],
        lSh: [0.65, 0, 0.15], rSh: [0.65, 0, -0.15],
      });
      const s = shake(t, 0.7, 2);
      place(c, [rideX + 0.2 + s[0], 1.42 + s[1], 3.1], [rideX, 1.05, 0.2]);
      return { exposure: 1.1, bloom: 0.25 };
    }
  };
}

// Shot 2: 20 Years Later Hospital Vigil -> Richard Hands Wooden Box Before Passing
function shot2({ makeStage }) {
  const scene = makeStage({ shadowSize: 3.5, sunDir: [2, 6, 3], sun: 1.1 });
  const u = scene.userData.sky.material.uniforms;
  u.top.value.set(0x0f172a); u.mid.value.set(0x1e293b); u.horizon.value.set(0x334155); u.floorC.value.set(0x141b28);
  const M = materials();

  const floor = new THREE.Mesh(new THREE.PlaneGeometry(14, 14), new THREE.MeshStandardMaterial({ color: 0xcbd5e1, roughness: 0.7 }));
  floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; scene.add(floor);

  // Hospital bed + Richard lying down
  const bed = new THREE.Mesh(new THREE.BoxGeometry(1.9, 0.55, 1.0), new THREE.MeshStandardMaterial({ color: 0xe2e8f0, roughness: 0.5 }));
  bed.position.set(-0.3, 0.28, -0.2); bed.castShadow = true; bed.receiveShadow = true; scene.add(bed);
  const richard = makeHuman('archer');
  richard.root.rotation.set(0, 0, Math.PI / 2);
  richard.root.position.set(-1.0, 0.62, -0.2);
  scene.add(richard.root);

  const hero = makeHuman('archer');
  hero.root.position.set(0.35, 0, 0.65); hero.root.rotation.y = -2.4;
  scene.add(hero.root);

  const box = buildWoodenBox(M);
  scene.add(box);
  const boxGlow = glowSprite(0xffd447, 0.35); scene.add(boxGlow);
  const monL = new THREE.PointLight(0x38bdf8, 2.5, 6); monL.position.set(-1.3, 1.5, -0.6); scene.add(monL);
  const c = cam(36);

  return {
    scene, camera: c,
    update(lt, t) {
      const kPass = smooth(clamp((t - L(6, 26.5)) / 2.2));
      hero.setPose({
        chest: [0.35, 0, 0], head: [0.22, -0.2, 0],
        lSh: [0.7, 0, 0.2], lEl: [-0.8, 0, 0], rSh: [0.7, 0, -0.2], rEl: [-0.8, 0, 0],
      });
      box.position.set(-0.2 + kPass * 0.45, 0.85 + kPass * 0.15, 0.1 + kPass * 0.25);
      box.rotation.y = lt * 0.3;
      boxGlow.position.copy(box.position);
      boxGlow.material.opacity = 0.25 + kPass * 0.35;
      const s = shake(t, 0.7, 3);
      place(c, [0.4 + s[0], 1.55 + s[1], 2.5 - kPass * 0.45], [-0.15, 0.85, 0.0]);
      return { exposure: 0.98, bloom: 0.42, dof: { focus: 2.3, aperture: 0.0014, maxblur: 0.008 } };
    }
  };
}

// Shot 3: $4 Billion Will Reading & Mysterious Wooden Box Opens Amid Family Laughter
function shot3({ makeStage }) {
  const scene = makeStage({ shadowSize: 3.5, sunDir: [0, 6, 4], sun: 1.8 });
  const M = materials();
  const table = new THREE.Mesh(new THREE.BoxGeometry(2.8, 0.78, 1.3), M.woodDark);
  table.position.set(0, 0.39, 0.1); table.castShadow = true; table.receiveShadow = true; scene.add(table);

  const billTex = paintTex(512, 220, g => {
    g.fillStyle = '#0f172a'; g.fillRect(0, 0, 512, 220);
    g.strokeStyle = '#ffd447'; g.lineWidth = 10; g.strokeRect(10, 10, 492, 200);
    g.fillStyle = '#ffd447'; g.font = 'bold 40px sans-serif'; g.textAlign = 'center';
    g.fillText('WILL: $4 BILLION', 256, 86);
    g.fillStyle = '#ff4d4d'; g.font = 'bold 34px monospace';
    g.fillText('YOUR SHARE: $0', 256, 152);
  });
  const bill = new THREE.Mesh(new THREE.PlaneGeometry(1.5, 0.65), new THREE.MeshBasicMaterial({ map: billTex }));
  bill.position.set(0, 1.9, -0.8); scene.add(bill);

  // Sibling trio behind table mocking & laughing
  const sib1 = makeHuman('archer'); sib1.root.position.set(-0.75, 0, -0.55); scene.add(sib1.root);
  const sib2 = makeHuman('archer'); sib2.root.position.set(0.0, 0, -0.62); scene.add(sib2.root);
  const sib3 = makeHuman('archer'); sib3.root.position.set(0.75, 0, -0.55); scene.add(sib3.root);

  const box = buildWoodenBox(M);
  box.position.set(0, 0.86, 0.25); box.scale.setScalar(1.35);
  scene.add(box);
  const sp = sparks(65, { speed: 1.6, spread: 1.3, gravity: 0.4, color: [1, 0.85, 0.3], size: 0.025, seed: 4000 });
  sp.position.set(0, 0.98, 0.25); scene.add(sp);
  const boxL = new THREE.PointLight(0xffd447, 0, 5); boxL.position.set(0, 1.35, 0.35); scene.add(boxL);
  const c = cam(34);

  return {
    scene, camera: c,
    update(lt, t) {
      const kOpen = smooth(clamp((t - L(9, 41.0)) / 1.4));
      box.lid.rotation.x = -kOpen * 2.05;
      boxL.intensity = kOpen * 5.0;
      sp.update(kOpen > 0.1 ? (t - L(9, 41.0)) : -1);

      const laugh = t >= L(9, 41.0) ? Math.abs(Math.sin(t * 14)) * 0.85 : 0.1;
      [sib1, sib2, sib3].forEach((s, i) => {
        s.setMouth(laugh);
        s.setPose({
          chest: [laugh * -0.08, 0, 0],
          head: [-laugh * 0.15, (i - 1) * -0.15, 0],
          lSh: [0.3, 0, 0.18], rSh: [0.3, 0, -0.18],
        });
      });

      const sh = shake(t, 0.85, 4);
      place(c, [sh[0], 1.48 - kOpen * 0.15 + sh[1], 2.75 - kOpen * 0.9], [0, 1.05 - kOpen * 0.1, 0.15]);
      return { exposure: 1.05, bloom: 0.35 + kOpen * 0.45 };
    }
  };
}

export const SHOTS = [
  { start: 0.0, end: tLily, build: shot0 },
  { start: tLily, end: tHosp, build: shot1 },
  { start: tHosp, end: tBox, build: shot2 },
  { start: tBox, end: DURATION, build: shot3 },
];
