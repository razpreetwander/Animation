// ---------- The Anonymous Island (Part 1) — 13 Shots synced 1:1 to LINES[0..12] ----------
const HERO = { outfit: 'hoodie', shirtCol: '#d9382e', pantsCol: '#24304a', hair: 'messy', skin: '#f4c7a1' };
const GUARD = { outfit: 'suit', shirtCol: '#1f2330', pantsCol: '#141720', hair: 'slick', glasses: true, skin: '#ecc098' };
const STAFF = { outfit: 'staff', shirtCol: '#f4f7fb', tieCol: '#18889e', pantsCol: '#222b3d', hair: 'parted', skin: '#f2c49c' };
const HOST = { outfit: 'suit', shirtCol: '#171a24', tieCol: '#d42c3c', pantsCol: '#10131c', hair: 'boss', mustache: true, skin: '#efc098' };
const P = (base, extra) => Object.assign({}, base, extra);

const handheld = (t, a = 4) => shake(t * 0.35, a, 1, 2);
const L = idx => (typeof LINES !== 'undefined' && LINES[idx])
  ? LINES[idx]
  : { start: idx * 4.5, dur: 4.3, end: (idx + 1) * 4.5 };
const spanEnd = idx => (idx < 12 ? L(idx + 1).start : L(12).end + 0.65);

const SHOTS = [];

// 0 — L0: Mysterious Island + Very Little Info on the Internet
SHOTS.push({ start: L(0).start, end: spanEnd(0), tr: 'whip', draw(ctx, lt, t, dur) {
  const hh = handheld(t, 4);
  const cam = { x: 540 + hh[0], y: 920 + hh[1], z: 1 + clamp(lt / dur) * 0.08, r: Math.sin(t * 0.4) * 0.008 };
  applyCam(ctx, cam, 0.1);
  drawSky(ctx, '#091124', '#1a385e', -400, 1100);
  drawNightStars(ctx, t, 11, 55);
  applyCam(ctx, cam, 0.35);
  for (let i = 0; i < 3; i++) {
    const p = ((t * 0.45 + i * 0.33) % 1);
    circle(ctx, 540, 740, 120 + p * 440);
    ctx.strokeStyle = `rgba(72,225,255,${(1 - p) * 0.42})`;
    ctx.lineWidth = 4;
    ctx.stroke();
  }
  drawIslandSilhouette(ctx, 540, 890, 1.05, t, true);
  applyCam(ctx, cam, 0.55);
  drawSea(ctx, 880, t, 1500, ['#1a4f70', '#0f304d', '#091b30']);
  // Top title pill
  applyCam(ctx, cam, 0.85);
  const bSc = kf(lt, [[0, 0.7], [0.3, 1, backOut]]);
  ctx.save(); ctx.translate(540, 310); ctx.scale(bSc, bSc);
  rrect(ctx, -280, -40, 560, 80, 40);
  fillStroke(ctx, 'rgba(13,22,42,0.9)', 4, '#48e1ff');
  cText(ctx, 'THE ANONYMOUS ISLAND', 0, 1, 29, '#48e1ff', '#000', 0);
  ctx.restore();
  // Mid-shot transition into Search "NO PUBLIC DATA" overlay for second half of L0
  const searchIn = kf(lt, [[dur * 0.48, 0], [dur * 0.58, 1, backOut]]);
  if (searchIn > 0.02) {
    ctx.save();
    ctx.translate(540, 620);
    ctx.scale(0.84 * searchIn, 0.84 * searchIn);
    drawSearchCard(ctx, 0, 0, Math.max(0, lt - dur * 0.48), t);
    ctx.restore();
  }
  applyCam(ctx, cam, 1);
  const blink = (lt > 2.2 && lt < 2.34) ? 1 : 0;
  drawPerson(ctx, P(HERO, {
    x: 270, y: 1210, s: 470, bob: Math.sin(t * 2.5) * 0.005,
    arms: { L: [0.3, -0.15], R: { ik: [0.22, -0.78], bend: -1 } },
    face: { eyes: 'wide', look: [0.5, -0.2], blink, mouth: 'o', browAng: -0.2 },
    shadow: false,
  }));
} });

// 1 — L1: Private Island, Permission Only for Selected People
SHOTS.push({ start: L(1).start, end: spanEnd(1), tr: 'whip', draw(ctx, lt, t, dur) {
  const hh = handheld(t, 3);
  const cam = { x: 540 + hh[0], y: 940 + hh[1], z: 1 + clamp(lt / dur) * 0.07, r: 0 };
  applyCam(ctx, cam, 0.15);
  drawSunburst(ctx, 540, 640, t, '#2b2042', '#171128', 14, 0.05);
  applyCam(ctx, cam, 0.7);
  for (const px of [180, 900]) {
    rrect(ctx, px - 14, 720, 28, 320, 8);
    fillStroke(ctx, '#e8b63a', 5);
    circle(ctx, px, 710, 26);
    fillStroke(ctx, '#ffd85e', 5);
  }
  ctx.beginPath();
  ctx.moveTo(180, 760);
  ctx.quadraticCurveTo(540, 860, 900, 760);
  ctx.lineWidth = 22;
  ctx.strokeStyle = '#a81e2c';
  ctx.lineCap = 'round';
  ctx.stroke();
  applyCam(ctx, cam, 1);
  drawVIPPass(ctx, 540, 650, lt, t);
  if (lt > 0.4) {
    sparkle(ctx, 290, 450, 44 * Math.abs(Math.sin(t * 3)), 0.85);
    sparkle(ctx, 790, 810, 38 * Math.abs(Math.cos(t * 2.7)), 0.85);
  }
} });

// 2 — L2: Register Your Name -> Receive Golden Invitation
SHOTS.push({ start: L(2).start, end: spanEnd(2), tr: 'whip', draw(ctx, lt, t, dur) {
  const hh = handheld(t, 3);
  const cam = { x: 540 + hh[0], y: 940 + hh[1], z: 1 + clamp(lt / dur) * 0.05, r: 0 };
  applyCam(ctx, cam, 0.15);
  drawSunburst(ctx, 540, 700, t, '#182b47', '#0e192b', 16, -0.04);
  applyCam(ctx, cam, 1);
  const split = dur * 0.48;
  if (lt < split) {
    drawPhoneRegister(ctx, 540, 700, lt, t);
  } else {
    const lt2 = lt - split;
    drawGoldenEnvelope(ctx, 540, 740, lt2, t);
    sparkle(ctx, 290, 560, 55 * clamp(lt2 / 0.4), 0.9);
    sparkle(ctx, 800, 540, 48 * clamp(lt2 / 0.5), 0.9);
  }
} });

// 3 — L3: Luxury Boat Journey to the Island
SHOTS.push({ start: L(3).start, end: spanEnd(3), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  const hh = handheld(t, 4);
  const cam = { x: 540 + hh[0], y: 920 + hh[1], z: 1 + p * 0.08, r: 0 };
  applyCam(ctx, cam, 0.08);
  drawSky(ctx, '#2fa4eb', '#d7f3ff', -400, 1000);
  drawSun(ctx, 840, 290, 85, t, 1.15);
  applyCam(ctx, cam, 0.15);
  drawCloud(ctx, 200 + t * 18, 360, 105, 1);
  drawCloud(ctx, 760 + t * 12, 460, 82, 2);
  applyCam(ctx, cam, 0.35);
  drawIslandSilhouette(ctx, 820, 760, 0.42 + p * 0.18, t, false);
  applyCam(ctx, cam, 0.55);
  drawSea(ctx, 760, t * 2.5, 1600, ['#6be0ec', '#18a6c9', '#0c7aa3']);
  applyCam(ctx, cam, 1);
  const bx = lerp(260, 560, easeOut(p));
  const by = 920;
  drawPerson(ctx, P(HERO, {
    x: bx + 20, y: by - 45, s: 320,
    arms: { L: [0.85, -0.3], R: [2.2, -0.3] },
    face: { eyes: 'wide', look: [0.6, 0], mouth: 'grin' },
    shadow: false,
  }));
  drawLuxuryYacht(ctx, bx, by, 1.15, t);
} });

// 4 — L4: At First Everything Feels Like a Dream
SHOTS.push({ start: L(4).start, end: spanEnd(4), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  const hh = handheld(t, 3);
  const cam = { x: 540 + hh[0], y: 930 + hh[1], z: 1 + p * 0.09, r: 0 };
  applyCam(ctx, cam, 0.15);
  drawSunburst(ctx, 540, 620, t, '#ffea94', '#ffd05c', 16, 0.06);
  applyCam(ctx, cam, 1);
  const sc = kf(lt, [[0, 0.85], [0.35, 1, backOut]]);
  ctx.save(); ctx.translate(540, 700); ctx.scale(sc, sc);
  circle(ctx, 0, 0, 340);
  fillStroke(ctx, '#fff8e0', 10, '#2b1e08');
  ctx.save(); circle(ctx, 0, 0, 330); ctx.clip();
  drawSky(ctx, '#47b8f5', '#fff2c4', -340, 340);
  drawSea(ctx, 80, t, 400, ['#63dfec', '#1ba3c4', '#0e789c']);
  drawPalmTree(ctx, -210, 260, 260, 0.25, t, false);
  drawPalmTree(ctx, 220, 260, 240, -0.25, t, false);
  drawPerson(ctx, P(HERO, {
    x: 0, y: 310, s: 480,
    arms: { L: [2.1, -0.6], R: [2.1, -0.6] },
    face: { eyes: 'normal', mouth: 'grin' },
    shadow: false,
  }));
  ctx.restore();
  circle(ctx, 0, 0, 340);
  fillStroke(ctx, null, 10, '#2b1e08');
  ctx.restore();
  sparkle(ctx, 220, 420, 48, 0.9);
  sparkle(ctx, 860, 450, 42, 0.9);
} });

// 5 — L5: Beautiful Beaches, Big Villas & Attentive Staff
SHOTS.push({ start: L(5).start, end: spanEnd(5), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  const hh = handheld(t, 3);
  const cam = { x: 540 + hh[0], y: 940 + hh[1], z: 1.0 + p * 0.06, r: 0 };
  applyCam(ctx, cam, 0.08);
  drawSky(ctx, '#38aae8', '#d4f1fc', -400, 1000);
  drawSun(ctx, 220, 290, 75, t, 1.1);
  applyCam(ctx, cam, 0.15);
  drawCloud(ctx, 680 + t * 10, 310, 95, 4);
  applyCam(ctx, cam, 0.55);
  ctx.fillStyle = '#f2d38a';
  ctx.fillRect(-1000, 870, 3080, 1200);
  ctx.fillStyle = '#e5c16c';
  ctx.fillRect(-1000, 1070, 3080, 900);
  applyCam(ctx, cam, 0.9);
  drawVillaResort(ctx, 540, 880, 1.05, t);
  drawPalmTree(ctx, 135, 920, 290, 0.28, t, false);
  drawPalmTree(ctx, 945, 920, 270, -0.25, t, false);
  applyCam(ctx, cam, 1);
  drawPerson(ctx, P(HERO, {
    x: 340, y: 1140, s: 370,
    arms: { L: [0.4, -0.2], R: [1.5, -0.4] },
    face: { eyes: 'normal', look: [0.4, 0], mouth: 'smile' },
  }));
  drawPerson(ctx, P(STAFF, {
    x: 740, y: 1140, s: 370, flip: -1,
    arms: { L: [1.1, -0.9], R: [0.25, -0.1] },
    face: { eyes: 'normal', look: [-0.5, 0], mouth: 'smile' },
  }));
} });

// 6 — L6: Strange Things Start Appearing (Dark Tone Shift!)
SHOTS.push({ start: L(6).start, end: spanEnd(6), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  const hh = handheld(t, 5);
  const cam = { x: 540 + hh[0], y: 920 + hh[1], z: 1.04 + p * 0.12, r: Math.sin(t * 2) * 0.01 };
  applyCam(ctx, cam, 0.1);
  drawSky(ctx, '#0d1021', '#211c3b', -400, 1100);
  drawNightStars(ctx, t, 31, 35);
  applyCam(ctx, cam, 0.6);
  ctx.fillStyle = '#181a2c';
  ctx.fillRect(-1000, 1020, 3080, 1100);
  for (let i = 0; i < 4; i++) {
    drawPerson(ctx, P(STAFF, {
      x: 190 + i * 230, y: 1030, s: 250,
      sil: '#0f121f', eyesGlow: true, shadow: false,
    }));
  }
  applyCam(ctx, cam, 1);
  drawPerson(ctx, P(HERO, {
    x: 540, y: 1210, s: 520,
    arms: { L: [0.25, -0.15], R: [0.35, -0.25] },
    face: { eyes: 'wide', look: [-0.6, -0.1], mouth: 'frown', browAng: -0.25 },
  }));
  const ap = kf(lt, [[0.35, 0], [0.6, 1, backOut]]);
  if (ap > 0.01) {
    ctx.save();
    ctx.translate(710, 620);
    ctx.scale(ap, ap);
    cText(ctx, '!', 0, 0, 140, '#ff3b4e', '#10060a', 14);
    ctx.restore();
  }
} });

// 7 — L7: Everyone Wears the Exact Same Black Wristband
SHOTS.push({ start: L(7).start, end: spanEnd(7), tr: 'whip', draw(ctx, lt, t, dur) {
  const hh = handheld(t, 4);
  const cam = { x: 540 + hh[0], y: 940 + hh[1], z: 1 + clamp(lt / dur) * 0.06, r: 0 };
  applyCam(ctx, cam, 0.15);
  drawSunburst(ctx, 540, 680, t, '#1e1624', '#100c15', 16, 0.03);
  applyCam(ctx, cam, 0.65);
  for (const gx of [210, 870]) {
    drawPerson(ctx, P(HERO, {
      x: gx, y: 1120, s: 310, shirtCol: '#384664', wristband: true,
      arms: { L: { ik: [-0.22, -0.68], bend: -1 }, R: [0.25, -0.1] },
      face: { eyes: 'normal', mouth: 'serious' },
      alpha: 0.45, shadow: false,
    }));
  }
  applyCam(ctx, cam, 1);
  drawWristbandCloseUp(ctx, 540, 660, lt, t);
  cText(ctx, 'BLACK WRISTBAND', 540, 320, 44, '#ff4d5e', '#10080d', 10);
} });

// 8 — L8: No Phones & No Exit Allowed
SHOTS.push({ start: L(8).start, end: spanEnd(8), tr: 'whip', draw(ctx, lt, t, dur) {
  const hh = handheld(t, 4);
  const cam = { x: 540 + hh[0], y: 940 + hh[1], z: 1 + clamp(lt / dur) * 0.06, r: 0 };
  applyCam(ctx, cam, 0.15);
  drawSky(ctx, '#141726', '#261d33', -400, 1200);
  applyCam(ctx, cam, 1);
  const p1 = kf(lt, [[0, 0.7], [0.3, 1, backOut]]);
  ctx.save(); ctx.translate(310, 660); ctx.scale(p1, p1);
  rrect(ctx, -155, -240, 310, 480, 28);
  fillStroke(ctx, '#1b2030', 6, '#3f4966');
  rrect(ctx, -130, -205, 260, 405, 18);
  fillStroke(ctx, '#0f131f', 4);
  cText(ctx, 'NO PHONES', 0, -110, 34, '#e5ecff', '#000', 0);
  circle(ctx, 0, 30, 82);
  ctx.lineWidth = 16; ctx.strokeStyle = '#ff3848'; ctx.stroke();
  line(ctx, -56, -26, 56, 86, 16, '#ff3848');
  ctx.restore();

  const p2 = kf(lt, [[0.55, 0.7], [0.85, 1, backOut]]);
  ctx.save(); ctx.translate(770, 660); ctx.scale(p2, p2);
  rrect(ctx, -155, -240, 310, 480, 28);
  fillStroke(ctx, '#1b2030', 6, '#3f4966');
  for (let b = -100; b <= 100; b += 40) line(ctx, b, -180, b, 180, 10, '#5a6685');
  rrect(ctx, -125, -48, 250, 96, 14);
  fillStroke(ctx, '#d92836', 5);
  cText(ctx, 'NO EXIT', 0, 2, 40, '#fff', '#14080a', 6);
  ctx.restore();
} });

// 9 — L9: Staff Excuse: "Privacy and Security"
SHOTS.push({ start: L(9).start, end: spanEnd(9), tr: 'whip', draw(ctx, lt, t, dur) {
  const hh = handheld(t, 3);
  const cam = { x: 540 + hh[0], y: 940 + hh[1], z: 1 + clamp(lt / dur) * 0.06, r: 0 };
  applyCam(ctx, cam, 0.15);
  drawSky(ctx, '#1d2236', '#333b54', -400, 1100);
  applyCam(ctx, cam, 0.7);
  ctx.fillStyle = '#252a3b';
  ctx.fillRect(-1000, 1020, 3080, 1000);
  applyCam(ctx, cam, 1);
  drawPerson(ctx, P(HERO, {
    x: 270, y: 1120, s: 380,
    arms: { L: [0.3, -0.15], R: [1.65, -0.7] },
    face: { eyes: 'normal', look: [0.6, 0], mouth: 'o', browAng: -0.2 },
  }));
  drawPerson(ctx, P(GUARD, {
    x: 650, y: 1125, s: 410, flip: -1,
    arms: { L: [0.18, -0.1], R: [0.18, -0.1] },
    face: { mouth: 'talk', t },
  }));
  drawPerson(ctx, P(GUARD, {
    x: 860, y: 1110, s: 390, flip: -1,
    arms: { L: [0.15, -0.05], R: [0.15, -0.05] },
    face: { mouth: 'serious' },
  }));
  const sp = kf(lt, [[0.55, 0.7], [0.85, 1, backOut]]);
  ctx.save(); ctx.translate(680, 440); ctx.scale(sp, sp);
  rrect(ctx, -230, -56, 460, 112, 24);
  fillStroke(ctx, '#101421', 5, '#ffd84d');
  cText(ctx, 'PRIVACY & SECURITY', 0, 2, 34, '#ffd84d', '#000', 0);
  ctx.restore();
} });

// 10 — L10: Next Morning Strange Announcement
SHOTS.push({ start: L(10).start, end: spanEnd(10), tr: 'whip', draw(ctx, lt, t, dur) {
  const hh = handheld(t, 4);
  const cam = { x: 540 + hh[0], y: 940 + hh[1], z: 1 + clamp(lt / dur) * 0.08, r: 0 };
  applyCam(ctx, cam, 0.15);
  drawSky(ctx, '#24293d', '#3e4560', -400, 1200);
  ctx.fillStyle = '#32384f';
  ctx.fillRect(-1000, 1020, 3080, 1000);
  applyCam(ctx, cam, 0.8);
  drawPASpeaker(ctx, 290, 430, lt, t);
  applyCam(ctx, cam, 1);
  drawPerson(ctx, P(HERO, {
    x: 680, y: 1170, s: 470, flip: -1,
    arms: { L: [0.25, -0.1], R: [0.65, -0.4] },
    face: { eyes: 'wide', look: [-0.7, -0.5], mouth: 'o', browAng: -0.25 },
  }));
} });

// 11 — L11: Big Room With 12 Other Guests + YOU
SHOTS.push({ start: L(11).start, end: spanEnd(11), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  const hh = handheld(t, 3);
  const cam = { x: 540 + hh[0], y: 920 + hh[1], z: 1 + p * 0.08, r: 0 };
  applyCam(ctx, cam, 0.15);
  drawSunburst(ctx, 540, 240, t, '#1e2438', '#121624', 12, 0.0);
  applyCam(ctx, cam, 0.65);
  ctx.fillStyle = '#1d2233';
  ctx.fillRect(-1000, 920, 3080, 1200);
  ctx.beginPath();
  ctx.moveTo(410, 100); ctx.lineTo(670, 100);
  ctx.lineTo(960, 1140); ctx.lineTo(120, 1140);
  ctx.closePath();
  ctx.fillStyle = 'rgba(130,200,255,0.09)';
  ctx.fill();
  applyCam(ctx, cam, 0.9);
  for (let i = 0; i < 6; i++) {
    drawPerson(ctx, P(STAFF, {
      x: 165 + i * 150, y: 910, s: 220, sil: '#0e111c', shadow: false,
    }));
  }
  for (let i = 0; i < 6; i++) {
    drawPerson(ctx, P(STAFF, {
      x: 130 + i * 164, y: 1050, s: 255, sil: '#151a2a', shadow: false,
    }));
  }
  applyCam(ctx, cam, 1);
  drawPerson(ctx, P(HERO, {
    x: 540, y: 1175, s: 310,
    face: { eyes: 'wide', look: [0, -0.4], mouth: 'o' },
  }));
  const sc = kf(lt, [[0.3, 0.7], [0.6, 1, backOut]]);
  ctx.save(); ctx.translate(540, 340); ctx.scale(sc, sc);
  rrect(ctx, -200, -52, 400, 104, 24);
  fillStroke(ctx, 'rgba(16,20,34,0.9)', 5, '#48e1ff');
  cText(ctx, '12 + YOU', 0, 2, 48, '#48e1ff', '#000', 0);
  ctx.restore();
} });

// 12 — L12: Mysterious Host Steps Into Spotlight -> "Next 7 Days..." Cliffhanger!
SHOTS.push({ start: L(12).start, end: spanEnd(12), tr: 'cut', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  const hh = handheld(t, 4);
  const cam = { x: 540 + hh[0], y: 900 + hh[1], z: 1 + p * 0.14, r: 0 };
  applyCam(ctx, cam, 0.15);
  drawSky(ctx, '#070912', '#171c2e', -400, 1200);
  // dramatic volumetric spotlight
  applyCam(ctx, cam, 0.5);
  ctx.beginPath();
  ctx.moveTo(460, -100); ctx.lineTo(620, -100);
  ctx.lineTo(940, 1260); ctx.lineTo(140, 1260);
  ctx.closePath();
  const sg = ctx.createLinearGradient(540, 0, 540, 1250);
  sg.addColorStop(0, 'rgba(255,215,120,0.42)');
  sg.addColorStop(1, 'rgba(255,190,90,0.03)');
  ctx.fillStyle = sg;
  ctx.fill();
  // glowing "7 DAYS" badge behind host
  const dSc = kf(lt, [[0.45, 0.6], [0.85, 1, backOut]]);
  ctx.save();
  ctx.translate(540, 390);
  ctx.scale(dSc, dSc);
  rrect(ctx, -210, -70, 420, 140, 28);
  fillStroke(ctx, 'rgba(15,18,30,0.92)', 6, '#ffd84d');
  cText(ctx, '7 DAYS', 0, 4, 72, '#ffd84d', '#000', 0);
  ctx.restore();
  // Host stepping up and speaking calmly
  applyCam(ctx, cam, 1);
  const hx = lerp(540, 540, p);
  const hy = kf(lt, [[0, 1280], [0.55, 1185, easeOut]]);
  drawPerson(ctx, P(HOST, {
    x: hx, y: hy, s: 560,
    arms: { L: [0.22, -0.1], R: [1.25, -0.75] },
    face: { eyes: 'normal', look: [0, 0], mouth: 'talk', t, browAng: 0.12 },
    shadow: false,
  }));
} });
