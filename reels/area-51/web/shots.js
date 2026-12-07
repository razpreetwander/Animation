// ---------- AREA 51: 115 Detailed 2.5D-3D Documentary Shots (1920x1080 Pastel Depth) ----------
const hh = (t, a = 5) => shake(t * 0.35, a, 1, 3);
const L = idx => (typeof LINES !== 'undefined' && LINES[idx])
  ? LINES[idx]
  : { start: idx * 9.0, dur: 8.4, end: (idx + 1) * 9.0 };
const LAST_IDX = (typeof LINES !== 'undefined' && LINES.length) ? LINES.length - 1 : 114;
const spanEnd = idx => (idx < LAST_IDX ? L(idx + 1).start : L(LAST_IDX).end + 1.4);

const SHOTS = [];

// 0 — Nevada Desert Restricted Zone Opener + Fence + Embedded Warning Photo
SHOTS.push({ start: L(0).start, end: spanEnd(0), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur), cam = hh(t, 4);
  applyCam(ctx, { x: 960 + cam[0], y: 540 + cam[1], z: 1 + p * 0.06 }, 0.25);
  stage25D(ctx, 'desert', t, { camX: -50 + p * 110 });
  eraBanner(ctx, 'CLASSIFIED · NEVADA', 'AREA 51: दुनिया का सबसे बड़ा रहस्य', '#dc2626', lt);
  applyCam(ctx, { x: 960 + cam[0], y: 540 + cam[1], z: 1 + p * 0.06 }, 1);
  drawJet3D(ctx, 'f117', 220 + p * 1450, 210 + Math.sin(t * 2) * 14, 0.72, t);
  drawFenceZone3D(ctx, 180, 740, 640, t);
  drawDesertBrush(ctx, 140, 770, 1.3, t);
  drawDesertBrush(ctx, 880, 760, 1.1, t);
  drawActor(ctx, { role: 'camo', x: 740, y: 745, s: 380, flip: -1, pose: 'point', t });
  embedArtifact(ctx, 'fence_warn', { x: 1410, y: 470, w: 560, style: 'dossier', label: 'NEVADA RESTRICTED ZONE', stamp: 'RESTRICTED', lt, t, tilt: 0.04 });
} });

// 1 — Warning Boards, Deadly Force, No-Fly Zone & Groom Map
SHOTS.push({ start: L(1).start, end: spanEnd(1), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur), cam = hh(t, 5);
  applyCam(ctx, { x: 960 + cam[0], y: 540 + cam[1], z: 1.03 + p * 0.05 }, 1);
  stage25D(ctx, 'desert', t, { camX: p * 140 });
  eraBanner(ctx, 'NO-FLY ZONE', 'R-4808N · DEADLY FORCE AUTHORIZED', '#b91c1c', lt);
  drawRadarTower3D(ctx, 290, 720, 1.15, t);
  drawFenceZone3D(ctx, 120, 780, 560, t);
  // Glowing Red No-Fly Dome Hologram over Groom Lake
  ctx.save();
  ctx.beginPath(); ctx.arc(930, 710, 240, Math.PI, 0); ctx.closePath();
  ctx.fillStyle = `rgba(239, 68, 68, ${0.14 + Math.sin(t * 5) * 0.06})`; ctx.fill();
  ctx.lineWidth = 4; ctx.setLineDash([14, 10]); ctx.strokeStyle = '#dc2626'; ctx.stroke();
  ctx.restore();
  tText(ctx, 'NO-FLY ZONE', 930, 560, 34, '#b91c1c', '#ffffff', 6);
  drawActor(ctx, { role: 'agent', x: 930, y: 725, s: 340, pose: 'shock', talk: true, t });
  embedArtifact(ctx, 'groom_map', { x: 1480, y: 470, w: 540, style: 'recon', label: 'SECTOR R-4808N · SECTIONAL', lt, t, tilt: -0.03 });
} });

// 2 — Stories Outside vs Secrets Inside Vault Hangar
SHOTS.push({ start: L(2).start, end: spanEnd(2), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'twilight', t, { camX: Math.sin(t * 0.5) * 60 });
  eraBanner(ctx, 'MYTH vs REALITY', 'अफवाहें बनाम गुप्त फाइलें', '#6366f1', lt);
  // Heavy 3D Extruded Steel Vault Gate in center!
  const doorSlide = Math.min(1, p * 1.4) * 30;
  box3D(ctx, 560, 260, 380, 440, 24, -14, '#cbd5e1', '#e2e8f0', '#94a3b8', 4);
  box3D(ctx, 940 + doorSlide, 260, 380, 440, 24, -14, '#cbd5e1', '#e2e8f0', '#94a3b8', 4);
  circle(ctx, 940, 480, 78); fillStroke(ctx, '#f59e0b', 5);
  tText(ctx, 'CLASSIFIED', 940, 480, 22, '#0f172a', '#ffffff', 3);
  embedArtifact(ctx, 'desert_glow_ufo', { x: 320, y: 490, w: 410, style: 'crt', label: 'OUTSIDE RUMORS', lt, t, tilt: -0.04 });
  embedArtifact(ctx, 'hangar_41', { x: 1610, y: 490, w: 410, style: 'dossier', label: 'INSIDE HANGAR', stamp: 'SECRET', lt, t, tilt: 0.04 });
} });

// 3 — Dangerous Secret Fighter Prototypes
SHOTS.push({ start: L(3).start, end: spanEnd(3), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'hangar', t, { camX: p * 90 });
  eraBanner(ctx, 'BLACK PROJECTS', 'दुनिया के सबसे गुप्त विमान', '#0284c7', lt);
  box3D(ctx, 180, 560, 300, 160, 24, -16, '#94a3b8', '#cbd5e1', '#64748b');
  drawJet3D(ctx, 'a12', 420 + p * 320, 430, 1.35, t);
  drawActor(ctx, { role: 'pilot', x: 250, y: 740, s: 370, pose: 'point', t });
  drawActor(ctx, { role: 'scientist', x: 540, y: 750, s: 350, pose: 'clipboard', t });
  embedArtifact(ctx, 'stealth_hangar', { x: 1420, y: 475, w: 580, style: 'holo', label: 'BLACK BUDGET PROTOTYPES', lt, t });
} });

// 4 — Alien UFO Claims & Hanging Saucer
SHOTS.push({ start: L(4).start, end: spanEnd(4), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'twilight', t, { camX: p * 80 });
  eraBanner(ctx, 'ALIEN CLAIMS', 'दूसरे ग्रहों की उड़न तश्तरियां?', '#7c3aed', lt);
  drawSaucer3D(ctx, 560, 310 + Math.sin(t * 2) * 18, 1.28, t, { beam: true });
  drawActor(ctx, { role: 'reporter', x: 290, y: 730, s: 360, pose: 'shock', talk: true, t });
  drawActor(ctx, { role: 'alien', x: 560, y: 690, s: 310, pose: 'idle', t });
  drawDesertBrush(ctx, 840, 740, 1.2, t);
  embedArtifact(ctx, 's4_hangar_green', { x: 1410, y: 480, w: 580, style: 'crt', label: 'ALIEN CRAFT CLAIMS', stamp: 'RUMOR?', lt, t });
} });

// 5 — Reverse Engineering & Underground City Claims
SHOTS.push({ start: L(5).start, end: spanEnd(5), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'lab', t, { camX: -p * 75 });
  eraBanner(ctx, 'UNDERGROUND', 'रिवर्स-इंजीनियरिंग और भूमिगत शहर?', '#0d9488', lt);
  cyl3D(ctx, 260, 720, 68, 18, 280, '#22d3ee', '#cffafe', t, true);
  cyl3D(ctx, 480, 720, 68, 18, 280, '#34d399', '#d1fae5', t + 1.5, true);
  drawActor(ctx, { role: 'scientist', x: 740, y: 735, s: 360, pose: 'point', t });
  drawActor(ctx, { role: 'scientist', x: 930, y: 735, s: 350, flip: -1, pose: 'clipboard', t });
  embedArtifact(ctx, 'underground_cutaway', { x: 1440, y: 470, w: 600, style: 'holo', label: 'CLAIMED MULTI-LEVEL LABS', lt, t });
} });

// 6 — Area 51 Monument Reveal + Govt Secrecy
SHOTS.push({ start: L(6).start, end: spanEnd(6), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'desert', t, { camX: p * 60 });
  eraBanner(ctx, 'SECRET BASE', 'AREA 51: आधिकारिक चुप्पी', '#b91c1c', lt);
  box3D(ctx, 320, 310, 580, 220, 26, -16, '#1e293b', '#334155', '#0f172a', 5);
  tText(ctx, 'AREA 51', 610, 415, 92, '#fde047', '#0f172a', 6);
  tText(ctx, 'TOP SECRET INSTALLATION', 610, 485, 24, '#f8fafc', '', 0);
  drawActor(ctx, { role: 'agent', x: 220, y: 740, s: 380, pose: 'idle', t });
  drawActor(ctx, { role: 'president', x: 1000, y: 740, s: 380, flip: -1, pose: 'point', t });
  embedArtifact(ctx, 'groom_map', { x: 1470, y: 470, w: 520, style: 'dossier', label: 'DECLASSIFIED IN 2013 ONLY', stamp: 'DENIED', lt, t });
} });

// 7 — Time Travel Back to 1947 Opener
SHOTS.push({ start: L(7).start, end: spanEnd(7), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'briefing', t, { camX: -p * 90 });
  eraBanner(ctx, 'FLASHBACK', 'राज़ जानने के लिए चलते हैं 1947', '#d97706', lt);
  const yr = Math.round(lerp(2025, 1947, easeOut(clamp(p * 1.3))));
  box3D(ctx, 300, 320, 560, 250, 24, -14, '#fffdf8', '#ffffff', '#e2e8f0', 4);
  tText(ctx, 'TIME JUMP', 580, 370, 28, '#dc2626', '', 0);
  tText(ctx, `${yr}`, 580, 468, 118, '#0f172a', '#fde047', 6);
  drawActor(ctx, { role: 'reporter', x: 200, y: 745, s: 370, pose: 'walk', t });
  embedArtifact(ctx, 'roswell_july8', { x: 1410, y: 475, w: 580, style: 'newspaper', label: 'JULY 1947 HEADLINES', lt, t, tilt: -0.04 });
} });

// 8 — June 1947 America Sky Sensation
SHOTS.push({ start: L(8).start, end: spanEnd(8), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'desert', t, { camX: p * 100 });
  eraBanner(ctx, 'JUNE 1947', 'अमेरिका के आसमान में सनसनी', '#0284c7', lt);
  drawSaucer3D(ctx, 480 + p * 650, 260, 0.9, t, { beam: false });
  drawSaucer3D(ctx, 680 + p * 680, 210, 0.65, t + 1, { beam: false });
  drawActor(ctx, { role: 'citizen', x: 350, y: 745, s: 360, pose: 'point', talk: true, t });
  drawActor(ctx, { role: 'citizen', x: 590, y: 755, s: 340, pose: 'shock', t });
  embedArtifact(ctx, 'phoenix_news', { x: 1420, y: 480, w: 560, style: 'newspaper', label: '1947 FRONT PAGE REPORTS', lt, t });
} });

// 9 — Kenneth Arnold Mount Rainier 9 Discs
SHOTS.push({ start: L(9).start, end: spanEnd(9), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'desert', t, { camX: p * 120 });
  eraBanner(ctx, '24 JUNE 1947', 'KENNETH ARNOLD · 9 चमकती वस्तुएं', '#0369a1', lt);
  // 9 glowing silver crescents arcing across Mt. Rainier sky!
  for (let i = 0; i < 9; i++) {
    const sx = 280 + i * 115 + Math.sin(t * 4 + i * 0.5) * 18;
    const sy = 250 + Math.sin(i * 0.7 + t * 3) * 32;
    ellipse(ctx, sx, sy, 28, 10, -0.15);
    fillStroke(ctx, '#f8fafc', 3, '#0284c7');
    sparkle(ctx, sx, sy - 6, 16, 0.85);
  }
  drawJet3D(ctx, 'u2', 300 + p * 420, 480, 0.9, t);
  drawActor(ctx, { role: 'pilot', x: 240, y: 750, s: 360, pose: 'point', t });
  drawStatCard3D(ctx, 1180, 320, 480, 300, 'WASHINGTON SIGHTING', '9 OBJECTS', 'MOUNT RAINIER · 24 JUNE 1947', '#0284c7', lt, p);
} });

// 10 — 1,200 MPH & Origin of "Flying Saucer" Headline
SHOTS.push({ start: L(10).start, end: spanEnd(10), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'briefing', t, { camX: -p * 70 });
  eraBanner(ctx, 'TERM COINED', '"FLYING SAUCER" यानी उड़न तश्तरी', '#d97706', lt);
  drawStatCard3D(ctx, 180, 290, 470, 320, 'ESTIMATED SPEED', '1,200 MPH', 'SKIPPING LIKE A SAUCER', '#d97706', lt, p);
  drawSaucer3D(ctx, 420 + Math.sin(t * 4) * 140, 680 - Math.abs(Math.sin(t * 5)) * 75, 0.65, t);
  embedArtifact(ctx, 'kenneth_news', { x: 1320, y: 470, w: 690, style: 'newspaper', label: 'SEATTLE TIMES · JUNE 1947', stamp: 'HISTORIC', lt, t, tilt: -0.02 });
} });

// 11 — Nationwide Flap & 1952 Washington Radar Signals
SHOTS.push({ start: L(11).start, end: spanEnd(11), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'twilight', t, { camX: p * 90 });
  eraBanner(ctx, '1952 RADAR FLAP', 'वॉशिंगटन रडार पर अनजान सिग्नल', '#4f46e5', lt);
  drawRadarTower3D(ctx, 320, 730, 1.35, t);
  // Green radar blip scope 3D card
  box3D(ctx, 510, 330, 280, 260, 16, -12, '#0f172a', '#334155', '#1e293b', 4);
  circle(ctx, 650, 460, 96); fillStroke(ctx, '#052e16', 3, '#22c55e');
  for (let b = 0; b < 4; b++) {
    circle(ctx, 620 + b * 24, 430 + Math.sin(t * 3 + b) * 32, 7);
    ctx.fillStyle = '#4ade80'; ctx.fill();
  }
  drawActor(ctx, { role: 'agent', x: 470, y: 745, s: 350, pose: 'shock', t });
  embedArtifact(ctx, 'gazette_1952', { x: 1360, y: 475, w: 650, style: 'newspaper', label: 'ALEXANDRIA GAZETTE · 1952', lt, t, tilt: 0.03 });
} });

// 12 — New Mexico Roswell Map Pan
SHOTS.push({ start: L(12).start, end: spanEnd(12), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'desert', t, { camX: p * 130 });
  eraBanner(ctx, 'JULY 1947', 'ROSWELL · NEW MEXICO', '#dc2626', lt);
  drawSaucer3D(ctx, 760 - p * 260, 240 + p * 220, 1.05, t, { glow: '#ef4444' });
  drawActor(ctx, { role: 'farmer', x: 340, y: 745, s: 370, pose: 'shock', t });
  box3D(ctx, 1020, 310, 620, 340, 22, -16, '#fffdf8', '#ffffff', '#e2e8f0', 4);
  tText(ctx, 'NEW MEXICO, USA', 1330, 375, 28, '#dc2626', '', 0);
  tText(ctx, 'ROSWELL', 1330, 465, 72, '#0f172a', '#fde047', 4);
  tText(ctx, 'THE INCIDENT THAT STARTED IT ALL', 1330, 560, 22, '#475569', '', 0);
} });

// 13 — Mac Brazel Finds Shiny Foil, Rubber & Wood on Ranch
SHOTS.push({ start: L(13).start, end: spanEnd(13), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'desert', t, { camX: -p * 70 });
  eraBanner(ctx, 'FOSTER RANCH', 'MAC BRAZEL को खेत में मिला अजीब मलबा', '#b45309', lt);
  drawActor(ctx, { role: 'farmer', x: 340, y: 745, s: 380, pose: 'point', talk: true, t });
  // Metallic shiny ranch debris scatter on 3D dirt
  for (let i = 0; i < 6; i++) {
    box3D(ctx, 480 + i * 72, 690 + (i % 2) * 28, 54, 18, 12, -8, '#e2e8f0', '#ffffff', '#94a3b8', 2.5);
  }
  drawDesertBrush(ctx, 160, 760, 1.2, t);
  embedArtifact(ctx, 'brazel_ranch', { x: 1370, y: 475, w: 600, style: 'dossier', label: 'MAC BRAZEL RANCH DEBRIS', lt, t, tilt: 0.03 });
} });

// 14 — RAAF Press Release Issued July 8, 1947
SHOTS.push({ start: L(14).start, end: spanEnd(14), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'briefing', t, { camX: p * 60 });
  eraBanner(ctx, '8 JULY 1947', 'ROSWELL ARMY AIR FIELD का बड़ा बयान', '#dc2626', lt);
  box3D(ctx, 220, 470, 520, 230, 20, -14, '#78350f', '#92400e', '#451a03', 4);
  drawActor(ctx, { role: 'agent', x: 360, y: 730, s: 360, pose: 'point', talk: true, t });
  drawActor(ctx, { role: 'reporter', x: 690, y: 735, s: 350, flip: -1, pose: 'clipboard', t });
  drawStatCard3D(ctx, 1080, 300, 620, 320, 'PRESS STATEMENT · JULY 8', '"FLYING DISC"', 'RECOVERED BY ARMY AIR FIELD', '#dc2626', lt, p);
} });

// 15 — Front Page: RAAF Captures Flying Saucer!
SHOTS.push({ start: L(15).start, end: spanEnd(15), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'briefing', t, { camX: -p * 80 });
  eraBanner(ctx, 'FRONT PAGE', 'अखबारों के पहले पन्ने पर FLYING DISC!', '#b91c1c', lt);
  drawActor(ctx, { role: 'reporter', x: 250, y: 745, s: 370, pose: 'shock', talk: true, t });
  drawActor(ctx, { role: 'citizen', x: 520, y: 745, s: 350, pose: 'point', t });
  embedArtifact(ctx, 'roswell_july8', { x: 1320, y: 470, w: 690, style: 'newspaper', label: 'ROSWELL DAILY RECORD · JULY 8, 1947', stamp: 'REAL PRINT', lt, t, tilt: -0.02 });
} });

// 16 — Worldwide Panic & Flashbulbs
SHOTS.push({ start: L(16).start, end: spanEnd(16), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'twilight', t, { camX: p * 85 });
  eraBanner(ctx, 'GLOBAL SHOCK', 'सेना ने खुद मानी उड़न तश्तरी की बात!', '#6366f1', lt);
  drawSaucer3D(ctx, 440, 310, 1.05, t, { beam: true });
  for (let i = 0; i < 3; i++) {
    drawActor(ctx, { role: 'reporter', x: 240 + i * 210, y: 745, s: 340, pose: 'shock', t: t + i });
    if (Math.sin(t * 10 + i * 2) > 0.5) sparkle(ctx, 270 + i * 210, 480, 28, 0.95);
  }
  embedArtifact(ctx, 'roswell_lights', { x: 1410, y: 480, w: 580, style: 'crt', label: '1947 RECOVERY LEGENDS', lt, t });
} });

// 17 — July 9, 1947 Army Reversal: Weather Balloon!
SHOTS.push({ start: L(17).start, end: spanEnd(17), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'briefing', t, { camX: p * 65 });
  eraBanner(ctx, '9 JULY 1947 · U-TURN', '24 घंटे में बयान बदला: "मौसम का गुब्बारा"', '#d97706', lt);
  // Floating silver Weather Balloon rising gently
  const by = 420 - p * 80;
  circle(ctx, 360, by, 78); fillStroke(ctx, '#f8fafc', 4, '#334155');
  line(ctx, 360, by + 78, 360, by + 185, 3, '#475569');
  box3D(ctx, 330, by + 185, 60, 42, 10, -6, '#cbd5e1', '#e2e8f0', '#64748b');
  drawActor(ctx, { role: 'agent', x: 660, y: 745, s: 370, flip: -1, pose: 'point', t });
  embedArtifact(ctx, 'roswell_july9', { x: 1360, y: 475, w: 580, style: 'newspaper', label: 'ROSWELL MORNING DISPATCH · JULY 9', stamp: 'U-TURN', lt, t, tilt: 0.03 });
} });

// 18 — 30 Years Later (1970s): Crashed Craft & Alien Bodies Claims
SHOTS.push({ start: L(18).start, end: spanEnd(18), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'lab', t, { camX: -p * 75 });
  eraBanner(ctx, '1970s REVIVAL', '30 साल बाद: एलियन शवों के दावे', '#7c3aed', lt);
  cyl3D(ctx, 290, 730, 80, 22, 300, '#38bdf8', '#e0f2fe', t, true);
  drawActor(ctx, { role: 'alien', x: 290, y: 695, s: 250, pose: 'idle', shadow: false, t });
  drawActor(ctx, { role: 'scientist', x: 640, y: 740, s: 370, flip: -1, pose: 'shock', t });
  embedArtifact(ctx, 'autopsy_b47', { x: 1390, y: 475, w: 620, style: 'crt', label: 'ALIEN AUTOPSY RUMORS', stamp: 'CONSPIRACY', lt, t });
} });

// 19 — FACT CHECK: 1947 vs 1955 + Project Mogul (1994 Report)
SHOTS.push({ start: L(19).start, end: spanEnd(19), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'hangar', t, { camX: p * 75 });
  eraBanner(ctx, 'FACT CHECK · 1994', 'ROSWELL (1947) बनाम AREA 51 (1955)', '#059669', lt);
  drawStatCard3D(ctx, 130, 260, 440, 290, 'ROSWELL CRASH', '1947', 'PROJECT MOGUL BALLOON', '#059669', lt, p);
  drawStatCard3D(ctx, 640, 260, 440, 290, 'AREA 51 BUILT', '1955', '8 YEARS LATER!', '#0284c7', lt, p);
  box3D(ctx, 1180, 260, 580, 340, 22, -14, '#ecfdf5', '#ffffff', '#a7f3d0', 4);
  tText(ctx, 'US AIR FORCE REPORT (1994)', 1470, 325, 22, '#065f46', '', 0);
  tText(ctx, 'PROJECT MOGUL', 1470, 410, 46, '#059669', '#ffffff', 4);
  tText(ctx, 'SOVIET NUKE ACOUSTIC SENSOR', 1470, 485, 22, '#334155', '', 0);
  drawActor(ctx, { role: 'scientist', x: 610, y: 755, s: 330, pose: 'point', t });
} });

// 20 — Why Build a Top-Secret Desert Base at All?
SHOTS.push({ start: L(20).start, end: spanEnd(20), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'desert', t, { camX: p * 110 });
  eraBanner(ctx, 'THE REAL REASON', 'आखिर क्यों बनाना पड़ा ये गुप्त अड्डा?', '#d97706', lt);
  drawActor(ctx, { role: 'reporter', x: 400, y: 745, s: 380, pose: 'point', talk: true, t });
  tText(ctx, '?', 780, 390 + Math.sin(t * 3) * 18, 220, '#dc2626', '#ffffff', 12);
  embedArtifact(ctx, 'groom_map', { x: 1410, y: 475, w: 560, style: 'holo', label: 'WHY GROOM LAKE, NEVADA?', lt, t });
} });

// 21 — Cold War Peak: USA vs USSR Arms & Tech Race
SHOTS.push({ start: L(21).start, end: spanEnd(21), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'briefing', t, { camX: -p * 70 });
  eraBanner(ctx, 'COLD WAR · 1950s', 'USA बनाम SOVIET UNION · तकनीक की रेस', '#1d4ed8', lt);
  drawStatCard3D(ctx, 130, 290, 440, 310, 'UNITED STATES', 'USA', 'CIA · LOCKHEED', '#2563eb', lt, p);
  tText(ctx, 'VS', 705, 445, 64, '#d97706', '#ffffff', 8);
  drawStatCard3D(ctx, 830, 290, 440, 310, 'SOVIET UNION', 'USSR', 'NUKES · MISSILES · RADAR', '#dc2626', lt, p);
  embedArtifact(ctx, 'coldwar_comp', { x: 1580, y: 475, w: 460, style: 'crt', label: '1950s INTELLIGENCE RACE', lt, t });
} });

// 22 — No Spy Satellites Yet (Blind Spot Inside USSR)
SHOTS.push({ start: L(22).start, end: spanEnd(22), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'twilight', t, { camX: p * 85 });
  eraBanner(ctx, 'INTELLIGENCE GAP', '1954 में कोई SPY SATELLITE नहीं था!', '#6366f1', lt);
  // Satellite crossed out high in orbit
  box3D(ctx, 420, 220, 120, 70, 14, -10, '#cbd5e1', '#ffffff', '#64748b');
  line(ctx, 370, 195, 590, 310, 14, '#ef4444'); line(ctx, 590, 195, 370, 310, 14, '#ef4444');
  tText(ctx, 'NO SATELLITES IN 1954', 480, 355, 24, '#dc2626', '#ffffff', 5);
  box3D(ctx, 1080, 340, 620, 340, 22, -16, '#fee2e2', '#fff1f2', '#fca5a5', 4);
  tText(ctx, 'USSR SECRET BASES', 1390, 425, 32, '#991b1b', '', 0);
  tText(ctx, 'BLIND SPOT ???', 1390, 520, 58, '#dc2626', '#ffffff', 4);
  drawActor(ctx, { role: 'agent', x: 300, y: 745, s: 360, pose: 'shock', t });
} });

// 23 — 1954 Eisenhower Authorizes High-Altitude Spy Plane (CIA + Lockheed)
SHOTS.push({ start: L(23).start, end: spanEnd(23), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'briefing', t, { camX: p * 60 });
  eraBanner(ctx, '1954 DIRECTIVE', 'EISENHOWER · CIA · LOCKHEED MISSION', '#0284c7', lt);
  box3D(ctx, 320, 520, 580, 190, 22, -14, '#78350f', '#92400e', '#451a03', 4);
  drawActor(ctx, { role: 'president', x: 380, y: 740, s: 370, pose: 'point', talk: true, t });
  drawActor(ctx, { role: 'agent', x: 840, y: 740, s: 360, flip: -1, pose: 'clipboard', t });
  embedArtifact(ctx, 'u2_pair', { x: 1410, y: 470, w: 580, style: 'holo', label: 'AQUATONE HIGH-ALTITUDE SPEC', stamp: 'APPROVED', lt, t });
} });

// 24 — Testing Problem: Cannot Fly Over Regular Cities
SHOTS.push({ start: L(24).start, end: spanEnd(24), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'desert', t, { camX: p * 110 });
  eraBanner(ctx, 'TESTING PROBLEM', 'शहरों के ऊपर टेस्टिंग खतरनाक थी', '#dc2626', lt);
  // Stylized 3D city apartment blocks on ground
  for (let i = 0; i < 4; i++) {
    box3D(ctx, 180 + i * 200, 480 - (i % 2) * 70, 130, 220 + (i % 2) * 70, 22, -14, '#cbd5e1', '#f1f5f9', '#64748b');
  }
  drawJet3D(ctx, 'u2', 300 + p * 800, 260, 0.9, t);
  for (let c = 0; c < 3; c++) drawActor(ctx, { role: 'citizen', x: 280 + c * 240, y: 755, s: 320, pose: 'shock', t: t + c });
  drawStatCard3D(ctx, 1180, 290, 560, 320, 'SECRECY RISK', 'EXPOSED!', 'ZERO CIVILIAN EYES NEEDED', '#dc2626', lt, p);
} });

// 25 — 1955 Kelly Johnson & CIA Choose Groom Lake Nevada
SHOTS.push({ start: L(25).start, end: spanEnd(25), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'desert', t, { camX: p * 130 });
  eraBanner(ctx, '1955 · GROOM LAKE', 'KELLY JOHNSON ने चुना नेवाडा का सूखा मैदान', '#d97706', lt);
  drawActor(ctx, { role: 'scientist', x: 340, y: 745, s: 380, pose: 'point', t });
  drawActor(ctx, { role: 'agent', x: 640, y: 745, s: 370, flip: -1, pose: 'clipboard', t });
  embedArtifact(ctx, 'groom_map', { x: 1360, y: 470, w: 660, style: 'recon', label: 'GROOM LAKE SALT FLAT · ZERO POP', stamp: 'SELECTED', lt, t });
} });

// 26 — Fun Fact: Area 51 Number + "Paradise Ranch" Nickname
SHOTS.push({ start: L(26).start, end: spanEnd(26), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'desert', t, { camX: -p * 75 });
  eraBanner(ctx, 'FUN FACT · 1955', 'इंजीनियर्स को रोकने के लिए नाम रखा "PARADISE RANCH"', '#059669', lt);
  box3D(ctx, 200, 270, 560, 240, 20, -14, '#fef3c7', '#ffffff', '#f59e0b', 4);
  tText(ctx, 'OFFICIAL MAP GRID', 480, 325, 22, '#92400e', '', 0);
  tText(ctx, 'AREA 51', 480, 395, 62, '#dc2626', '', 0);
  tText(ctx, 'NICKNAME: "PARADISE RANCH"', 480, 465, 24, '#059669', '', 0);
  drawActor(ctx, { role: 'scientist', x: 260, y: 745, s: 350, pose: 'shock', t });
  embedArtifact(ctx, 'paradise_ranch', { x: 1370, y: 475, w: 640, style: 'dossier', label: 'ORIGINAL 1955 TRAILERS (PARADISE RANCH)', lt, t, tilt: 0.03 });
} });

// 27 — Overnight Trailers, Hangars & Vintage Computers
SHOTS.push({ start: L(27).start, end: spanEnd(27), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'hangar', t, { camX: p * 95 });
  eraBanner(ctx, 'CONSTRUCTION', 'रातों-रात तैयार हुआ गुप्त हाई-टेक बेस', '#0284c7', lt);
  // Popping 3D silver Airstream + Hangar blocks
  for (let i = 0; i < 3; i++) {
    const k = kf(lt, [[i * 0.25, 0], [i * 0.25 + 0.35, 1, backOut]]);
    ctx.save(); ctx.translate(250 + i * 240, 690); ctx.scale(k, k);
    box3D(ctx, -90, -110, 180, 110, 20, -14, '#e2e8f0', '#ffffff', '#94a3b8');
    ctx.restore();
  }
  embedArtifact(ctx, 'coldwar_comp', { x: 1380, y: 475, w: 580, style: 'crt', label: '1950s AREA 51 COMPUTERS', lt, t });
} });

// 28 — First Spy Jet Tested: U-2 Spy Plane!
SHOTS.push({ start: L(28).start, end: spanEnd(28), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'hangar', t, { camX: p * 85 });
  eraBanner(ctx, '1955 · FIRST PROJECT', 'U-2 SPY PLANE: पहला जासूसी विमान', '#0284c7', lt);
  drawJet3D(ctx, 'u2', 490 + p * 220, 410, 1.45, t);
  drawActor(ctx, { role: 'pilot', x: 240, y: 745, s: 370, pose: 'point', t });
  drawActor(ctx, { role: 'scientist', x: 740, y: 745, s: 350, flip: -1, pose: 'clipboard', t });
  embedArtifact(ctx, 'u2_55741', { x: 1410, y: 475, w: 600, style: 'dossier', label: 'REAL ARCHIVAL U-2 (#55741)', stamp: 'DECLASSIFIED', lt, t, tilt: -0.03 });
} });

// 29 — 70,000 Feet Double Airliner Altitude + Spy Cameras
SHOTS.push({ start: L(29).start, end: spanEnd(29), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'desert', t, { camX: -p * 75 });
  eraBanner(ctx, 'ALTITUDE RECORD', '70,000 फीट: आम विमान से दोगुनी ऊंचाई', '#0369a1', lt);
  // Altitude Meter Bar Left
  box3D(ctx, 140, 220, 320, 470, 18, -12, '#f8fafc', '#ffffff', '#cbd5e1', 4);
  tText(ctx, '70,000 FT (U-2)', 300, 265, 24, '#dc2626', '', 0);
  line(ctx, 180, 470, 420, 470, 3, '#94a3b8');
  tText(ctx, '35,000 FT (AIRLINER)', 300, 505, 19, '#64748b', '', 0);
  drawJet3D(ctx, 'u2', 300, 350 - p * 30, 0.72, t);
  drawActor(ctx, { role: 'pilot', x: 640, y: 745, s: 360, pose: 'point', t });
  embedArtifact(ctx, 'u2_clouds', { x: 1370, y: 475, w: 640, style: 'recon', label: '70,000 FT RECON CAMERA', lt, t });
} });

// 30 — Unpainted Silver Metallic U-2 Reflecting Sunset Light
SHOTS.push({ start: L(30).start, end: spanEnd(30), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'desert', t, { camX: p * 90 });
  eraBanner(ctx, 'UFO SECRET EXPLAINED', 'बिना पेंट की चांदी जैसी चमकती बॉडी!', '#d97706', lt);
  // Giant golden sun flare reflecting off silver U-2
  circle(ctx, 470, 240, 72); fillStroke(ctx, '#fde047', 4, '#f59e0b');
  drawJet3D(ctx, 'u2', 520 + p * 140, 430, 1.35, t);
  for (let i = 0; i < 4; i++) sparkle(ctx, 420 + i * 75, 360 + (i % 2) * 80, 24 + Math.sin(t * 7 + i) * 8, 0.9);
  embedArtifact(ctx, 'u2_silver', { x: 1380, y: 475, w: 640, style: 'dossier', label: 'UNPAINTED SILVER U-2 AT GROOM LAKE', stamp: 'GLINT', lt, t });
} });

// 31 — People Below in Dark See Bright Fireball at 70,000 ft -> Think Alien UFO!
SHOTS.push({ start: L(31).start, end: spanEnd(31), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'twilight', t, { camX: -p * 85 });
  eraBanner(ctx, 'OPTICAL ILLUSION', 'नीचे अंधेरा, ऊपर आग का गोला → UFO समझा!', '#7c3aed', lt);
  drawJet3D(ctx, 'u2', 420 + p * 380, 220, 0.95, t);
  sparkle(ctx, 420 + p * 380, 220, 48, 0.9);
  drawActor(ctx, { role: 'pilot', x: 260, y: 745, s: 360, pose: 'shock', t });
  drawActor(ctx, { role: 'citizen', x: 640, y: 745, s: 360, flip: -1, pose: 'point', talk: true, t });
  embedArtifact(ctx, 'u2_shadow', { x: 1380, y: 475, w: 620, style: 'crt', label: 'HIGH-ALTITUDE UFO REPORTS', lt, t });
} });

// 32 — CIA Declassified Docs: 50%+ of 1950s–60s UFOs Were Secret Planes!
SHOTS.push({ start: L(32).start, end: spanEnd(32), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'briefing', t, { camX: p * 60 });
  eraBanner(ctx, 'CIA ADMISSION', '1950s–60s की 50%+ UFO रिपोर्ट्स = गुप्त विमान!', '#059669', lt);
  drawStatCard3D(ctx, 140, 270, 560, 350, 'CIA DECLASSIFIED REPORT', '50% +', 'OF ALL UFO REPORTS WERE U-2 / A-12', '#059669', lt, p);
  drawActor(ctx, { role: 'agent', x: 840, y: 745, s: 350, flip: -1, pose: 'point', t });
  embedArtifact(ctx, 'u2_pair', { x: 1410, y: 475, w: 580, style: 'dossier', label: 'CIA OFFICIAL HISTORY ARCHIVE', stamp: 'VERIFIED FACT', lt, t });
} });

// 33 — May 1, 1960: Soviet Missile Shoots Down Francis Gary Powers!
SHOTS.push({ start: L(33).start, end: spanEnd(33), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'twilight', t, { camX: p * 110 });
  eraBanner(ctx, '1 MAY 1960', 'सोवियत मिसाइल ने U-2 को मार गिराया!', '#dc2626', lt);
  // SAM-2 Missile ascending with smoke trail!
  const mx = 220 + p * 340, my = 690 - p * 390;
  line(ctx, 200, 710, mx, my, 12, 'rgba(255,255,255,0.65)');
  drawJet3D(ctx, 'u2', 640, 270 + Math.sin(t * 14) * 8, 1.05, t);
  if (p > 0.45) { circle(ctx, 600, 285, 58); fillStroke(ctx, '#f97316', 4, '#dc2626'); }
  drawActor(ctx, { role: 'pilot', x: 400, y: 745, s: 350, pose: 'shock', t });
  embedArtifact(ctx, 'u2_blue', { x: 1410, y: 475, w: 580, style: 'recon', label: 'U-2 RECON DOWNED · 1960', stamp: 'SHOT DOWN', lt, t });
} });

// 34 — America Realizes It Needs Unbeatable Speed
SHOTS.push({ start: L(34).start, end: spanEnd(34), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'lab', t, { camX: -p * 75 });
  eraBanner(ctx, 'NEW REQUIREMENT', 'अब सिर्फ ऊंचाई नहीं, बेमिसाल रफ्तार चाहिए!', '#0284c7', lt);
  drawStatCard3D(ctx, 160, 270, 440, 310, 'U-2 TOP SPEED', '0.7 MACH', 'TOO SLOW FOR MISSILES', '#dc2626', lt, p);
  tText(ctx, '→', 680, 425, 86, '#d97706', '#ffffff', 6);
  drawStatCard3D(ctx, 760, 270, 520, 310, 'NEXT TARGET', 'MACH 3.2', 'OUTRUN EVERY MISSILE!', '#059669', lt, p);
  drawActor(ctx, { role: 'scientist', x: 1550, y: 745, s: 380, flip: -1, pose: 'point', t });
} });

// 35 — Skunk Works Project OXCART: A-12 Reveal!
SHOTS.push({ start: L(35).start, end: spanEnd(35), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'hangar', t, { camX: p * 100 });
  eraBanner(ctx, 'SKUNK WORKS · OXCART', 'A-12 OXCART: इंसान की बनाई स्पेस-एज मशीन', '#7c3aed', lt);
  drawJet3D(ctx, 'a12', 520, 420, 1.5, t);
  drawActor(ctx, { role: 'scientist', x: 250, y: 745, s: 370, pose: 'point', t });
  drawActor(ctx, { role: 'pilot', x: 820, y: 745, s: 370, flip: -1, pose: 'shock', t });
  embedArtifact(ctx, 'a12_front_bw', { x: 1410, y: 475, w: 580, style: 'dossier', label: 'A-12 OXCART AT GROOM LAKE', stamp: 'TOP SECRET', lt, t });
} });

// 36 — Mach 3.2 Speed (3,500 km/h — 3x Sound Barrier!)
SHOTS.push({ start: L(36).start, end: spanEnd(36), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'desert', t, { camX: p * 180 });
  eraBanner(ctx, 'SUPERSONIC', 'MACH 3.2 — आवाज से 3 गुना तेज (3,500 km/h)', '#d97706', lt);
  drawJet3D(ctx, 'a12', 260 + p * 620, 360, 1.35, t);
  drawStatCard3D(ctx, 1180, 270, 560, 340, 'CRUISING SPEED', '3,500 KM/H', 'MACH 3.2 · BEYOND BULLETS', '#d97706', lt, p);
  drawActor(ctx, { role: 'pilot', x: 300, y: 745, s: 350, pose: 'shock', t });
} });

// 37 — 300°C Air Friction -> Full Titanium Body!
SHOTS.push({ start: L(37).start, end: spanEnd(37), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'lab', t, { camX: p * 60 });
  eraBanner(ctx, 'THERMAL SHIELD', '300°C+ गर्मी से बचाने के लिए TITANIUM बॉडी', '#ea580c', lt);
  // Titanium Element Box 3D!
  box3D(ctx, 180, 270, 340, 310, 22, -16, '#334155', '#64748b', '#1e293b', 4);
  tText(ctx, '22', 240, 320, 28, '#38bdf8', '', 0);
  tText(ctx, 'Ti', 350, 420, 108, '#ffffff', '#0284c7', 5);
  tText(ctx, 'TITANIUM ALLOY', 350, 535, 22, '#fde047', '', 0);
  drawJet3D(ctx, 'a12', 940, 440, 1.25, t);
  drawStatCard3D(ctx, 1290, 280, 470, 300, 'AIR FRICTION TEMP', '316 °C', 'ALUMINUM WOULD MELT!', '#ea580c', lt, p);
} });

// 38 — Upside-Down A-12 Mounted on Area 51 Radar Pylon!
SHOTS.push({ start: L(38).start, end: spanEnd(38), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'desert', t, { camX: -p * 70 });
  eraBanner(ctx, 'RADAR TESTING', 'रडार जांच के लिए विमान को खंभे पर उल्टा टांगा!', '#0284c7', lt);
  drawRadarTower3D(ctx, 290, 730, 1.25, t);
  drawActor(ctx, { role: 'scientist', x: 640, y: 745, s: 360, pose: 'point', t });
  embedArtifact(ctx, 'a12_pylon', { x: 1320, y: 470, w: 670, style: 'holo', label: 'REAL ARCHIVAL A-12 RADAR PYLON TEST', stamp: 'REAL PHOTO', lt, t });
} });

// 39 — April 25, 1962 First Flight From Groom Lake
SHOTS.push({ start: L(39).start, end: spanEnd(39), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'desert', t, { camX: p * 150 });
  eraBanner(ctx, '25 APRIL 1962', 'पहली गुप्त उड़ान — लोगों ने समझा स्पेसशिप!', '#d97706', lt);
  ctx.save(); ctx.translate(300 + p * 640, 560 - p * 310); ctx.rotate(-0.34);
  drawJet3D(ctx, 'a12', 0, 0, 1.15, t);
  ctx.restore();
  drawActor(ctx, { role: 'camo', x: 260, y: 745, s: 350, pose: 'shock', t });
  embedArtifact(ctx, 'a12_ramp', { x: 1390, y: 475, w: 620, style: 'recon', label: 'GROOM LAKE A-12 RAMP TEST CREW', lt, t });
} });

// 40 — Fact Check: A-12 OXCART (CIA) vs SR-71 Blackbird (Air Force)
SHOTS.push({ start: L(40).start, end: spanEnd(40), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'hangar', t, { camX: p * 65 });
  eraBanner(ctx, 'FACT CHECK', 'CIA का A-12 अलग था, USAF का SR-71 अलग!', '#059669', lt);
  drawStatCard3D(ctx, 130, 260, 440, 320, '1 SEAT · CIA', 'A-12', 'TRUE AREA 51 PROTOTYPE', '#0284c7', lt, p);
  drawStatCard3D(ctx, 640, 260, 440, 320, '2 SEATS · AIR FORCE', 'SR-71', 'LATER PUBLIC BLACKBIRD', '#475569', lt, p);
  embedArtifact(ctx, 'sr71_top', { x: 1470, y: 470, w: 540, style: 'dossier', label: 'SR-71 BLACKBIRD FAMILY', stamp: 'FACT CHECK', lt, t });
} });

// 41 — Fact Add: Mach-3 D-21 Drone vs 1960s Black & White TV Era
SHOTS.push({ start: L(41).start, end: spanEnd(41), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'briefing', t, { camX: -p * 70 });
  eraBanner(ctx, 'TECH GAP', '1960s में B&W TV, ऊपर सुपरसोनिक D-21 ड्रोन!', '#7c3aed', lt);
  box3D(ctx, 180, 360, 380, 280, 22, -14, '#78350f', '#92400e', '#451a03', 4);
  rrect(ctx, 210, 390, 270, 200, 14); fillStroke(ctx, '#475569', 4);
  tText(ctx, '1960s B&W TV', 345, 490, 26, '#e2e8f0', '', 0);
  tText(ctx, 'VS', 710, 490, 56, '#dc2626', '#ffffff', 6);
  drawJet3D(ctx, 'a12', 1240, 370, 1.35, t);
  drawStatCard3D(ctx, 1020, 520, 640, 210, 'ALSO TESTED AT GROOM LAKE', 'D-21 DRONE', 'UNMANNED MACH 3.3 SPY DRONE', '#7c3aed', lt, p);
} });

// 42 — Captured Enemy Fighter Jets Brought to Area 51
SHOTS.push({ start: L(42).start, end: spanEnd(42), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'hangar', t, { camX: p * 90 });
  eraBanner(ctx, 'FOREIGN TECH', 'दुश्मन के जेट भी यहां गुप्त रूप से उड़ाए गए', '#dc2626', lt);
  drawJet3D(ctx, 'mig', 520 + p * 180, 430, 1.4, t);
  drawActor(ctx, { role: 'agent', x: 240, y: 745, s: 370, pose: 'point', t });
  drawActor(ctx, { role: 'pilot', x: 850, y: 745, s: 360, flip: -1, pose: 'shock', t });
  box3D(ctx, 1180, 300, 580, 310, 22, -16, '#fef2f2', '#ffffff', '#fecaca', 4);
  tText(ctx, 'CAPTURED SOVIET AIRCRAFT', 1470, 375, 22, '#991b1b', '', 0);
  tText(ctx, 'SECRET TESTING', 1470, 465, 44, '#dc2626', '', 0);
} });

// 43 — CIA Acquires Soviet MiG-21 & MiG-17 Secretly
SHOTS.push({ start: L(43).start, end: spanEnd(43), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'desert', t, { camX: p * 100 });
  eraBanner(ctx, 'COVERT OP', 'CIA ने हासिल किए असली MiG-21 और MiG-17', '#b91c1c', lt);
  drawJet3D(ctx, 'mig', 450, 360, 1.25, t);
  drawJet3D(ctx, 'mig', 1120, 450, 1.05, t + 1);
  drawStatCard3D(ctx, 220, 540, 420, 220, 'SOVIET FIGHTER', 'MiG-21', 'TESTED BY US PILOTS', '#dc2626', lt, p);
  drawStatCard3D(ctx, 740, 540, 420, 220, 'SOVIET INTERCEPTOR', 'MiG-17', 'CONSTANT PEG PROGRAM', '#b45309', lt, p);
  drawActor(ctx, { role: 'agent', x: 1520, y: 750, s: 360, flip: -1, pose: 'clipboard', t });
} });

// 44 — Code Names: HAVE DOUGHNUT, HAVE DRILL, HAVE FERRY
SHOTS.push({ start: L(44).start, end: spanEnd(44), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'briefing', t, { camX: -p * 75 });
  eraBanner(ctx, 'CODE NAMES', 'अजीब कोड-नेम वाली गुप्त फाइलें', '#4f46e5', lt);
  const codes = [
    ['PROJECT 1', 'HAVE DOUGHNUT', 'MiG-21 EVALUATION', '#dc2626', 200],
    ['PROJECT 2', 'HAVE DRILL', 'MiG-17F FLIGHT TESTS', '#d97706', 740],
    ['PROJECT 3', 'HAVE FERRY', 'SECOND MiG-17 TRAINER', '#0284c7', 1280],
  ];
  codes.forEach(([sub, main, desc, col, x], idx) => {
    const k = kf(lt, [[idx * 0.25, 0.5], [idx * 0.25 + 0.4, 1, backOut]]);
    ctx.save(); ctx.translate(x + 220, 470); ctx.scale(k, k);
    box3D(ctx, -210, -170, 420, 340, 18, -12, '#fffdf8', '#ffffff', '#e2e8f0', 4);
    ctx.fillStyle = col; ctx.fillRect(-206, -166, 412, 54);
    tText(ctx, sub, 0, -139, 21, '#ffffff', '', 0);
    tText(ctx, main, 0, -25, 36, col, '', 0);
    tText(ctx, desc, 0, 55, 22, '#334155', '', 0);
    ctx.restore();
  });
} });

// 45 — Dogfighting Over Nevada Sky
SHOTS.push({ start: L(45).start, end: spanEnd(45), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'desert', t, { camX: p * 160 });
  eraBanner(ctx, 'MOCK DOGFIGHTS', 'नेवाडा के आसमान में नकली हवाई युद्ध', '#0284c7', lt);
  drawJet3D(ctx, 'mig', 360 + p * 650, 290 + Math.sin(t * 4) * 45, 1.1, t);
  drawJet3D(ctx, 'u2', 640 + p * 680, 420 + Math.cos(t * 4) * 35, 1.0, t + 1);
  drawActor(ctx, { role: 'pilot', x: 300, y: 745, s: 350, pose: 'point', t });
  drawActor(ctx, { role: 'camo', x: 1580, y: 745, s: 350, flip: -1, pose: 'clipboard', t });
} });

// 46 — TOPGUN & Vietnam Air Combat Advantage
SHOTS.push({ start: L(46).start, end: spanEnd(46), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'hangar', t, { camX: -p * 70 });
  eraBanner(ctx, 'TOPGUN ADVANTAGE', 'विमान युद्ध में अमेरिकी जीत कई गुना बढ़ी', '#059669', lt);
  drawStatCard3D(ctx, 200, 260, 520, 340, 'US NAVY KILL RATIO', '2:1 → 12:1', 'AFTER AREA 51 MiG TRAINING', '#059669', lt, p);
  drawJet3D(ctx, 'mig', 1120, 390, 1.25, t);
  drawActor(ctx, { role: 'pilot', x: 1540, y: 745, s: 380, flip: -1, pose: 'handsUp', t });
} });

// 47 — 1970s Stealth Technology Revolution
SHOTS.push({ start: L(47).start, end: spanEnd(47), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'lab', t, { camX: p * 85 });
  eraBanner(ctx, '1970s REVOLUTION', 'STEALTH TECHNOLOGY का जन्म', '#4f46e5', lt);
  drawRadarTower3D(ctx, 290, 730, 1.2, t);
  // Deflecting angled radar beams bouncing away from stealth diamond!
  for (let i = 0; i < 4; i++) {
    const bx = 420 + ((t * 280 + i * 110) % 440);
    line(ctx, bx, 510, bx + 60, 490, 5, '#22c55e');
  }
  line(ctx, 880, 440, 1020, 210, 5, '#ef4444');
  line(ctx, 880, 440, 1060, 680, 5, '#ef4444');
  drawJet3D(ctx, 'f117', 960, 430, 1.3, t);
  embedArtifact(ctx, 'f117_night', { x: 1490, y: 475, w: 500, style: 'recon', label: 'RADAR EVASION TECH', lt, t });
} });

// 48 — Shrinking Radar Signature to Bug/Bird Size
SHOTS.push({ start: L(48).start, end: spanEnd(48), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'twilight', t, { camX: -p * 75 });
  eraBanner(ctx, 'RADAR INVISIBILITY', 'रडार पर विशाल जेट = छोटी चिड़िया या कीड़ा!', '#0d9488', lt);
  drawStatCard3D(ctx, 180, 260, 500, 330, 'NORMAL FIGHTER', '25 m²', 'HUGE RADAR BLIP', '#dc2626', lt, p);
  tText(ctx, 'VS', 765, 425, 58, '#fde047', '#0f172a', 8);
  drawStatCard3D(ctx, 850, 260, 500, 330, 'F-117 STEALTH', '0.001 m²', 'SIZE OF A TINY INSECT!', '#059669', lt, p);
  drawActor(ctx, { role: 'agent', x: 1580, y: 745, s: 360, flip: -1, pose: 'shock', t });
} });

// 49 — 1977 HAVE BLUE Faceted Diamond & Wooden Mock-Up!
SHOTS.push({ start: L(49).start, end: spanEnd(49), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'hangar', t, { camX: p * 85 });
  eraBanner(ctx, '1977 · HAVE BLUE', 'हीरे जैसे कोणीय डिजाइन का पहला प्रोटोटाइप', '#0284c7', lt);
  drawJet3D(ctx, 'f117', 470, 410, 1.35, t);
  drawActor(ctx, { role: 'scientist', x: 240, y: 745, s: 370, pose: 'point', t });
  embedArtifact(ctx, 'have_blue_wood', { x: 1360, y: 475, w: 660, style: 'dossier', label: '1979 WOODEN STEALTH MOCK-UP', stamp: 'LOCKHEED ARCHIVE', lt, t, tilt: -0.02 });
} });

// 50 — Northrop Tacit Blue + F-117 Nighthawk Debut
SHOTS.push({ start: L(50).start, end: spanEnd(50), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'hangar', t, { camX: -p * 75 });
  eraBanner(ctx, 'STEALTH ERA', 'TACIT BLUE और दुनिया का पहला F-117 NIGHTHAWK', '#1d4ed8', lt);
  embedArtifact(ctx, 'f117_sky', { x: 460, y: 470, w: 560, style: 'holo', label: 'F-117 NIGHTHAWK', lt, t });
  drawActor(ctx, { role: 'pilot', x: 930, y: 745, s: 360, pose: 'point', t });
  embedArtifact(ctx, 'stealth_hangar', { x: 1450, y: 470, w: 560, style: 'crt', label: 'NEXT-GEN STEALTH TESTS', lt, t });
} });

// 51 — Silent Night Triangle Passing Witnesses -> Looks Like UFO!
SHOTS.push({ start: L(51).start, end: spanEnd(51), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'twilight', t, { camX: p * 120 });
  eraBanner(ctx, 'NIGHT WITNESSES', 'अंधेरे में शांत त्रिकोण देख लोगों ने समझा UFO!', '#6366f1', lt);
  drawJet3D(ctx, 'f117', 420 + p * 460, 270, 1.25, t);
  drawActor(ctx, { role: 'citizen', x: 340, y: 745, s: 360, pose: 'shock', talk: true, t });
  drawActor(ctx, { role: 'citizen', x: 560, y: 755, s: 340, pose: 'point', t });
  embedArtifact(ctx, 'f117_night', { x: 1420, y: 475, w: 580, style: 'recon', label: 'BLACK TRIANGLE IN NIGHT SKY', lt, t });
} });

// 52 — Military Tech + Alien Lore Merging Together
SHOTS.push({ start: L(52).start, end: spanEnd(52), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'lab', t, { camX: -p * 75 });
  eraBanner(ctx, 'COLLISION COURSE', 'असली विज्ञान + एलियन कल्पनाओं का संगम', '#7c3aed', lt);
  drawJet3D(ctx, 'f117', 430, 390, 1.15, t);
  tText(ctx, '+', 860, 410, 96, '#d97706', '#ffffff', 6);
  drawSaucer3D(ctx, 1340, 390, 1.15, t, { beam: true });
  drawActor(ctx, { role: 'reporter', x: 860, y: 745, s: 360, pose: 'shock', t });
} });

// 53 — 1989 Bomb Drops: Enter Bob Lazar!
SHOTS.push({ start: L(53).start, end: spanEnd(53), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'briefing', t, { camX: p * 85 });
  eraBanner(ctx, '1989 BOMBHELL', 'एक आदमी जिसने AREA 51 की तस्वीर बदल दी!', '#dc2626', lt);
  drawStatCard3D(ctx, 150, 270, 500, 310, 'MAY 1989 INTERVIEW', 'BOB LAZAR', 'THE MAN WHO SPOKE OUT', '#dc2626', lt, p);
  drawActor(ctx, { role: 'reporter', x: 760, y: 745, s: 360, pose: 'shock', talk: true, t });
  embedArtifact(ctx, 'lazar_1989', { x: 1410, y: 475, w: 620, style: 'crt', label: 'KLAS-TV 1989 BROADCAST ("DENNIS")', stamp: 'VIRAL', lt, t });
} });

// 54 — Silhouette "Dennis" & Secret Facility S-4 Claim
SHOTS.push({ start: L(54).start, end: spanEnd(54), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'desert', t, { camX: -p * 80 });
  eraBanner(ctx, 'SECRET SITE S-4', 'GROOM LAKE के पास पहाड़ में गुप्त ठिकाना S-4!', '#b91c1c', lt);
  embedArtifact(ctx, 'lazar_knapp', { x: 460, y: 470, w: 580, style: 'crt', label: 'BOB LAZAR & GEORGE KNAPP', lt, t });
  // Angled Mountain Hangar Door opening inside desert ridge!
  box3D(ctx, 1060, 340, 520, 340, 26, -18, '#78350f', '#92400e', '#451a03', 4);
  rrect(ctx, 1140, 420, 360, 260, 8); fillStroke(ctx, '#1e293b', 4);
  tText(ctx, 'SITE S-4', 1320, 540, 56, '#fde047', '#0f172a', 5);
  drawActor(ctx, { role: 'scientist', x: 930, y: 745, s: 360, pose: 'point', t });
} });

// 55 — 9 Real Alien Spacecraft Inside S-4 Hangars!
SHOTS.push({ start: L(55).start, end: spanEnd(55), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'hangar', t, { camX: p * 95 });
  eraBanner(ctx, 'LAZAR CLAIM #1', 'S-4 में रखे थे 9 असली एलियन स्पेसक्राफ्ट!', '#7c3aed', lt);
  for (let i = 0; i < 3; i++) {
    drawSaucer3D(ctx, 280 + i * 270, 360 + (i % 2) * 55, 0.72, t + i, { beam: i === 1 });
  }
  tText(ctx, '9 ALIEN CRAFT?', 550, 610, 44, '#7c3aed', '#ffffff', 6);
  drawActor(ctx, { role: 'scientist', x: 240, y: 750, s: 350, pose: 'shock', t });
  embedArtifact(ctx, 's4_hangar_green', { x: 1410, y: 475, w: 590, style: 'holo', label: 'S-4 HANGAR REVERSE-ENGINEERING', lt, t });
} });

// 56 — Reverse-Engineering Inside & Biometric Hand Scanner
SHOTS.push({ start: L(56).start, end: spanEnd(56), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'lab', t, { camX: -p * 75 });
  eraBanner(ctx, 'LAZAR CLAIM #2', 'एंटी-ग्रैविटी कॉपी और बायोमेट्रिक हैंड स्कैनर', '#0284c7', lt);
  box3D(ctx, 200, 340, 260, 340, 18, -12, '#1e293b', '#475569', '#0f172a', 4);
  rrect(ctx, 245, 385, 170, 210, 14); fillStroke(ctx, '#052e16', 3, '#22c55e');
  tText(ctx, 'HAND SCAN', 330, 490, 26, '#4ade80', '', 0);
  drawActor(ctx, { role: 'scientist', x: 560, y: 745, s: 370, flip: -1, pose: 'point', t });
  embedArtifact(ctx, 'hangar_41', { x: 1360, y: 475, w: 620, style: 'dossier', label: 'REVERSE ENGINEERING LAB', stamp: 'TOP SECRET', lt, t });
} });

// 57 — Element 115 Anti-Gravity Fuel Claim
SHOTS.push({ start: L(57).start, end: spanEnd(57), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'lab', t, { camX: p * 80 });
  eraBanner(ctx, 'LAZAR CLAIM #3', 'ईंधन: रहस्यमयी ELEMENT 115!', '#dc2626', lt);
  drawAtom115(ctx, 430, 420, 155, t);
  drawActor(ctx, { role: 'scientist', x: 240, y: 750, s: 350, pose: 'shock', t });
  embedArtifact(ctx, 'elem_115', { x: 1360, y: 475, w: 620, style: 'holo', label: 'ATOMIC NUMBER 115 · FUEL?', lt, t });
} });

// 58 — Warping Gravity Field Without Wings or Engines
SHOTS.push({ start: L(58).start, end: spanEnd(58), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'twilight', t, { camX: p * 95 });
  eraBanner(ctx, 'GRAVITY WARP', 'बिना पंख और इंजन के स्पेस-टाइम मोड़कर उड़ान!', '#7c3aed', lt);
  // Bent gravity wave grid arcs under hovering tilted saucer!
  ctx.save(); ctx.translate(580, 410); ctx.rotate(-0.22);
  drawSaucer3D(ctx, 0, -40, 1.35, t, { beam: true, glow: '#fde047' });
  ctx.restore();
  for (let i = 0; i < 4; i++) {
    ctx.beginPath(); ctx.ellipse(580, 560 + i * 22, 220 + i * 35, 22, 0, 0, TAU);
    ctx.strokeStyle = 'rgba(250, 204, 21, 0.65)'; ctx.lineWidth = 3; ctx.stroke();
  }
  drawStatCard3D(ctx, 1180, 290, 540, 320, 'ANTI-GRAVITY DRIVE', 'NO WINGS', 'BENDS GRAVITY FIELD AROUND CRAFT', '#7c3aed', lt, p);
} });

// 59 — Plot Twist: 2003 Synthesized, 2016 Officially Named Moscovium!
SHOTS.push({ start: L(59).start, end: spanEnd(59), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'lab', t, { camX: -p * 75 });
  eraBanner(ctx, 'PLOT TWIST · 2016', 'ELEMENT 115 सच में खोजा गया: MOSCOVIUM!', '#059669', lt);
  drawStatCard3D(ctx, 140, 260, 420, 300, 'LAZAR CLAIM', '1989', 'NOT ON TABLE YET', '#d97706', lt, p);
  tText(ctx, '→', 640, 410, 74, '#059669', '#ffffff', 6);
  drawStatCard3D(ctx, 720, 260, 420, 300, 'LAB DISCOVERY', '2003 / 2016', 'NAMED 115 Mc MOSCOVIUM', '#059669', lt, p);
  embedArtifact(ctx, 'elem_115', { x: 1470, y: 470, w: 540, style: 'dossier', label: '115 Mc MOSCOVIUM OFFICIAL', stamp: 'REAL ELEMENT', lt, t });
} });

// 60 — Science Fact Check: Decays in Fraction of a Second!
SHOTS.push({ start: L(60).start, end: spanEnd(60), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'briefing', t, { camX: p * 60 });
  eraBanner(ctx, 'FACT CHECK', 'MOSCOVIUM अस्थिर है — सेकंड से पहले टूट जाता है!', '#dc2626', lt);
  drawAtom115(ctx, 420, 430, 145, t * 2.2);
  // Animated decay countdown sparks
  for (let i = 0; i < 6; i++) sparkle(ctx, 420 + Math.cos(t * 5 + i) * 180, 430 + Math.sin(t * 5 + i) * 140, 18, 0.85);
  drawStatCard3D(ctx, 980, 270, 700, 350, 'HALF-LIFE REALITY', '< 0.65 SEC', 'DECAYS INSTANTLY · ZERO ANTIGRAVITY PROOF', '#dc2626', lt, p);
} });

// 61 — MIT/Caltech Degree Controversy & 1970s Identimat Scanner
SHOTS.push({ start: L(61).start, end: spanEnd(61), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'briefing', t, { camX: -p * 70 });
  eraBanner(ctx, 'CREDIBILITY DEBATE', 'MIT / CALTECH डिग्रियों का कोई रिकॉर्ड नहीं मिला', '#b45309', lt);
  drawStatCard3D(ctx, 160, 260, 480, 290, 'UNIVERSITY RECORDS', 'NOT FOUND', 'MIT & CALTECH HAVE NO RECORD', '#dc2626', lt, p);
  drawStatCard3D(ctx, 160, 580, 480, 210, 'HAND SCANNER FACT', 'IDENTIMAT', 'PUBLIC DEVICE SINCE 1970s', '#0284c7', lt, p);
  drawActor(ctx, { role: 'scientist', x: 840, y: 745, s: 360, pose: 'shock', t });
  embedArtifact(ctx, 'lazar_lab', { x: 1410, y: 475, w: 580, style: 'dossier', label: 'BOB LAZAR CONTROVERSY', stamp: 'UNVERIFIED', lt, t });
} });

// 62 — Truth or Hoax? #1 UFO Icon Forever
SHOTS.push({ start: L(62).start, end: spanEnd(62), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'desert', t, { camX: p * 85 });
  eraBanner(ctx, 'OPEN QUESTION', 'BOB LAZAR: सच या सदी की सबसे बड़ी कहानी?', '#7c3aed', lt);
  // Tilting 3D Scales of Truth vs Hoax!
  const ang = Math.sin(t * 2.5) * 0.14;
  ctx.save(); ctx.translate(580, 390);
  box3D(ctx, -20, 0, 40, 260, 12, -8, '#475569', '#64748b', '#1e293b');
  ctx.rotate(ang);
  line(ctx, -230, 0, 230, 0, 14, '#d97706');
  rrect(ctx, -310, -40, 160, 80, 14); fillStroke(ctx, '#059669', 4);
  tText(ctx, 'TRUTH?', -230, 0, 26, '#ffffff', '', 0);
  rrect(ctx, 150, -40, 160, 80, 14); fillStroke(ctx, '#dc2626', 4);
  tText(ctx, 'HOAX?', 230, 0, 26, '#ffffff', '', 0);
  ctx.restore();
  embedArtifact(ctx, 'lazar_knapp', { x: 1410, y: 475, w: 580, style: 'crt', label: 'CREATED WORLD #1 UFO MYSTERY', lt, t });
} });

// 63 — Post-1989 Viral Conspiracy Theories
SHOTS.push({ start: L(63).start, end: spanEnd(63), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'viral', t, { camX: p * 90 });
  eraBanner(ctx, 'WILD MYTHS', 'इंटरनेट पर फैले दिमाग घुमाने वाले दावे', '#ec4899', lt);
  const pills = ['40-FLOOR BUNKER', 'ALIEN AUTOPSY', 'STOLEN TECH', 'MOON HOAX', 'TR-3B CRAFT'];
  pills.forEach((lbl, idx) => {
    const x = 340 + idx * 290, y = 340 + Math.sin(t * 3 + idx) * 45;
    rrect(ctx, x - 125, y - 34, 250, 68, 18); fillStroke(ctx, '#ffffff', 4, '#ec4899');
    tText(ctx, lbl, x, y, 21, '#0f172a', '', 0);
  });
  drawActor(ctx, { role: 'reporter', x: 960, y: 745, s: 370, pose: 'shock', talk: true, t });
} });

// 64 — 40-Story Underground Bunker & Maglev Tunnel Myth
SHOTS.push({ start: L(64).start, end: spanEnd(64), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'lab', t, { camX: -p * 75 });
  eraBanner(ctx, 'MYTH CHECK #1', '40 मंजिल गहरा भूमिगत शहर और सुरंगें?', '#0284c7', lt);
  drawStatCard3D(ctx, 160, 270, 440, 320, 'TUNNEL RUMOR', '40 FLOORS', 'SUBTERRANEAN MAGLEV NETWORK?', '#7c3aed', lt, p);
  drawActor(ctx, { role: 'scientist', x: 760, y: 745, s: 360, pose: 'point', t });
  embedArtifact(ctx, 'underground_cutaway', { x: 1410, y: 475, w: 620, style: 'holo', label: 'ALLEGED UNDERGROUND COMPLEX', stamp: 'MYTH', lt, t });
} });

// 65 — Hangar 18 Alien Cryo-Tanks & Autopsy Myth
SHOTS.push({ start: L(65).start, end: spanEnd(65), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'lab', t, { camX: p * 80 });
  eraBanner(ctx, 'HANGAR 18 MYTH', 'कांच के टैंकों में मरे ग्रे एलियंस और ऑटोप्सी?', '#0d9488', lt);
  cyl3D(ctx, 250, 730, 74, 20, 300, '#10b981', '#d1fae5', t, true);
  drawActor(ctx, { role: 'alien', x: 250, y: 695, s: 240, shadow: false, t });
  embedArtifact(ctx, 'cryo_tank', { x: 760, y: 475, w: 470, style: 'crt', label: 'CRYO STASIS RUMOR', lt, t });
  embedArtifact(ctx, 'multi_pods', { x: 1410, y: 475, w: 580, style: 'dossier', label: 'HANGAR 18 CLAIMS', stamp: 'SCI-FI MYTH', lt, t });
} });

// 66 — Reality Check: Nuclear Test Craters, No Alien City
SHOTS.push({ start: L(66).start, end: spanEnd(66), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'desert', t, { camX: p * 80 });
  eraBanner(ctx, 'REALITY CHECK', 'ज़मीन के नीचे सिर्फ पुराने परमाणु गड्ढे, एलियन शहर नहीं!', '#059669', lt);
  drawStatCard3D(ctx, 160, 260, 560, 340, 'GEOLOGICAL REALITY', 'NO ALIEN LABS', 'OLD NEVADA NUCLEAR TEST BUNKERS EXIST', '#059669', lt, p);
  drawActor(ctx, { role: 'scientist', x: 840, y: 745, s: 360, pose: 'point', t });
  embedArtifact(ctx, 'lab_exam', { x: 1420, y: 475, w: 580, style: 'dossier', label: 'NO CREDIBLE EVIDENCE', stamp: 'MYTH BUSTED', lt, t });
} });

// 67 — Myth #2: Night Vision, Microchips, Fiber Optics Stolen From Aliens?
SHOTS.push({ start: L(67).start, end: spanEnd(67), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'lab', t, { camX: -p * 70 });
  eraBanner(ctx, 'MYTH CHECK #2', 'MICROCHIPS और FIBER OPTICS एलियन से चुराए गए?', '#7c3aed', lt);
  const tech = [['NIGHT VISION', 310], ['MICROCHIPS', 730], ['FIBER OPTICS', 1150], ['LASERS', 1570]];
  tech.forEach(([lbl, x], idx) => {
    drawStatCard3D(ctx, x - 185, 290, 370, 280, `TECH #${idx + 1}`, 'MYTH?', lbl, '#7c3aed', lt, p);
  });
  drawActor(ctx, { role: 'alien', x: 960, y: 745, s: 340, pose: 'shock', t });
} });

// 68 — Fact Check: Bell Labs & Fairchild Human Scientists Built Every One!
SHOTS.push({ start: L(68).start, end: spanEnd(68), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'briefing', t, { camX: p * 65 });
  eraBanner(ctx, '100% HUMAN INVENTED', 'BELL LABS और FAIRCHILD के इंसानी वैज्ञानिकों ने बनाए!', '#059669', lt);
  drawStatCard3D(ctx, 180, 260, 520, 320, 'BELL LABS (1947)', 'TRANSISTOR', 'INVENTED BY HUMAN PHYSICISTS', '#059669', lt, p);
  drawStatCard3D(ctx, 760, 260, 520, 320, 'FAIRCHILD (1959)', 'SILICON CHIP', 'CLEAR DOCUMENTED PATENTS', '#0284c7', lt, p);
  drawActor(ctx, { role: 'scientist', x: 1520, y: 745, s: 380, flip: -1, pose: 'handsUp', t });
} });

// 69 — NEW VIRAL MYTH: Did NASA Fake 1969 Apollo Moon Landing Inside Area 51?!
SHOTS.push({ start: L(69).start, end: spanEnd(69), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'twilight', t, { camX: p * 95 });
  eraBanner(ctx, 'VIRAL MYTH #3', '1969 MOON LANDING क्या AREA 51 में शूट हुई थी?', '#d97706', lt);
  drawStatCard3D(ctx, 160, 260, 520, 330, 'CONSPIRACY CLAIM', 'FAKE MOON?', 'CLAIMED STUDIO DESERT CRATERS', '#d97706', lt, p);
  drawActor(ctx, { role: 'reporter', x: 820, y: 745, s: 360, pose: 'point', t });
  embedArtifact(ctx, 'moon_apollo', { x: 1410, y: 475, w: 600, style: 'dossier', label: 'APOLLO 11 · JULY 20, 1969', stamp: 'MYTH CHECK', lt, t });
} });

// 70 — Apollo 11 Fact Proof: Soviet Tracking & Moon Laser Retroreflectors!
SHOTS.push({ start: L(70).start, end: spanEnd(70), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'lab', t, { camX: -p * 75 });
  eraBanner(ctx, 'SCIENTIFIC PROOF', 'सोवियत रडार और चांद के LASER REFLECTOR सबूत!', '#059669', lt);
  circle(ctx, 380, 280, 72); fillStroke(ctx, '#e2e8f0', 4, '#475569');
  // Laser beam bouncing Earth -> Moon -> Earth!
  line(ctx, 260, 650, 380, 280, 6, '#22c55e');
  line(ctx, 380, 280, 520, 650, 6, '#ef4444');
  drawStatCard3D(ctx, 640, 270, 500, 320, 'PROOF #1 · USSR', 'TRACKED LIVE', 'RIVAL USSR VERIFIED APOLLO RADIO', '#dc2626', lt, p);
  drawStatCard3D(ctx, 1200, 270, 520, 320, 'PROOF #2 · LASER', 'RETROREFLECTOR', 'STILL BOUNCES EARTH LASERS TODAY!', '#059669', lt, p);
  drawActor(ctx, { role: 'scientist', x: 380, y: 745, s: 340, pose: 'point', t });
} });

// 71 — Secret Craft Rumors: Project Aurora & TR-3B Black Triangle
SHOTS.push({ start: L(71).start, end: spanEnd(71), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'twilight', t, { camX: p * 90 });
  eraBanner(ctx, 'UNVERIFIED CRAFT', 'PROJECT AURORA और TR-3B काले त्रिकोण के दावे', '#6366f1', lt);
  embedArtifact(ctx, 'uap_beam', { x: 480, y: 475, w: 580, style: 'crt', label: 'TR-3B ANTI-GRAVITY RUMOR', stamp: 'NO PROOF', lt, t });
  drawJet3D(ctx, 'f117', 990, 290, 1.0, t);
  embedArtifact(ctx, 'desert_glow_ufo', { x: 1440, y: 475, w: 550, style: 'holo', label: 'PROJECT AURORA MYTH', lt, t });
} });

// 72 — Las Vegas Airport Real Fact: JANET Flights!
SHOTS.push({ start: L(72).start, end: spanEnd(72), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'desert', t, { camX: p * 120 });
  eraBanner(ctx, '100% REAL FACT', 'LAS VEGAS से उड़ने वाली रहस्यमयी JANET FLIGHTS', '#dc2626', lt);
  drawJet3D(ctx, 'janet', 480 + p * 340, 370, 1.35, t);
  box3D(ctx, 1100, 280, 620, 340, 22, -16, '#fffdf8', '#ffffff', '#fecaca', 4);
  tText(ctx, 'HARRY REID AIRPORT · LAS VEGAS', 1410, 345, 22, '#64748b', '', 0);
  tText(ctx, 'JANET AIRLINES', 1410, 435, 52, '#dc2626', '', 0);
  tText(ctx, 'WHITE 737 · RED STRIPE · ZERO LOGO', 1410, 525, 22, '#0f172a', '', 0);
  drawActor(ctx, { role: 'agent', x: 300, y: 745, s: 360, pose: 'point', t });
} });

// 73 — Unmarked White Boeing 737 with Red Stripe
SHOTS.push({ start: L(73).start, end: spanEnd(73), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'hangar', t, { camX: -p * 95 });
  eraBanner(ctx, 'UNMARKED FLEET', 'बिना लोगो वाला सफेद BOEING 737 + लाल पट्टी', '#b91c1c', lt);
  drawJet3D(ctx, 'janet', 780, 410, 1.85, t);
  drawStatCard3D(ctx, 180, 550, 460, 210, 'TAIL NUMBERS', '6 BOEING 737s', 'NO AIRLINE BRANDING AT ALL', '#dc2626', lt, p);
  drawActor(ctx, { role: 'pilot', x: 1520, y: 745, s: 370, flip: -1, pose: 'walk', t });
} });

// 74 — Callsign JANET: "Just Another Non-Existent Terminal"
SHOTS.push({ start: L(74).start, end: spanEnd(74), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'briefing', t, { camX: p * 70 });
  eraBanner(ctx, 'CALLSIGN: JANET', 'मजाकिया नाम: "JUST ANOTHER NON-EXISTENT TERMINAL"', '#d97706', lt);
  drawStatCard3D(ctx, 180, 270, 620, 340, 'AIR TRAFFIC RADIO', 'CALLSIGN: JANET', '"JUST ANOTHER NON-EXISTENT TERMINAL"', '#d97706', lt, p);
  drawJet3D(ctx, 'janet', 1240, 380, 1.35, t);
  drawActor(ctx, { role: 'reporter', x: 1520, y: 745, s: 350, flip: -1, pose: 'shock', talk: true, t });
} });

// 75 — Daily Commute: Las Vegas <-> Groom Lake & Tonopah
SHOTS.push({ start: L(75).start, end: spanEnd(75), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'desert', t, { camX: p * 120 });
  eraBanner(ctx, 'DAILY SHUTTLE', 'LAS VEGAS ⇄ GROOM LAKE ⇄ TONOPAH', '#0284c7', lt);
  box3D(ctx, 180, 300, 340, 170, 16, -10, '#ffffff', '#f8fafc', '#cbd5e1', 4);
  tText(ctx, 'LAS VEGAS (LAS)', 350, 385, 28, '#0f172a', '', 0);
  line(ctx, 520, 385, 1140, 385, 6, '#dc2626');
  drawJet3D(ctx, 'janet', 550 + p * 560, 340, 0.85, t);
  embedArtifact(ctx, 'groom_map', { x: 1420, y: 475, w: 580, style: 'recon', label: 'DAILY RESTRICTED FLIGHT CORRIDOR', lt, t });
  drawActor(ctx, { role: 'scientist', x: 350, y: 745, s: 350, pose: 'walk', t });
} });

// 76 — Confirmed in CIA Files: Secret Worker Shuttle So Nobody Notices
SHOTS.push({ start: L(76).start, end: spanEnd(76), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'briefing', t, { camX: -p * 65 });
  eraBanner(ctx, 'CIA DOCUMENTS', 'कार के बजाय सीधी गुप्त हवाई शटल व्यवस्था', '#059669', lt);
  drawStatCard3D(ctx, 180, 270, 560, 340, 'CIA ARCHIVE FACT', 'ZERO CARS', 'SECRET SHUTTLE KEPT WORKERS HIDDEN', '#059669', lt, p);
  drawActor(ctx, { role: 'scientist', x: 890, y: 745, s: 360, pose: 'walk', t });
  embedArtifact(ctx, 'paradise_ranch', { x: 1410, y: 475, w: 580, style: 'dossier', label: '1950s GROOM LAKE SHUTTLE LOGS', stamp: 'CONFIRMED', lt, t });
} });

// 77 — What Happens If You Drive Toward the Gate?
SHOTS.push({ start: L(77).start, end: spanEnd(77), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'desert', t, { camX: p * 140 });
  eraBanner(ctx, 'GROUND SECURITY', 'अगर कोई आम यात्री AREA 51 के गेट तक पहुंचे?', '#d97706', lt);
  drawFenceZone3D(ctx, 220, 745, 580, t);
  drawActor(ctx, { role: 'citizen', x: 150 + p * 140, y: 755, s: 360, pose: 'walk', t });
  embedArtifact(ctx, 'fence_warn', { x: 1400, y: 475, w: 620, style: 'dossier', label: 'ACTUAL PERIMETER BOUNDARY LINE', stamp: 'STOP HERE', lt, t });
} });

// 78 — Fine, Arrest, or Deadly Force Authorized Signs
SHOTS.push({ start: L(78).start, end: spanEnd(78), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'desert', t, { camX: -p * 80 });
  eraBanner(ctx, 'WARNINGS', 'जुर्माना, गिरफ्तारी या गोली तक का आदेश!', '#dc2626', lt);
  drawFenceZone3D(ctx, 180, 755, 620, t);
  drawStatCard3D(ctx, 980, 270, 740, 350, 'TRESPASS PENALTIES', 'WARNING!', 'HEAVY FINE · FEDERAL ARREST · DEADLY FORCE', '#dc2626', lt, p);
} });

// 79 — Buried Sensors, Ridge Cameras & Radar Tracking Miles Away
SHOTS.push({ start: L(79).start, end: spanEnd(79), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'desert', t, { camX: p * 95 });
  eraBanner(ctx, 'SENSOR GRID', 'ज़मीन में दबे सेंसर और पहाड़ियों पर लॉन्ग-रेंज कैमरे', '#0284c7', lt);
  drawRadarTower3D(ctx, 290, 725, 1.3, t);
  // Concentric ground seismic/magnetic sensor ripples!
  for (let i = 0; i < 4; i++) {
    const r = ((t * 95 + i * 50) % 210) + 20;
    ellipse(ctx, 640, 735, r, r * 0.25, 0);
    ctx.strokeStyle = 'rgba(220, 38, 38, 0.55)'; ctx.lineWidth = 3.5; ctx.stroke();
  }
  drawActor(ctx, { role: 'citizen', x: 640, y: 740, s: 330, pose: 'shock', t });
  embedArtifact(ctx, 'camo_cam', { x: 1390, y: 475, w: 620, style: 'recon', label: 'LONG-RANGE PERIMETER OPTICS', stamp: 'LOCKED ON', lt, t });
} });

// 80 — White 4x4 Truck on Hill Ridge: "Camo Dudes"
SHOTS.push({ start: L(80).start, end: spanEnd(80), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'desert', t, { camX: p * 110 });
  eraBanner(ctx, 'THE CAMO DUDES', 'सफेद 4x4 गाड़ी में दूर से निगरानी करते गार्ड्स', '#4d7c0f', lt);
  // Stylized 3D White 4x4 Pickup Truck on desert ridge!
  box3D(ctx, 280, 560, 420, 110, 22, -14, '#ffffff', '#f8fafc', '#cbd5e1', 4);
  box3D(ctx, 370, 480, 210, 80, 22, -14, '#e2e8f0', '#ffffff', '#94a3b8', 4);
  for (const wx of [350, 620]) { circle(ctx, wx, 680, 42); fillStroke(ctx, '#1e293b', 4); circle(ctx, wx, 680, 18); fillStroke(ctx, '#cbd5e1', 3); }
  drawActor(ctx, { role: 'camo', x: 840, y: 745, s: 380, flip: -1, pose: 'point', t });
  drawStatCard3D(ctx, 1140, 280, 600, 330, 'PRIVATE SECURITY', 'CAMO DUDES', 'SILENT WATCH FROM DESERT RIDGES', '#4d7c0f', lt, p);
} });

// 81 — Cross the Line -> Lincoln County Sheriff Arrests You!
SHOTS.push({ start: L(81).start, end: spanEnd(81), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'desert', t, { camX: -p * 75 });
  eraBanner(ctx, 'BORDER CROSSED', 'सीमा पार करते ही तुरंत गिरफ्तारी!', '#dc2626', lt);
  drawFenceZone3D(ctx, 140, 745, 500, t);
  drawActor(ctx, { role: 'citizen', x: 760, y: 745, s: 360, pose: 'handsUp', t });
  drawActor(ctx, { role: 'camo', x: 990, y: 745, s: 370, flip: -1, pose: 'point', t });
  // Police flashing siren light card!
  box3D(ctx, 1180, 290, 560, 320, 22, -16, '#fef2f2', '#ffffff', '#fecaca', 4);
  circle(ctx, 1460, 370, 36);
  fillStroke(ctx, Math.sin(t * 14) > 0 ? '#ef4444' : '#3b82f6', 4);
  tText(ctx, 'COUNTY SHERIFF', 1460, 465, 36, '#0f172a', '', 0);
  tText(ctx, 'IMMEDIATE DETENTION & FINE', 1460, 525, 22, '#dc2626', '', 0);
} });

// 82 — Dark Human Controversy: Inside Worker Safety & Health
SHOTS.push({ start: L(82).start, end: spanEnd(82), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'hangar', t, { camX: p * 60 });
  eraBanner(ctx, 'HUMAN COST', 'एलियन नहीं — खुद कर्मचारियों की जान का मामला!', '#b45309', lt);
  drawStatCard3D(ctx, 180, 270, 540, 330, 'BEYOND UFOs', 'REAL WORKERS', 'EXPOSED TO TOXIC SECRET CHEMICALS', '#b45309', lt, p);
  drawActor(ctx, { role: 'scientist', x: 960, y: 745, s: 380, pose: 'shock', t });
  box3D(ctx, 1280, 440, 200, 260, 20, -14, '#f59e0b', '#fbbf24', '#b45309', 4);
  tText(ctx, 'HAZARD', 1380, 570, 28, '#0f172a', '#ffffff', 4);
} });

// 83 — 1990s Lawsuit: Kasza v. Browner
SHOTS.push({ start: L(83).start, end: spanEnd(83), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'briefing', t, { camX: -p * 70 });
  eraBanner(ctx, 'FEDERAL LAWSUIT · 1994', 'KASZA v. BROWNER: सरकार के खिलाफ मुकदमा', '#dc2626', lt);
  box3D(ctx, 200, 480, 480, 220, 24, -14, '#78350f', '#92400e', '#451a03', 4);
  drawActor(ctx, { role: 'president', x: 440, y: 470, s: 290, pose: 'point', t });
  drawActor(ctx, { role: 'citizen', x: 860, y: 745, s: 360, flip: -1, pose: 'handsUp', t });
  drawStatCard3D(ctx, 1140, 260, 580, 340, 'FEDERAL COURT', 'KASZA v. BROWNER', 'WORKERS DEMANDED ENVIRONMENTAL JUSTICE', '#dc2626', lt, p);
} });

// 84 — Open Burn Pits & Toxic Stealth Coatings Smoke
SHOTS.push({ start: L(84).start, end: spanEnd(84), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'desert', t, { camX: p * 85 });
  eraBanner(ctx, 'TOXIC BURN PITS', 'खुले गड्ढों में जहरीले स्टेल्थ केमिकल्स जलाए जाते थे', '#ea580c', lt);
  // Open burn pit + rising toxic smoke puffs
  ellipse(ctx, 470, 725, 190, 44, 0); fillStroke(ctx, '#451a03', 4);
  for (let i = 0; i < 6; i++) {
    const sy = 690 - ((t * 85 + i * 65) % 360);
    circle(ctx, 470 + Math.sin(t * 2 + i) * 35, sy, 36 + (690 - sy) * 0.08);
    ctx.fillStyle = 'rgba(100, 116, 139, 0.45)'; ctx.fill();
  }
  drawActor(ctx, { role: 'scientist', x: 840, y: 745, s: 360, flip: -1, pose: 'shock', t });
  drawStatCard3D(ctx, 1160, 270, 560, 330, 'HEALTH IMPACT', 'TOXIC SMOKE', 'WORKERS FELL SEVERELY ILL & FILED SUIT', '#ea580c', lt, p);
} });

// 85 — State Secrets Privilege Halts Investigation
SHOTS.push({ start: L(85).start, end: spanEnd(85), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'briefing', t, { camX: -p * 65 });
  eraBanner(ctx, 'LEGAL BLOCK', '"STATE SECRETS PRIVILEGE" से जांच रोक दी गई', '#991b1b', lt);
  box3D(ctx, 220, 280, 580, 350, 22, -16, '#991b1b', '#dc2626', '#7f1d1d', 5);
  tText(ctx, 'COURT ORDER SEALED', 510, 350, 24, '#fecaca', '', 0);
  tText(ctx, 'STATE SECRETS', 510, 435, 52, '#ffffff', '', 0);
  tText(ctx, 'NO ACCESS GRANTED', 510, 520, 26, '#fde047', '', 0);
  drawActor(ctx, { role: 'agent', x: 960, y: 745, s: 380, pose: 'point', t });
  embedArtifact(ctx, 'blue_book', { x: 1470, y: 475, w: 500, style: 'dossier', label: 'CLASSIFIED EXEMPTION', stamp: 'REDACTED', lt, t });
} });

// 86 — 1995 Bill Clinton Signs Presidential Determination 95-45
SHOTS.push({ start: L(86).start, end: spanEnd(86), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'briefing', t, { camX: p * 60 });
  eraBanner(ctx, '1995 EXEMPTION', 'BILL CLINTON ने साइन किया PD 95-45', '#1d4ed8', lt);
  box3D(ctx, 220, 490, 520, 200, 24, -14, '#78350f', '#92400e', '#451a03', 4);
  drawActor(ctx, { role: 'president', x: 480, y: 480, s: 320, pose: 'clipboard', talk: true, t });
  drawStatCard3D(ctx, 1020, 260, 680, 350, 'PRESIDENTIAL ORDER · 1995', 'PD 95-45', 'EXEMPTED GROOM LAKE FROM PUBLIC LAWS', '#1d4ed8', lt, p);
} });

// 87 — Silence Broken After Decades (2013!)
SHOTS.push({ start: L(87).start, end: spanEnd(87), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'hangar', t, { camX: p * 85 });
  eraBanner(ctx, 'BREAKTHROUGH · 2013', 'दशकों की चुप्पी आखिरकार टूट गई!', '#059669', lt);
  const yr = Math.round(lerp(1955, 2013, easeOut(clamp(p * 1.25))));
  box3D(ctx, 260, 280, 560, 260, 24, -14, '#ecfdf5', '#ffffff', '#6ee7b7', 4);
  tText(ctx, `${yr}`, 540, 405, 118, '#059669', '#ffffff', 6);
  drawActor(ctx, { role: 'reporter', x: 1000, y: 745, s: 370, pose: 'handsUp', talk: true, t });
  embedArtifact(ctx, 'groom_map', { x: 1470, y: 475, w: 520, style: 'dossier', label: 'SILENCE BROKEN (2013)', stamp: 'DECLASSIFIED', lt, t });
} });

// 88 — 2005 Jeffrey Richelson FOIA Request
SHOTS.push({ start: L(88).start, end: spanEnd(88), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'briefing', t, { camX: -p * 70 });
  eraBanner(ctx, 'FOIA · 2005', 'JEFFREY RICHELSON ने मांगे सरकारी दस्तावेज', '#0284c7', lt);
  drawActor(ctx, { role: 'scientist', x: 340, y: 745, s: 370, pose: 'point', t });
  drawStatCard3D(ctx, 640, 270, 520, 320, 'FREEDOM OF INFO ACT', 'FOIA 2005', 'GWU NATIONAL SECURITY ARCHIVE', '#0284c7', lt, p);
  embedArtifact(ctx, 'blue_book', { x: 1480, y: 475, w: 540, style: 'dossier', label: 'DECLASSIFICATION REQUEST', lt, t, tilt: 0.03 });
} });

// 89 — August 2013: CIA Releases 400 Pages Admitting Groom Lake & Area 51
SHOTS.push({ start: L(89).start, end: spanEnd(89), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'hangar', t, { camX: p * 95 });
  eraBanner(ctx, 'AUGUST 2013', 'CIA ने जारी किए 400 पन्ने — नक्शे पर कबूला AREA 51', '#059669', lt);
  drawStatCard3D(ctx, 150, 260, 480, 320, 'CIA FOIA RELEASE', '400 PAGES', 'AREA 51 OFFICIALLY CONFIRMED!', '#059669', lt, p);
  drawActor(ctx, { role: 'reporter', x: 790, y: 745, s: 360, pose: 'shock', t });
  embedArtifact(ctx, 'groom_map', { x: 1410, y: 475, w: 600, style: 'dossier', label: 'AUGUST 2013 OFFICIAL CIA MAP', stamp: 'CONFIRMED', lt, t });
} });

// 90 — Dec 2013 Barack Obama Becomes 1st President to Say "Area 51" Publicly
SHOTS.push({ start: L(90).start, end: spanEnd(90), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'briefing', t, { camX: -p * 65 });
  eraBanner(ctx, 'DECEMBER 2013', 'BARACK OBAMA बने पहले राष्ट्रपति जिन्होंने नाम लिया!', '#1d4ed8', lt);
  box3D(ctx, 260, 460, 320, 240, 20, -12, '#78350f', '#92400e', '#451a03', 4);
  drawActor(ctx, { role: 'president', x: 420, y: 745, s: 370, pose: 'point', talk: true, t });
  box3D(ctx, 620, 250, 440, 140, 14, -10, '#ffffff', '#f8fafc', '#cbd5e1', 4);
  tText(ctx, '"AREA 51!"', 840, 320, 52, '#dc2626', '', 0);
  drawStatCard3D(ctx, 1160, 280, 560, 330, 'HISTORY MADE · 2013', '1ST PRESIDENT', 'KENNEDY CENTER HONORS SPEECH', '#1d4ed8', lt, p);
} });

// 91 — Files Showed U-2 & A-12 Tests (No Alien Bodies)
SHOTS.push({ start: L(91).start, end: spanEnd(91), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'lab', t, { camX: p * 75 });
  eraBanner(ctx, 'INSIDE THE FILES', 'फाइलों में मिले U-2 और A-12 के सबूत, एलियन नहीं', '#0284c7', lt);
  embedArtifact(ctx, 'u2_pair', { x: 440, y: 470, w: 540, style: 'dossier', label: 'CONFIRMED: U-2 SPY FLIGHTS', stamp: 'REAL', lt, t });
  drawActor(ctx, { role: 'scientist', x: 940, y: 745, s: 350, pose: 'point', t });
  embedArtifact(ctx, 'a12_ramp', { x: 1440, y: 470, w: 560, style: 'dossier', label: 'CONFIRMED: A-12 OXCART', stamp: 'REAL', lt, t });
} });

// 92 — Answers Ignited Internet Curiosity Even More!
SHOTS.push({ start: L(92).start, end: spanEnd(92), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'viral', t, { camX: p * 95 });
  eraBanner(ctx, 'CURIOSITY EXPLODES', 'जिज्ञासा शांत नहीं हुई — बल्कि और भड़क उठी!', '#ec4899', lt);
  for (let i = 0; i < 6; i++) {
    const qx = 260 + i * 270, qy = 320 + Math.sin(t * 4 + i * 1.1) * 60;
    circle(ctx, qx, qy, 58); fillStroke(ctx, '#ffffff', 4, '#ec4899');
    tText(ctx, '?', qx, qy + 4, 58, '#ec4899', '', 0);
  }
  drawActor(ctx, { role: 'reporter', x: 960, y: 745, s: 360, pose: 'handsUp', t });
} });

// 93 — 2019 Viral Madness Put Entire US Military on Alert!
SHOTS.push({ start: L(93).start, end: spanEnd(93), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'viral', t, { camX: -p * 85 });
  eraBanner(ctx, '2019 INTERNET STORM', 'एक मजाक ने पूरी अमेरिकी सेना को अलर्ट कर दिया!', '#db2777', lt);
  drawStatCard3D(ctx, 180, 270, 560, 330, 'JUNE 2019 MEME', 'VIRAL STORM', 'FACEBOOK JOKE ALERTED THE PENTAGON', '#db2777', lt, p);
  drawActor(ctx, { role: 'agent', x: 940, y: 745, s: 370, pose: 'shock', t });
  embedArtifact(ctx, 'storm_crowd', { x: 1450, y: 475, w: 560, style: 'dossier', label: 'STORM AREA 51 MEME WAVE', lt, t });
} });

// 94 — Matty Roberts Event: "Storm Area 51 — They Can't Stop All of Us"
SHOTS.push({ start: L(94).start, end: spanEnd(94), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'viral', t, { camX: p * 85 });
  eraBanner(ctx, 'THE FACEBOOK EVENT', '"THEY CAN\'T STOP ALL OF US" — MATTY ROBERTS', '#2563eb', lt);
  box3D(ctx, 180, 260, 740, 380, 24, -16, '#ffffff', '#f8fafc', '#cbd5e1', 4);
  ctx.fillStyle = '#2563eb'; ctx.fillRect(184, 264, 732, 64);
  tText(ctx, 'FACEBOOK EVENT · CREATED BY MATTY ROBERTS', 550, 296, 22, '#ffffff', '', 0);
  tText(ctx, 'STORM AREA 51', 550, 415, 58, '#dc2626', '', 0);
  tText(ctx, '"THEY CAN\'T STOP ALL OF US"', 550, 505, 30, '#0f172a', '', 0);
  drawActor(ctx, { role: 'naruto', x: 1180, y: 745, s: 360, pose: 'point', talk: true, t });
  drawActor(ctx, { role: 'alien', x: 1560, y: 745, s: 340, pose: 'shock', t });
} });

// 95 — Hilarious Squad Performing "Naruto Run" Faster Than Bullets!
SHOTS.push({ start: L(95).start, end: spanEnd(95), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'desert', t, { camX: p * 210 });
  eraBanner(ctx, 'NARUTO RUN MEME', '"गोलियों से तेज़ भागने के लिए NARUTO RUN!"', '#0284c7', lt);
  for (let i = 0; i < 4; i++) {
    const nx = ((180 + i * 320 + p * 680) % 1750);
    drawActor(ctx, { role: 'naruto', x: nx, y: 745 - (i % 2) * 18, s: 330, pose: 'naruto', t: t + i * 0.4 });
  }
  drawFenceZone3D(ctx, 1340, 745, 480, t);
} });

// 96 — RSVP Counter Spins to 2,000,000+ & Pentagon Warning
SHOTS.push({ start: L(96).start, end: spanEnd(96), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'viral', t, { camX: -p * 75 });
  eraBanner(ctx, '2 MILLION+ RSVPs', '20 लाख लोगों ने कहा "हम आ रहे हैं!"', '#dc2626', lt);
  const cnt = Math.round(easeOut(clamp(p * 1.15)) * 2140000).toLocaleString();
  box3D(ctx, 200, 260, 780, 330, 24, -16, '#0f172a', '#1e293b', '#020617', 5);
  tText(ctx, 'PEOPLE MARKED "GOING"', 590, 325, 24, '#94a3b8', '', 0);
  tText(ctx, `${cnt}+`, 590, 445, 92, '#fde047', '#dc2626', 5);
  drawActor(ctx, { role: 'agent', x: 1220, y: 745, s: 380, pose: 'shock', t });
  drawStatCard3D(ctx, 1360, 280, 420, 280, 'US AIR FORCE', 'WARNING!', 'DO NOT ENTER AREA 51', '#dc2626', lt, p);
} });

// 97 — Sept 20, 2019 Reality in Tiny Rachel, Nevada: ~2,000–3,000 People
SHOTS.push({ start: L(97).start, end: spanEnd(97), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'desert', t, { camX: p * 95 });
  eraBanner(ctx, '20 SEPT 2019 · RACHEL, NV', '20 लाख दावों के मुकाबले पहुंचे सिर्फ ~2,500 लोग', '#d97706', lt);
  drawStatCard3D(ctx, 150, 260, 480, 320, 'ACTUAL TURNOUT', '~2,500', 'IN TINY RACHEL TOWN (POP 54)', '#d97706', lt, p);
  drawActor(ctx, { role: 'citizen', x: 740, y: 745, s: 340, pose: 'handsUp', t });
  drawActor(ctx, { role: 'naruto', x: 960, y: 745, s: 340, pose: 'happy', t });
  embedArtifact(ctx, 'storm_crowd', { x: 1410, y: 475, w: 620, style: 'dossier', label: 'SEPT 20, 2019 GATE GATHERING', stamp: 'PEACEFUL', lt, t });
} });

// 98 — Green Inflatable Aliens, Posters, Music Festival — Fence Intact!
SHOTS.push({ start: L(98).start, end: spanEnd(98), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'twilight', t, { camX: -p * 75 });
  eraBanner(ctx, 'ALIENSTOCK FESTIVAL', 'जश्न, पोस्टर और म्यूजिक — पर सुरक्षा नहीं टूटी!', '#10b981', lt);
  drawFenceZone3D(ctx, 140, 745, 500, t);
  drawActor(ctx, { role: 'alien', x: 760, y: 745, s: 360, pose: 'handsUp', t });
  drawActor(ctx, { role: 'camo', x: 380, y: 745, s: 350, pose: 'idle', t });
  embedArtifact(ctx, 'storm_alien', { x: 1410, y: 475, w: 600, style: 'crt', label: 'DESERT PARTY · ZERO BREACH', lt, t });
} });

// 99 — Final Big Question: Did US Govt Stop Researching UFOs?
SHOTS.push({ start: L(99).start, end: spanEnd(99), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'twilight', t, { camX: p * 85 });
  eraBanner(ctx, 'LAST QUESTION', 'क्या सरकार ने UFO की जांच बंद कर दी है?', '#6366f1', lt);
  drawRadarTower3D(ctx, 320, 725, 1.35, t);
  drawSaucer3D(ctx, 780, 310, 1.15, t, { beam: false });
  tText(ctx, '?', 1080, 340, 150, '#fde047', '#0f172a', 8);
  drawActor(ctx, { role: 'reporter', x: 1440, y: 745, s: 380, flip: -1, pose: 'point', talk: true, t });
} });

// 100 — 1952–1969 Project Blue Book: 12,618 Cases Investigated!
SHOTS.push({ start: L(100).start, end: spanEnd(100), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'briefing', t, { camX: -p * 65 });
  eraBanner(ctx, '1952–1969 · BLUE BOOK', '12,618 UFO रिपोर्ट्स की वैज्ञानिक जांच', '#1d4ed8', lt);
  drawStatCard3D(ctx, 160, 260, 500, 330, 'PROJECT BLUE BOOK', '12,618', 'CASES ANALYZED BY US AIR FORCE', '#1d4ed8', lt, p);
  drawActor(ctx, { role: 'agent', x: 820, y: 745, s: 360, pose: 'clipboard', t });
  embedArtifact(ctx, 'blue_book', { x: 1400, y: 475, w: 620, style: 'dossier', label: 'OFFICIAL FEB 1966 REPORT', stamp: 'BLUE BOOK', lt, t });
} });

// 101 — April 2020: Pentagon Declassifies FLIR1, GIMBAL & GOFAST UAP Videos!
SHOTS.push({ start: L(101).start, end: spanEnd(101), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'lab', t, { camX: p * 85 });
  eraBanner(ctx, 'APRIL 2020 · PENTAGON', 'पेंटागन ने खुद जारी किए 3 असली UAP वीडियो!', '#0284c7', lt);
  drawStatCard3D(ctx, 140, 260, 480, 330, 'NAVY FIGHTER HUD', '3 VIDEOS', 'FLIR1 · GIMBAL · GOFAST (OFFICIAL)', '#0284c7', lt, p);
  drawActor(ctx, { role: 'pilot', x: 800, y: 745, s: 360, pose: 'shock', t });
  embedArtifact(ctx, 'night_uap', { x: 1410, y: 475, w: 620, style: 'recon', label: 'UAP · NAVY INFRARED LOCK', stamp: 'OFFICIAL', lt, t });
} });

// 102 — Impossible Aerial Maneuvers (No Wings, No Exhaust) + Renamed UAP!
SHOTS.push({ start: L(102).start, end: spanEnd(102), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'twilight', t, { camX: p * 100 });
  eraBanner(ctx, 'NO EXHAUST · UAP', 'बिना पंख के नामुमकिन रफ्तार — नया नाम: UAP', '#7c3aed', lt);
  const uapX = 520 + Math.sin(t * 4.5) * 260, uapY = 360 + Math.cos(t * 6) * 90;
  ellipse(ctx, uapX, uapY, 54, 24, Math.sin(t * 3) * 0.4); fillStroke(ctx, '#ffffff', 4, '#38bdf8');
  sparkle(ctx, uapX, uapY, 32, 0.9);
  drawJet3D(ctx, 'u2', 300, 560, 0.85, t);
  drawStatCard3D(ctx, 1140, 270, 620, 330, 'NEW OFFICIAL TERM', 'U A P', 'UNIDENTIFIED ANOMALOUS PHENOMENA', '#7c3aed', lt, p);
} });

// 103 — March 2024: Pentagon AARO Historic Report Released
SHOTS.push({ start: L(103).start, end: spanEnd(103), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'briefing', t, { camX: -p * 65 });
  eraBanner(ctx, 'MARCH 2024 · AARO REPORT', 'पेंटागन की ऐतिहासिक जांच रिपोर्ट जारी', '#0284c7', lt);
  drawActor(ctx, { role: 'agent', x: 340, y: 745, s: 370, pose: 'point', talk: true, t });
  drawStatCard3D(ctx, 640, 260, 540, 340, 'MARCH 2024', 'AARO', 'ALL-DOMAIN ANOMALY RESOLUTION', '#0284c7', lt, p);
  embedArtifact(ctx, 'blue_book', { x: 1470, y: 475, w: 520, style: 'dossier', label: 'AARO OFFICIAL ARCHIVE', stamp: '2024 REPORT', lt, t });
} });

// 104 — Report Conclusion: Zero Empirical Evidence of Alien Reverse-Engineering (1945–2024)
SHOTS.push({ start: L(104).start, end: spanEnd(104), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'hangar', t, { camX: p * 60 });
  eraBanner(ctx, 'AARO CONCLUSION', '1945–2024 तक एलियन यान का कोई सबूत नहीं मिला', '#059669', lt);
  drawStatCard3D(ctx, 220, 260, 680, 350, '1945 – 2024 REVIEW', 'NO EVIDENCE', 'NO EMPIRICAL PROOF OF ALIEN REVERSE-ENG', '#059669', lt, p);
  drawActor(ctx, { role: 'scientist', x: 1120, y: 745, s: 370, pose: 'clipboard', t });
  embedArtifact(ctx, 'hangar_blueprint', { x: 1500, y: 475, w: 480, style: 'holo', label: 'ZERO EXTRATERRESTRIAL CRAFT', lt, t });
} });

// 105 — Some Cases Remain Unresolved: Unidentified ≠ Alien!
SHOTS.push({ start: L(105).start, end: spanEnd(105), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'twilight', t, { camX: -p * 75 });
  eraBanner(ctx, 'CRITICAL LOGIC', 'जवाब न मिलने का मतलब एलियन नहीं होता!', '#d97706', lt);
  box3D(ctx, 180, 270, 660, 330, 22, -16, '#fffdf8', '#ffffff', '#e2e8f0', 4);
  tText(ctx, 'GOLDEN LOGIC RULE', 510, 335, 24, '#d97706', '', 0);
  tText(ctx, 'UNIDENTIFIED ≠ ALIEN', 510, 445, 46, '#0f172a', '#fde047', 4);
  tText(ctx, 'UNKNOWN SIMPLY MEANS NOT YET IDENTIFIED', 510, 525, 20, '#475569', '', 0);
  drawActor(ctx, { role: 'scientist', x: 970, y: 745, s: 360, pose: 'point', t });
  embedArtifact(ctx, 'night_uap', { x: 1460, y: 475, w: 540, style: 'crt', label: 'UNSOLVED DATA FILES', lt, t });
} });

// 106 — Today: What Is Happening Inside Groom Lake Right Now?
SHOTS.push({ start: L(106).start, end: spanEnd(106), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'desert', t, { camX: p * 125 });
  eraBanner(ctx, 'PRESENT DAY · TODAY', 'आज इस वक्त AREA 51 के अंदर क्या चल रहा है?', '#dc2626', lt);
  drawFenceZone3D(ctx, 180, 745, 580, t);
  drawRadarTower3D(ctx, 880, 725, 1.25, t);
  drawJet3D(ctx, 'f117', 500 + p * 420, 270, 1.05, t);
  embedArtifact(ctx, 'groom_map', { x: 1420, y: 475, w: 580, style: 'recon', label: 'ACTIVE TODAY · GROOM LAKE', lt, t });
} });

// 107 — Satellite Imagery Reveals Massive New Hangars & Daily JANET Flights
SHOTS.push({ start: L(107).start, end: spanEnd(107), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'hangar', t, { camX: p * 90 });
  eraBanner(ctx, 'SATELLITE PROOF', 'नए विशाल हैंगर, लंबा रनवे और रोज़ाना JANET उड़ानें', '#0284c7', lt);
  for (let i = 0; i < 3; i++) box3D(ctx, 160 + i * 260, 420, 210, 280, 22, -14, '#cbd5e1', '#f8fafc', '#94a3b8');
  drawJet3D(ctx, 'janet', 480 + p * 320, 240, 1.0, t);
  embedArtifact(ctx, 'a12_ramp', { x: 1420, y: 475, w: 580, style: 'recon', label: 'EXPANSION VISIBLE FROM SPACE', stamp: 'ACTIVE BASE', lt, t });
} });

// 108 — Today's Future Projects: AI Drones, Hypersonic Weapons & B-21 / 6th Gen
SHOTS.push({ start: L(108).start, end: spanEnd(108), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'lab', t, { camX: -p * 85 });
  eraBanner(ctx, 'FUTURE WARFARE', 'AI स्टील्थ ड्रोन्स · हाइपरसोनिक · 6TH-GEN जेट्स', '#4f46e5', lt);
  drawJet3D(ctx, 'a12', 460, 390, 1.35, t);
  drawActor(ctx, { role: 'scientist', x: 240, y: 745, s: 360, pose: 'clipboard', t });
  embedArtifact(ctx, 'stealth_hangar', { x: 1380, y: 475, w: 620, style: 'holo', label: 'AI DRONES & B-21 / 6TH GEN', lt, t });
} });

// 109 — 20 Years Ahead: Today's Secrets Will Shock the World in 2045!
SHOTS.push({ start: L(109).start, end: spanEnd(109), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'hangar', t, { camX: p * 95 });
  eraBanner(ctx, 'TIME TIMELINE', 'जो आज गुप्त है, दुनिया उसे 20 साल बाद देखेगी!', '#d97706', lt);
  drawStatCard3D(ctx, 140, 280, 360, 280, '1955', 'U-2', '70,000 FT SECRET', '#0284c7', lt, p);
  drawStatCard3D(ctx, 560, 280, 360, 280, '1981', 'F-117', 'STEALTH BOMBER', '#475569', lt, p);
  drawStatCard3D(ctx, 980, 280, 360, 280, '2025+', 'AI / 6G', 'HIDDEN RIGHT NOW!', '#dc2626', lt, p);
  drawStatCard3D(ctx, 1400, 280, 360, 280, '2045', '???', 'WORLD FINDS OUT', '#7c3aed', lt, p);
} });

// 110 — Atmospheric Finale: Mountains, Dry Lake, Runway & Midnight Patrol
SHOTS.push({ start: L(110).start, end: spanEnd(110), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'desert', t, { camX: p * 140 });
  eraBanner(ctx, 'THE SILENT DESERT', 'पहाड़ · सूखी झील · रनवे · कंटीली बाड़', '#b45309', lt);
  drawFenceZone3D(ctx, 180, 745, 580, t);
  drawJet3D(ctx, 'f117', 580 + p * 620, 240, 0.95, t);
  drawDesertBrush(ctx, 900, 765, 1.3, t);
  embedArtifact(ctx, 'fence_warn', { x: 1440, y: 475, w: 540, style: 'recon', label: 'NEVADA TEST & TRAINING RANGE', lt, t });
} });

// 111 — Decades of Real Aviation Tech Mistaken for Aliens
SHOTS.push({ start: L(111).start, end: spanEnd(111), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'twilight', t, { camX: -p * 90 });
  eraBanner(ctx, 'AVIATION LEGACY', 'इंसानी विज्ञान के अद्भुत विमान बने UFO का कारण', '#0284c7', lt);
  drawJet3D(ctx, 'u2', 360, 310, 0.9, t);
  drawJet3D(ctx, 'a12', 780, 410, 1.0, t + 1);
  drawJet3D(ctx, 'f117', 1200, 290, 0.95, t + 2);
  embedArtifact(ctx, 'u2_clouds', { x: 1480, y: 500, w: 480, style: 'dossier', label: 'HUMAN ENGINEERING MARVELS', lt, t });
} });

// 112 — Bob Lazar Stories + Human Imagination Created World's Greatest Mystery
SHOTS.push({ start: L(112).start, end: spanEnd(112), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'twilight', t, { camX: p * 85 });
  eraBanner(ctx, 'THE LEGEND', 'मानव कल्पना और गोपनीयता ने रचा ये रहस्य', '#7c3aed', lt);
  embedArtifact(ctx, 'lazar_1989', { x: 450, y: 475, w: 520, style: 'crt', label: 'BOB LAZAR MYSTERY', lt, t, tilt: -0.03 });
  drawSaucer3D(ctx, 960, 320, 0.95, t, { beam: true });
  embedArtifact(ctx, 'uap_beam', { x: 1470, y: 475, w: 520, style: 'holo', label: 'CULTURAL PHENOMENON', lt, t, tilt: 0.03 });
} });

// 113 — When Today's Secrets Open, a New Secret Will Already Exist
SHOTS.push({ start: L(113).start, end: spanEnd(113), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'lab', t, { camX: p * 80 });
  eraBanner(ctx, 'ENDLESS CYCLE', 'एक दरवाजा खुलेगा — तब तक नया राज़ तैयार होगा!', '#dc2626', lt);
  for (let i = 0; i < 3; i++) {
    box3D(ctx, 220 + i * 320, 310 + i * 22, 260, 340, 20, -14, '#e2e8f0', '#ffffff', '#94a3b8');
    tText(ctx, i === 2 ? 'NEXT SECRET?' : `VAULT #${i + 1}`, 350 + i * 320, 480 + i * 22, 24, '#dc2626', '', 0);
  }
  drawActor(ctx, { role: 'agent', x: 1520, y: 745, s: 370, flip: -1, pose: 'point', t });
} });

// 114 — Soulful Closing: Are We Truly Alone?
SHOTS.push({ start: L(114).start, end: spanEnd(114), tr: 'cut', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stage25D(ctx, 'twilight', t, { camX: p * 60 });
  drawSaucer3D(ctx, 960, 235 + Math.sin(t * 2) * 12, 1.05, t, { beam: false });
  box3D(ctx, 360, 370, 1200, 240, 22, -14, 'rgba(255,255,255,0.95)', '#ffffff', '#cbd5e1', 5);
  tText(ctx, 'क्या हम वाकई इस ब्रह्मांड में अकेले हैं?', 960, 462, 52, '#0f172a', '', 0);
  tText(ctx, 'BY @HARDTORELATE · SUBSCRIBE FOR MORE MYSTERIES 🔔', 960, 545, 24, '#dc2626', '', 0);
  drawActor(ctx, { role: 'reporter', x: 240, y: 745, s: 360, pose: 'point', t });
  drawActor(ctx, { role: 'alien', x: 1680, y: 745, s: 330, flip: -1, pose: 'handsUp', t });
} });
