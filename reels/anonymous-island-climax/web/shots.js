// ---------- The Anonymous Island (Climax / Part 1 Ending) — 9 Shots synced 1:1 to LINES[0..8] ----------
const HERO = { outfit: 'hoodie', shirtCol: '#d9382e', pantsCol: '#24304a', hair: 'messy', skin: '#f4c7a1' };
const HOST = { outfit: 'suit', shirtCol: '#171a24', tieCol: '#d42c3c', pantsCol: '#10131c', hair: 'boss', mustache: true, skin: '#efc098' };
const P = (base, extra) => Object.assign({}, base, extra);

const handheld = (t, a = 4) => shake(t * 0.35, a, 1, 2);
const L = idx => (typeof LINES !== 'undefined' && LINES[idx])
  ? LINES[idx]
  : { start: idx * 4.5, dur: 4.3, end: (idx + 1) * 4.5 };
const spanEnd = idx => (idx < 8 ? L(idx + 1).start : L(8).end + 0.65);

function drawMonitorFrame(ctx, cx, cy, w, h, borderCol = '#3b4a6e', title = '') {
  rrect(ctx, cx - w / 2, cy - h / 2, w, h, 24);
  fillStroke(ctx, '#0d121f', 8, borderCol);
  rrect(ctx, cx - w / 2 + 16, cy - h / 2 + 16, w - 32, h - 32, 14);
  fillStroke(ctx, '#080c16', 3, '#1f2942');
  if (title) cText(ctx, title, cx, cy - h / 2 + 46, 24, '#48e1ff', '#000', 0);
}

const SHOTS = [];

// 0 — L0: Gaze turns to the giant wall screen powering on
SHOTS.push({ start: L(0).start, end: spanEnd(0), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  const hh = handheld(t, 4);
  const cam = { x: 540 + hh[0], y: 920 + hh[1], z: 1 + p * 0.1, r: 0 };
  applyCam(ctx, cam, 0.12);
  drawSky(ctx, '#0b0e1a', '#191f34', -400, 1200);
  ctx.fillStyle = '#141829';
  ctx.fillRect(-1000, 1020, 3080, 1000);
  // giant wall screen powering up
  applyCam(ctx, cam, 0.85);
  const glow = kf(lt, [[0.2, 0.15], [0.7, 1, easeOut]]);
  drawMonitorFrame(ctx, 540, 560, 720, 440, glow > 0.5 ? '#48e1ff' : '#2a334d', 'LIVE FEED // WALL DISPLAY');
  if (glow > 0.25) {
    ctx.save();
    ctx.globalAlpha = glow;
    for (let y = 410; y < 740; y += 22) {
      ctx.fillStyle = 'rgba(72,225,255,0.08)';
      ctx.fillRect(205, y, 670, 6);
    }
    cText(ctx, 'ACCESSING ARCHIVE...', 540, 570, 34, '#48e1ff', '#000', 0);
    ctx.restore();
  }
  applyCam(ctx, cam, 1);
  drawPerson(ctx, P(HERO, {
    x: 290, y: 1200, s: 450,
    arms: { L: [0.3, -0.15], R: [0.4, -0.2] },
    face: { eyes: 'wide', look: [0.6, -0.6], mouth: 'o', browAng: -0.2 },
  }));
} });

// 1 — L1: Screen shows multiple photos of YOU
SHOTS.push({ start: L(1).start, end: spanEnd(1), tr: 'whip', draw(ctx, lt, t, dur) {
  const hh = handheld(t, 4);
  const cam = { x: 540 + hh[0], y: 920 + hh[1], z: 1.03 + clamp(lt / dur) * 0.08, r: 0 };
  applyCam(ctx, cam, 0.15);
  drawSunburst(ctx, 540, 640, t, '#161b2e', '#0c0f1c', 14, 0.03);
  applyCam(ctx, cam, 1);
  drawMonitorFrame(ctx, 540, 660, 760, 540, '#ff4d5e', 'MATCH FOUND // SURVEILLANCE');
  const cards = [[-205, -20, 'IMG_01'], [0, -20, 'IMG_02'], [205, -20, 'IMG_03']];
  cards.forEach(([dx, dy, lbl], idx) => {
    const pop = kf(lt, [[idx * 0.25, 0.6], [idx * 0.25 + 0.28, 1, backOut]]);
    ctx.save();
    ctx.translate(540 + dx, 680 + dy);
    ctx.scale(pop, pop);
    rrect(ctx, -88, -140, 176, 260, 12);
    fillStroke(ctx, '#1b243b', 4, '#ff4d5e');
    drawPerson(ctx, P(HERO, { x: 0, y: 85, s: 175, face: { eyes: 'normal', mouth: 'serious' }, shadow: false }));
    cText(ctx, lbl, 0, 102, 20, '#ffd84d', '#000', 0);
    ctx.restore();
  });
} });

// 2 — L2: Childhood photos, Family photos, and Unshared Private photos
SHOTS.push({ start: L(2).start, end: spanEnd(2), tr: 'whip', draw(ctx, lt, t, dur) {
  const hh = handheld(t, 3);
  const cam = { x: 540 + hh[0], y: 930 + hh[1], z: 1 + clamp(lt / dur) * 0.07, r: 0 };
  applyCam(ctx, cam, 0.15);
  drawSky(ctx, '#101424', '#1d1930', -400, 1200);
  applyCam(ctx, cam, 1);
  const stage = lt < dur * 0.34 ? 0 : (lt < dur * 0.66 ? 1 : 2);
  // Polaroid card center
  const pop = kf(lt, [[0, 0.8], [0.25, 1, backOut]]);
  ctx.save(); ctx.translate(540, 670); ctx.scale(pop, pop);
  rrect(ctx, -260, -300, 520, 600, 22);
  fillStroke(ctx, '#f6f3eb', 8, '#1b1d28');
  rrect(ctx, -225, -265, 450, 420, 12);
  fillStroke(ctx, stage === 2 ? '#21111a' : '#2a3b5c', 4);
  if (stage === 0) {
    // Childhood photo
    drawPerson(ctx, P(HERO, { x: 0, y: 120, s: 330, shirtCol: '#3897f0', face: { eyes: 'wide', mouth: 'grin' }, shadow: false }));
    cText(ctx, 'CHILDHOOD_04.JPG', 0, 220, 32, '#1f2330', '#fff', 0);
  } else if (stage === 1) {
    // Family photo
    drawPerson(ctx, P(HERO, { x: -120, y: 115, s: 250, outfit: 'suit', shirtCol: '#3b486b', hair: 'slick', face: { mouth: 'smile' }, shadow: false }));
    drawPerson(ctx, P(HERO, { x: 120, y: 115, s: 245, outfit: 'staff', shirtCol: '#c44d8a', hair: 'bob', face: { mouth: 'smile' }, shadow: false }));
    drawPerson(ctx, P(HERO, { x: 0, y: 130, s: 210, face: { mouth: 'grin' }, shadow: false }));
    cText(ctx, 'FAMILY_HOME.JPG', 0, 220, 32, '#1f2330', '#fff', 0);
  } else {
    // Private / never shared file
    rrect(ctx, -120, -140, 240, 175, 18);
    fillStroke(ctx, '#ff3848', 5);
    cText(ctx, 'PRIVATE', 0, -52, 42, '#fff', '#000', 0);
    cText(ctx, 'NEVER SHARED', 0, 90, 34, '#ff6b78', '#000', 0);
    cText(ctx, 'SECRET_FILES.ZIP', 0, 220, 32, '#b81d2c', '#fff', 0);
  }
  ctx.restore();
} });

// 3 — L3: Hero panics & asks the man how he got all this
SHOTS.push({ start: L(3).start, end: spanEnd(3), tr: 'whip', draw(ctx, lt, t, dur) {
  const hh = handheld(t, 6);
  const cam = { x: 540 + hh[0], y: 920 + hh[1], z: 1.02 + clamp(lt / dur) * 0.08, r: Math.sin(t * 6) * 0.006 };
  applyCam(ctx, cam, 0.15);
  drawSunburst(ctx, 540, 700, t, '#241421', '#140b14', 14, 0.04);
  applyCam(ctx, cam, 1);
  drawPerson(ctx, P(HERO, {
    x: 420, y: 1190, s: 520,
    arms: { L: [1.4, -0.5], R: [2.2, -0.4] },
    face: { eyes: 'wide', look: [0.5, -0.2], mouth: 'talk', t, browAng: -0.3 },
  }));
  sweat(ctx, 250, 770 + (lt * 30) % 25, 36, 0.9);
  const qSc = kf(lt, [[0.2, 0.6], [0.45, 1, backOut]]);
  ctx.save(); ctx.translate(770, 560); ctx.scale(qSc, qSc);
  rrect(ctx, -165, -62, 330, 124, 24);
  fillStroke(ctx, '#141724', 6, '#ff4d5e');
  cText(ctx, 'HOW?!', 0, 2, 54, '#ff4d5e', '#000', 0);
  ctx.restore();
} });

// 4 — L4: Host only smiles and says "Your first test is about to begin"
SHOTS.push({ start: L(4).start, end: spanEnd(4), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  const hh = handheld(t, 3);
  const cam = { x: 540 + hh[0], y: 880 + hh[1], z: 1.05 + p * 0.15, r: 0 };
  applyCam(ctx, cam, 0.15);
  drawSky(ctx, '#070810', '#191424', -400, 1200);
  // cold red-gold spotlight
  applyCam(ctx, cam, 0.5);
  ctx.beginPath();
  ctx.moveTo(450, -100); ctx.lineTo(630, -100);
  ctx.lineTo(940, 1260); ctx.lineTo(140, 1260);
  ctx.closePath();
  const sg = ctx.createLinearGradient(540, 0, 540, 1250);
  sg.addColorStop(0, 'rgba(255,95,95,0.28)');
  sg.addColorStop(1, 'rgba(255,60,80,0.02)');
  ctx.fillStyle = sg;
  ctx.fill();
  applyCam(ctx, cam, 1);
  drawPerson(ctx, P(HOST, {
    x: 540, y: 1230, s: 600,
    arms: { L: [0.22, -0.1], R: [1.1, -0.7] },
    face: { eyes: 'squint', mouth: lt < dur * 0.45 ? 'smirk' : 'talk', t, browAng: 0.22 },
    shadow: false,
  }));
  const sc = kf(lt, [[0.8, 0.6], [1.1, 1, backOut]]);
  if (sc > 0.05) {
    ctx.save(); ctx.translate(540, 340); ctx.scale(sc, sc);
    rrect(ctx, -230, -48, 460, 96, 22);
    fillStroke(ctx, 'rgba(18,12,20,0.92)', 5, '#ffd84d');
    cText(ctx, 'TEST #1 STARTING', 0, 2, 36, '#ffd84d', '#000', 0);
    ctx.restore();
  }
} });

// 5 — L5: All doors lock automatically + SUBJECT NUMBER 13 – EXPERIMENT INITIATED
SHOTS.push({ start: L(5).start, end: spanEnd(5), tr: 'whip', draw(ctx, lt, t, dur) {
  const slam = kf(lt, [[0, 0], [0.42, 1, easeIn]]);
  const shk = (lt > 0.42 && lt < 0.72) ? shake(t * 8, 16, 2, 5) : [0, 0];
  const cam = { x: 540 + shk[0], y: 940 + shk[1], z: 1 + clamp(lt / dur) * 0.06, r: 0 };
  applyCam(ctx, cam, 0.15);
  drawSky(ctx, '#090b12', '#17111c', -400, 1200);
  // heavy blast doors slamming together
  applyCam(ctx, cam, 0.8);
  const gap = lerp(340, 0, slam);
  rrect(ctx, -80 - gap, 220, 620, 920, 8);
  fillStroke(ctx, '#262d3d', 8, '#10131c');
  rrect(ctx, 540 + gap, 220, 620, 920, 8);
  fillStroke(ctx, '#262d3d', 8, '#10131c');
  // warning stripe & lock bar
  if (slam > 0.95) {
    rrect(ctx, 360, 320, 360, 84, 18);
    fillStroke(ctx, '#b81826', 6);
    cText(ctx, 'DOORS LOCKED', 540, 363, 34, '#fff', '#000', 0);
  }
  // Giant terminal message box
  applyCam(ctx, cam, 1);
  const msgSc = kf(lt, [[1.3, 0.6], [1.65, 1, backOut]]);
  if (msgSc > 0.05) {
    ctx.save(); ctx.translate(540, 670); ctx.scale(msgSc, msgSc);
    rrect(ctx, -400, -145, 800, 290, 26);
    fillStroke(ctx, 'rgba(10,12,20,0.95)', 7, '#ff3848');
    cText(ctx, 'SUBJECT NUMBER 13', 0, -45, 50, '#ffd84d', '#000', 0);
    cText(ctx, 'EXPERIMENT INITIATED.', 0, 48, 44, '#ff4d5e', '#000', 0);
    ctx.restore();
  }
} });

// 6 — L6: Not here for a trip, but part of a dangerous experiment
SHOTS.push({ start: L(6).start, end: spanEnd(6), tr: 'whip', draw(ctx, lt, t, dur) {
  const hh = handheld(t, 4);
  const cam = { x: 540 + hh[0], y: 940 + hh[1], z: 1 + clamp(lt / dur) * 0.08, r: 0 };
  applyCam(ctx, cam, 0.15);
  drawSunburst(ctx, 540, 680, t, '#241019', '#12080d', 16, 0.05);
  applyCam(ctx, cam, 1);
  // Left crossed-out vacation icon
  ctx.save(); ctx.translate(290, 660);
  rrect(ctx, -160, -200, 320, 400, 24);
  fillStroke(ctx, '#1b2234', 6, '#394666');
  drawPalmTree(ctx, 0, 120, 170, 0.25, t, false);
  circle(ctx, 0, -10, 95);
  ctx.lineWidth = 16; ctx.strokeStyle = '#ff3848'; ctx.stroke();
  line(ctx, -65, -75, 65, 55, 16, '#ff3848');
  cText(ctx, 'NO VACATION', 0, 155, 28, '#ff707d', '#000', 0);
  ctx.restore();
  // Right danger biohazard / experiment chamber
  ctx.save(); ctx.translate(790, 660);
  rrect(ctx, -160, -200, 320, 400, 24);
  fillStroke(ctx, '#261118', 6, '#ff3848');
  // glowing test capsule
  rrect(ctx, -65, -135, 130, 220, 50);
  fillStroke(ctx, 'rgba(255,56,72,0.22)', 5, '#ff4d5e');
  cText(ctx, '!', 0, -25, 92, '#ffd84d', '#000', 0);
  cText(ctx, 'EXPERIMENT', 0, 155, 28, '#ffd84d', '#000', 0);
  ctx.restore();
} });

// 7 — L7: What experiment? What happened to the 12 people before you?
SHOTS.push({ start: L(7).start, end: spanEnd(7), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  const hh = handheld(t, 4);
  const cam = { x: 540 + hh[0], y: 920 + hh[1], z: 1 + p * 0.1, r: 0 };
  applyCam(ctx, cam, 0.15);
  drawSky(ctx, '#090b15', '#15192b', -400, 1200);
  applyCam(ctx, cam, 0.8);
  // 12 ghostly silhouettes fading in dark fog
  for (let i = 0; i < 6; i++) {
    const fade = 0.25 + 0.15 * Math.sin(t * 2 + i);
    drawPerson(ctx, P(HERO, { x: 165 + i * 150, y: 760, s: 220, sil: '#1b2238', alpha: fade, shadow: false }));
    drawPerson(ctx, P(HERO, { x: 130 + i * 164, y: 970, s: 255, sil: '#232c47', alpha: fade + 0.1, shadow: false }));
  }
  applyCam(ctx, cam, 1);
  const qSc = kf(lt, [[0.3, 0.7], [0.6, 1, backOut]]);
  ctx.save(); ctx.translate(540, 390); ctx.scale(qSc, qSc);
  rrect(ctx, -280, -64, 560, 128, 28);
  fillStroke(ctx, 'rgba(13,16,28,0.92)', 6, '#48e1ff');
  cText(ctx, 'WHAT HAPPENED TO THE 12?', 0, 2, 32, '#48e1ff', '#000', 0);
  ctx.restore();
  cText(ctx, '?', 230, 560 + Math.sin(t * 3) * 12, 110, '#ffd84d', '#090b15', 10);
  cText(ctx, '?', 850, 620 + Math.cos(t * 2.5) * 12, 110, '#ff4d5e', '#090b15', 10);
} });

// 8 — L8: CTA — Comment your guess & Follow for Part 2!
SHOTS.push({ start: L(8).start, end: spanEnd(8), tr: 'cut', draw(ctx, lt, t, dur) {
  const hh = handheld(t, 3);
  const cam = { x: 540 + hh[0], y: 940 + hh[1], z: 1 + clamp(lt / dur) * 0.08, r: 0 };
  applyCam(ctx, cam, 0.15);
  drawSunburst(ctx, 540, 620, t, '#1a2038', '#0c0f1d', 16, 0.05);
  applyCam(ctx, cam, 1);
  const p1 = kf(lt, [[0, 0.7], [0.3, 1, backOut]]);
  ctx.save(); ctx.translate(540, 440); ctx.scale(p1, p1);
  rrect(ctx, -340, -76, 680, 152, 34);
  fillStroke(ctx, '#141a2e', 6, '#ffd84d');
  cText(ctx, 'COMMENT YOUR GUESS', 0, 2, 42, '#ffd84d', '#000', 0);
  ctx.restore();

  const p2 = kf(lt, [[0.35, 0.7], [0.68, 1, backOut]]);
  const pulse = 1 + 0.03 * Math.sin(t * 6);
  ctx.save(); ctx.translate(540, 660); ctx.scale(p2 * pulse, p2 * pulse);
  rrect(ctx, -310, -70, 620, 140, 34);
  fillStroke(ctx, '#d92b3a', 6, '#ffffff');
  cText(ctx, 'FOLLOW FOR PART 2', 0, 2, 42, '#ffffff', '#000', 0);
  ctx.restore();

  drawPerson(ctx, P(HERO, {
    x: 540, y: 1200, s: 390,
    arms: { L: [0.35, -0.15], R: [2.1, -0.4] },
    face: { eyes: 'wide', look: [0, -0.2], mouth: 'o' },
  }));
} });
