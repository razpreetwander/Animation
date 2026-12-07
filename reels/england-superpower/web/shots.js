// ---------- HOW ENGLAND BECAME A SUPERPOWER? — 91 Widescreen Shots (1920x1080) ----------
const handheld = (t, a = 5) => shake(t * 0.35, a, 1, 3);
const L = idx => (typeof LINES !== 'undefined' && LINES[idx])
  ? LINES[idx]
  : { start: idx * 8.0, dur: 7.5, end: (idx + 1) * 8.0 };
const LAST_IDX = (typeof LINES !== 'undefined' && LINES.length) ? LINES.length - 1 : 90;
const spanEnd = idx => (idx < LAST_IDX ? L(idx + 1).start : L(LAST_IDX).end + 1.2);

const SHOTS = [];

// 0 — Small island vs Uttar Pradesh comparison + Title
SHOTS.push({ start: L(0).start, end: spanEnd(0), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur), hh = handheld(t, 5);
  applyCam(ctx, { x: 960 + hh[0], y: 540 + hh[1], z: 1 + p * 0.06, r: 0 }, 0.2);
  stageBg(ctx, '#cce7fb', '#eef8ff', t, 'grid');
  eraBanner(ctx, 'BY @HARDTORELATE', 'HOW ENGLAND BECAME A SUPERPOWER?', '#d97706', lt);
  applyCam(ctx, { x: 960 + hh[0], y: 540 + hh[1], z: 1 + p * 0.06, r: 0 }, 1);
  // Britain silhouette on left, UP comparison on right
  const pop = kf(lt, [[0, 0.7], [0.35, 1, backOut]]);
  ctx.save(); ctx.translate(620, 470); ctx.scale(pop * 1.45, pop * 1.45);
  drawBritainSil(ctx, 0, 0, 1, '#e04238', 'rgba(224,66,56,0.4)');
  hText(ctx, 'ENGLAND', 0, 195, 22, '#c2410c', '#ffffff', 4);
  hText(ctx, '~1,30,000 km²', 0, 226, 17, '#334155', '#ffffff', 3);
  ctx.restore();
  // VS Divider & UP box
  hText(ctx, 'VS', 960, 470, 52, '#c2410c', '#ffffff', 8);
  rrect(ctx, 1140, 285, 420, 355, 22); fillStroke(ctx, '#fffdf8', 5, '#4c75a6');
  hText(ctx, 'UTTAR PRADESH', 1350, 345, 34, '#0369a1', '#ffffff', 4);
  hText(ctx, '~2,40,000 km²', 1350, 405, 28, '#0f172a', '#ffffff', 4);
  rrect(ctx, 1190, 455, 320, 42, 8); fillStroke(ctx, '#fffdf8', 3);
  rrect(ctx, 1190, 455, 320 * p, 42, 8); fillStroke(ctx, '#38bdf8', 2);
  rrect(ctx, 1190, 520, 175 * clamp(p * 1.3), 42, 8); fillStroke(ctx, '#e04238', 3);
  hText(ctx, 'HALF OF UP', 1350, 600, 26, '#c2410c', '#ffffff', 4);
} });

// 1 — No gold, no desert, no giant army -> 1/4 of Earth lights up in Imperial Red
SHOTS.push({ start: L(1).start, end: spanEnd(1), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur), hh = handheld(t, 4);
  applyCam(ctx, { x: 960 + hh[0], y: 540 + hh[1], z: 1.02 + p * 0.05, r: 0 }, 0.2);
  stageBg(ctx, '#c8ece7', '#effbf9', t, 'rays');
  eraBanner(ctx, 'PARADOX', 'TINY ISLAND → 25% OF EARTH', '#f43f5e', lt);
  applyCam(ctx, { x: 960 + hh[0], y: 540 + hh[1], z: 1.02 + p * 0.05, r: 0 }, 1);
  if (p < 0.48) {
    const items = [['NO GOLD MINES', 440], ['NO VAST DESERTS', 960], ['NO MILLION ARMY', 1480]];
    items.forEach(([lbl, cx], idx) => {
      const k = kf(lt, [[idx * 0.35, 0.7], [idx * 0.35 + 0.3, 1, backOut]]);
      ctx.save(); ctx.translate(cx, 480); ctx.scale(k, k);
      rrect(ctx, -200, -150, 400, 300, 22); fillStroke(ctx, '#fffdf8', 5, '#475569');
      hText(ctx, lbl, 0, 88, 28, '#1e293b', '#ffffff', 4);
      line(ctx, -85, -75, 85, 25, 16, '#ef4444'); line(ctx, 85, -75, -85, 25, 16, '#ef4444');
      ctx.restore();
    });
  } else {
    drawWorldContinents(ctx, 960, 495, 1.55, '#3b4a5e', '#df3830', 2);
    drawUnionJack(ctx, 1360, 175, 190, 110);
    hText(ctx, '1/4 LANDMASS ON EARTH', 960, 170, 44, '#c2410c', '#ffffff', 8);
  }
} });

// 2 — 1 in 5 humans + Sun Never Sets
SHOTS.push({ start: L(2).start, end: spanEnd(2), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stageBg(ctx, '#e4dcf8', '#f6f4fe', t, 'stars');
  eraBanner(ctx, 'THE PEAK', '1 IN 5 HUMANS · SUN NEVER SETS', '#d97706', lt);
  if (p < 0.5) {
    for (let i = 0; i < 5; i++) {
      const x = 420 + i * 270;
      const isKing = i === 2;
      drawActor(ctx, {
        role: isKing ? 'king' : 'citizen',
        x, y: 740, s: isKing ? 390 : 350,
        cols: isKing ? ['#c8242c', '#ffd24d'] : ['#475569', '#64748b'],
        face: { eyes: 'normal', mouth: isKing ? 'smirk' : 'flat' },
      });
    }
    hText(ctx, '1 OUT OF EVERY 5 PEOPLE ON EARTH', 960, 215, 44, '#c2410c', '#ffffff', 7);
  } else {
    drawWorldContinents(ctx, 960, 520, 1.35, '#3b4a5e', '#e03e36', 2);
    const sx = 450 + ((p - 0.5) / 0.5) * 1020;
    const sy = 260 - Math.sin(((p - 0.5) / 0.5) * Math.PI) * 90;
    circle(ctx, sx, sy, 68); fillStroke(ctx, '#ffdf5e', 5, '#d97706');
    hText(ctx, 'THE SUN NEVER SETS', 960, 200, 46, '#b45309', '#ffffff', 8);
  }
} });

// 3 — How did this happen? No magic, no miracle
SHOTS.push({ start: L(3).start, end: spanEnd(3), tr: 'cut', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#fcdcd3', '#fff4ee', t, 'grid');
  const k = kf(lt, [[0, 0.7], [0.35, 1, backOut]]);
  ctx.save(); ctx.translate(960, 450); ctx.scale(k, k);
  hText(ctx, '?', 0, -40, 260, '#c2410c', '#ffffff', 14);
  hText(ctx, 'NO MAGIC  ·  NO MIRACLE', 0, 190, 48, '#0f172a', '#ffffff', 7);
  line(ctx, -380, 190, 380, 190, 8, '#ef4444');
  ctx.restore();
} });

// 4 — 4 Teaser Pillars: Beaten King, Plague, Henry VIII Religion Switch, Queen vs Armada
SHOTS.push({ start: L(4).start, end: spanEnd(4), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#f9ebc7', '#fff9ec', t, 'clean');
  const stage = Math.min(3, Math.floor(clamp(lt / dur) * 4));
  const panels = [
    [310, 480, 'DEFEATED KING', '#f59e0b', 'king'],
    [740, 480, 'BLACK DEATH', '#4ade80', 'peasant'],
    [1180, 480, 'FAITH CHANGED', '#f43f5e', 'pope'],
    [1610, 480, 'ARMADA SUNK', '#38bdf8', 'queen'],
  ];
  panels.forEach(([x, y, lbl, col, role], idx) => {
    const active = idx <= stage;
    rrect(ctx, x - 185, y - 245, 370, 490, 22);
    fillStroke(ctx, active ? '#1b2438' : '#121724', 5, active ? col : '#334155');
    if (active) {
      drawActor(ctx, { role, x, y: y + 120, s: 310, face: { eyes: idx === 1 ? 'x' : 'wide', mouth: idx === 3 ? 'grin' : 'frown' } });
      hText(ctx, lbl, x, y + 195, 28, col, '#ffffff', 5);
    }
  });
} });

// 5 — Weak divided country -> master of the world + who paid the price?
SHOTS.push({ start: L(5).start, end: spanEnd(5), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stageBg(ctx, '#f9ebc7', '#fff9ec', t, 'embers');
  eraBanner(ctx, 'THE QUESTION', 'RISE TO POWER & THE TRUE COST', '#f97316', lt);
  drawBalanceScale(ctx, 960, 500, lerp(-0.22, 0.2, ease(p)), 1.45, 'EMPIRE WEALTH', 'COLONIAL COST');
} });

// 6 — Locked Golden Secret Vault promised at end
SHOTS.push({ start: L(6).start, end: spanEnd(6), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#cfead6', '#f2faee', t, 'rays');
  const bounce = Math.sin(t * 4) * 8;
  ctx.save(); ctx.translate(960, 460 + bounce);
  rrect(ctx, -250, -170, 500, 340, 28); fillStroke(ctx, '#222b3d', 7, '#f59e0b');
  drawCrownProp(ctx, 0, -55, 1.4, 0, '#ffd24d');
  hText(ctx, 'THE #1 SECRET', 0, 55, 48, '#c2410c', '#ffffff', 7);
  hText(ctx, 'REVEALED AT THE END', 0, 112, 26, '#475569', '#ffffff', 4);
  ctx.restore();
} });

// 7 — Roman Britain: cold wet far corner of Rome's map
SHOTS.push({ start: L(7).start, end: spanEnd(7), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#cce7fb', '#eef8ff', t, 'rain', 11);
  eraBanner(ctx, '43–410 AD', 'ROMAN BRITAIN · COLD OUTPOST', '#475569', lt);
  drawBritainSil(ctx, 640, 490, 1.35, '#64748b');
  drawActor(ctx, {
    role: 'roman', x: 1220, y: 740, s: 410,
    arms: { L: [0.6, -1.6], R: [0.6, -1.6] },
    face: { eyes: 'squint', mouth: 'frown', browAng: 0.25 },
  });
  hText(ctx, 'COLD · WET · DISTANT', 1220, 230, 40, '#1d4ed8', '#ffffff', 6);
} });

// 8 — Romans leave -> Angles, Saxons, Vikings invade!
SHOTS.push({ start: L(8).start, end: spanEnd(8), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stageBg(ctx, '#c8ece7', '#effbf9', t, 'rain', 19);
  eraBanner(ctx, '410–1000 AD', 'ANGLES · SAXONS · VIKINGS', '#fb923c', lt);
  drawWaves(ctx, 650, t, '#62c9eb', '#2a8ac9', 1.4);
  drawShipW(ctx, lerp(1650, 960, easeOut(p)), 620, 1.25, t, { hull: '#54331d', sail: '#c92e2e' });
  drawActor(ctx, { role: 'viking', x: 960, y: 600, s: 320, face: { eyes: 'wide', mouth: 'teeth', browAng: 0.35 } });
} });

// 9 — Sea: Curse of invasions -> Future greatest weapon!
SHOTS.push({ start: L(9).start, end: spanEnd(9), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stageBg(ctx, '#e4dcf8', '#f6f4fe', t, 'clean');
  eraBanner(ctx, 'GEOGRAPHY', 'THE OCEAN: WEAKNESS → SHIELD', '#0284c7', lt);
  drawWaves(ctx, 680, t, '#62c9eb', '#2a8ac9', 1.2);
  drawBritainSil(ctx, 960, 440, 1.15, p < 0.55 ? '#b91c1c' : '#2563eb', '#38bdf8');
  if (p < 0.55) {
    for (const ax of [520, 1400]) line(ctx, ax, 440, ax > 960 ? 1130 : 790, 440, 14, '#ef4444');
    hText(ctx, 'OPEN TO ATTACK', 960, 185, 42, '#be123c', '#ffffff', 6);
  } else {
    circle(ctx, 960, 440, 235); ctx.lineWidth = 10; ctx.strokeStyle = '#38bdf8'; ctx.stroke();
    hText(ctx, 'NATURAL FORTRESS', 960, 185, 42, '#0369a1', '#ffffff', 6);
  }
} });

// 10 — 1066: King dies -> 3 Claimants (Norway Viking, Harold, William of Normandy)
SHOTS.push({ start: L(10).start, end: spanEnd(10), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#e4dcf8', '#f6f4fe', t, 'grid');
  eraBanner(ctx, '1066 AD', 'THREE CLAIMANTS TO THE THRONE', '#d97706', lt);
  drawCrownProp(ctx, 960, 215, 1.35, Math.sin(t * 2) * 0.05);
  drawActor(ctx, { role: 'viking', x: 460, y: 745, s: 360, face: { eyes: 'wide', mouth: 'teeth', browAng: 0.3 } });
  drawActor(ctx, { role: 'knight', x: 960, y: 745, s: 375, face: { eyes: 'normal', mouth: 'serious', browAng: 0.25 } });
  drawActor(ctx, { role: 'king', x: 1460, y: 745, s: 360, cols: ['#24448f', '#d4a238'], face: { eyes: 'smug', mouth: 'smirk' } });
  hText(ctx, 'HARDRADA (NORWAY)', 460, 795, 25, '#c2410c', '#ffffff', 4);
  hText(ctx, 'HAROLD (ENGLAND)', 960, 795, 25, '#c2410c', '#ffffff', 4);
  hText(ctx, 'WILLIAM (NORMANDY)', 1460, 795, 25, '#1d4ed8', '#ffffff', 4);
} });

// 11 — Harold defeats Norway in North, dashes South exhausted
SHOTS.push({ start: L(11).start, end: spanEnd(11), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stageBg(ctx, '#fcdcd3', '#fff4ee', t, 'clean');
  eraBanner(ctx, 'SEP 1066', 'STAMFORD BRIDGE → MARCH SOUTH', '#d97706', lt);
  drawBritainSil(ctx, 960, 490, 1.5, '#4ade80');
  const hy = lerp(310, 620, ease(p));
  circle(ctx, 985, 310, 18); fillStroke(ctx, '#22c55e', 3);
  hText(ctx, 'NORTH: WIN', 1170, 310, 26, '#15803d', '#ffffff', 4);
  circle(ctx, 995, hy, 22); fillStroke(ctx, '#ffd24d', 4);
  circle(ctx, 1005, 625, 20); fillStroke(ctx, '#ef4444', 3);
  hText(ctx, 'SOUTH: WILLIAM LANDS', 1245, 625, 26, '#be123c', '#ffffff', 4);
} });

// 12 — Battle of Hastings -> William the Conqueror -> Last successful invasion!
SHOTS.push({ start: L(12).start, end: spanEnd(12), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stageBg(ctx, '#f9ebc7', '#fff9ec', t, 'embers');
  eraBanner(ctx, '14 OCT 1066', 'BATTLE OF HASTINGS · WILLIAM CONQUERS', '#ef4444', lt);
  drawActor(ctx, {
    role: 'knight', x: 640, y: 740, s: 390,
    lean: p > 0.35 ? -0.45 : 0,
    face: { eyes: p > 0.35 ? 'x' : 'wide', mouth: 'frown' },
  });
  drawActor(ctx, {
    role: 'king', x: 1280, y: 740, s: 410,
    arms: { L: [0.4, -0.2], R: [2.4, 0.2] },
    face: { eyes: 'smug', mouth: 'grin' },
  });
  hText(ctx, 'NEVER INVADED AGAIN', 960, 210, 46, '#c2410c', '#ffffff', 8);
} });

// 13 — 1066 Domesday Book: counting land, livestock, tax
SHOTS.push({ start: L(13).start, end: spanEnd(13), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#cfead6', '#f2faee', t, 'grid');
  eraBanner(ctx, '1086 AD', 'THE DOMESDAY BOOK CENSUS', '#d97706', lt);
  drawScroll(ctx, 760, 480, 560, 480, 'DOMESDAY BOOK 1066', [
    'EVERY ACRE MAPPED',
    'EVERY OX & PLOUGH',
    'EXACT TAX LEDGER',
  ], '1066');
  drawCoins(ctx, 1340, 620, 4, 7, 1.5);
} });

// 14 — Strong administrative system from the beginning
SHOTS.push({ start: L(14).start, end: spanEnd(14), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#cce7fb', '#eef8ff', t, 'rays');
  eraBanner(ctx, 'FOUNDATION', 'STRONG ORDER & ADMINISTRATION', '#0284c7', lt);
  rrect(ctx, 560, 260, 800, 430, 24); fillStroke(ctx, '#fffdf8', 6, '#38bdf8');
  hText(ctx, 'STRONG SYSTEM', 960, 420, 66, '#c2410c', '#ffffff', 10);
  hText(ctx, 'RECORDS · TAXES · GOVERNANCE', 960, 530, 32, '#334155', '#ffffff', 4);
} });

// 15 — 1215 King John: lost France, piling taxes, jailing barons
SHOTS.push({ start: L(15).start, end: spanEnd(15), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#cce7fb', '#eef8ff', t, 'clean');
  eraBanner(ctx, '1215 AD', 'KING JOHN · ARBITRARY TYRANNY', '#f43f5e', lt);
  drawActor(ctx, { role: 'king', x: 640, y: 745, s: 410, face: { eyes: 'squint', mouth: 'frown', browAng: 0.35 } });
  rrect(ctx, 1040, 270, 500, 420, 18); fillStroke(ctx, '#fffdf8', 6, '#64748b');
  for (let bx = 1110; bx <= 1470; bx += 72) line(ctx, bx, 275, bx, 685, 10, '#94a3b8');
  hText(ctx, 'TAXES! JAIL!', 640, 225, 42, '#be123c', '#ffffff', 6);
} });

// 16 — Barons rebel at Runnymede -> Magna Carta signed!
SHOTS.push({ start: L(16).start, end: spanEnd(16), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#c8ece7', '#effbf9', t, 'clean');
  eraBanner(ctx, '15 JUN 1215', 'RUNNYMEDE · MAGNA CARTA SIGNED', '#d97706', lt);
  drawActor(ctx, { role: 'knight', x: 460, y: 745, s: 375, arms: { L: [0.3, -0.1], R: [1.5, 0.2] }, face: { eyes: 'normal', mouth: 'serious', browAng: 0.3 } });
  drawScroll(ctx, 960, 460, 460, 420, 'MAGNA CARTA', ['RUNNYMEDE 1215', 'CHARTER OF LIBERTIES'], 'SIGNED');
  drawActor(ctx, { role: 'king', x: 1460, y: 745, s: 375, face: { eyes: 'wide', mouth: 'o', browAng: -0.25 } });
} });

// 17 — King NOT above Law! No punishment without trial, no arbitrary tax
SHOTS.push({ start: L(17).start, end: spanEnd(17), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#e4dcf8', '#f6f4fe', t, 'rays');
  eraBanner(ctx, 'RULE OF LAW', 'NO ONE IS ABOVE THE LAW', '#0284c7', lt);
  drawScroll(ctx, 960, 460, 820, 460, 'CORE PRINCIPLES', [
    '1. KING IS UNDER THE LAW',
    '2. NO JAIL WITHOUT A FAIR TRIAL',
    '3. NO ARBITRARY TAXATION',
  ], '1215');
} });

// 18 — World kings vs England limiting royal power
SHOTS.push({ start: L(18).start, end: spanEnd(18), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#fcdcd3', '#fff4ee', t, 'grid');
  eraBanner(ctx, 'GLOBAL CONTRAST', 'KING\'S WORD VS WRITTEN LIMIT', '#a855f7', lt);
  drawActor(ctx, { role: 'king', x: 540, y: 740, s: 380, arms: { L: [2.4, 0.2], R: [2.4, 0.2] }, face: { eyes: 'wide', mouth: 'grin' } });
  hText(ctx, 'MY WORD = LAW!', 540, 220, 36, '#dc2626', '#ffffff', 6);
  line(ctx, 960, 140, 960, 840, 6, '#475569');
  drawScroll(ctx, 1390, 480, 460, 360, 'ENGLAND', ['EVEN THE KING', 'HAS A LIMIT!'], 'LAW');
} });

// 19 — Broken often, but idea survived: LAW ABOVE KING — the seed of superpower
SHOTS.push({ start: L(19).start, end: spanEnd(19), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stageBg(ctx, '#f9ebc7', '#fff9ec', t, 'rays');
  eraBanner(ctx, 'THE SEED', 'LAW ABOVE KING', '#16a34a', lt);
  const grow = easeOut(p);
  rrect(ctx, 560, 740, 800, 65, 16); fillStroke(ctx, '#8b5e3c', 5);
  line(ctx, 960, 740, 960, 740 - 440 * grow, 18, '#65a30d');
  if (grow > 0.35) {
    circle(ctx, 960, 740 - 440 * grow, 95 * grow); fillStroke(ctx, '#22c55e', 5);
    drawCrownProp(ctx, 960, 740 - 440 * grow - 10, 0.9 * grow);
  }
  hText(ctx, 'LAW > KING', 960, 175, 54, '#15803d', '#ffffff', 8);
} });

// 20 — 1337 to 1453: Hundred Years War (116 Years!)
SHOTS.push({ start: L(20).start, end: spanEnd(20), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#f9ebc7', '#fff9ec', t, 'embers');
  eraBanner(ctx, '1337–1453', 'THE HUNDRED YEARS\' WAR (116 YRS)', '#f97316', lt);
  drawActor(ctx, { role: 'knight', x: 580, y: 740, s: 380, cols: ['#cf2428', '#ffd24d'], face: { eyes: 'squint', mouth: 'teeth', browAng: 0.3 } });
  drawActor(ctx, { role: 'knight', x: 1340, y: 740, s: 380, cols: ['#24489e', '#f8fafc'], flip: -1, face: { eyes: 'squint', mouth: 'teeth', browAng: 0.3 } });
  hText(ctx, '116 YEARS OF WAR', 960, 250, 56, '#c2410c', '#ffffff', 8);
} });

// 21 — Agincourt longbows crush France -> Joan of Arc inspires France victory
SHOTS.push({ start: L(21).start, end: spanEnd(21), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stageBg(ctx, '#cfead6', '#f2faee', t, 'clean');
  eraBanner(ctx, '1415–1453', 'AGINCOURT LONGBOWS & JOAN OF ARC', '#2563eb', lt);
  if (p < 0.5) {
    for (let i = 0; i < 8; i++) {
      const ax = 480 + ((t * 500 + i * 140) % 960);
      line(ctx, ax, 280 + (i % 3) * 70, ax + 80, 320 + (i % 3) * 70, 5, '#ffd24d');
    }
    hText(ctx, 'ENGLISH LONGBOWS DOMINATE', 960, 195, 42, '#c2410c', '#ffffff', 7);
  } else {
    drawActor(ctx, { role: 'knight', x: 960, y: 745, s: 410, cols: ['#f8fafc', '#3b82f6'], arms: { L: [0.4, -0.1], R: [2.5, 0.1] }, face: { eyes: 'wide', mouth: 'grin' } });
    hText(ctx, 'JOAN OF ARC · FRANCE WINS', 960, 195, 44, '#1d4ed8', '#ffffff', 7);
  }
} });

// 22 — England loses French lands -> pushed onto island -> looks to another path
SHOTS.push({ start: L(22).start, end: spanEnd(22), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#cce7fb', '#eef8ff', t, 'clean');
  eraBanner(ctx, '1453', 'EXPELLED FROM MAINLAND EUROPE', '#0284c7', lt);
  drawBritainSil(ctx, 640, 490, 1.35, '#e04238');
  drawWaves(ctx, 690, t, '#62c9eb', '#2a8ac9');
  hText(ctx, 'LAND LOST → LOOK TO THE SEA', 1240, 420, 44, '#0369a1', '#ffffff', 7);
} });

// 23 — 1348 Death Arrives: Black Death plague kills 1/3 to 1/2 population
SHOTS.push({ start: L(23).start, end: spanEnd(23), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#d5e0ec', '#f0f5fa', t, 'smoke', 23);
  eraBanner(ctx, '1348 AD', 'THE BLACK DEATH · 1/3 TO 1/2 LOST', '#16a34a', lt);
  drawWaves(ctx, 680, t, '#62c9eb', '#2a8ac9');
  drawShipW(ctx, 620, 620, 1.15, t, { hull: '#475569', sail: '#2d3748' });
  drawPieShare(ctx, 1340, 460, 155, 0.45, '#16a34a', '~45% POPULATION GONE');
} });

// 24 — Empty villages -> fewer workers -> wages rise -> serfs freed!
SHOTS.push({ start: L(24).start, end: spanEnd(24), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stageBg(ctx, '#e4dcf8', '#f6f4fe', t, 'clean');
  eraBanner(ctx, 'LABOR SHIFT', 'WAGES RISE · SERFS GAIN FREEDOM', '#ca8a04', lt);
  drawActor(ctx, { role: 'peasant', x: 640, y: 745, s: 410, arms: { L: [2.4, 0.2], R: [2.4, 0.2] }, face: { eyes: 'happy', mouth: 'grin' } });
  drawCoins(ctx, 1280, 630, 4, Math.round(3 + p * 5), 1.6);
  hText(ctx, 'FEWER WORKERS = HIGHER WAGES', 1280, 260, 38, '#b45309', '#ffffff', 6);
} });

// 25 — Feudal structure cracks -> Merchants, Artisans, Small Landowners rise
SHOTS.push({ start: L(25).start, end: spanEnd(25), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#e4dcf8', '#f6f4fe', t, 'rays');
  eraBanner(ctx, 'NEW CLASS', 'MERCHANTS · ARTISANS · GENTRY', '#fb923c', lt);
  drawActor(ctx, { role: 'merchant', x: 540, y: 745, s: 380, face: { eyes: 'smug', mouth: 'smile' } });
  drawActor(ctx, { role: 'worker', x: 960, y: 745, s: 380, face: { eyes: 'normal', mouth: 'grin' } });
  drawActor(ctx, { role: 'merchant', x: 1380, y: 745, s: 380, cols: ['#8a5228', '#e2b24a'], face: { eyes: 'normal', mouth: 'smile' } });
  hText(ctx, 'OLD FEUDALISM CRACKS', 960, 200, 48, '#c2410c', '#ffffff', 7);
} });

// 26 — War of the Roses (30 yrs) -> 1485 Bosworth Henry Tudor wins!
SHOTS.push({ start: L(26).start, end: spanEnd(26), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stageBg(ctx, '#fcdcd3', '#fff4ee', t, 'embers');
  eraBanner(ctx, '1455–1485', 'WAR OF THE ROSES · TUDOR VICTORY', '#f43f5e', lt);
  circle(ctx, lerp(680, 960, p), 460, 120); fillStroke(ctx, '#e11d48', 6);
  circle(ctx, lerp(1240, 960, p), 460, 90); fillStroke(ctx, '#f8fafc', 6);
  hText(ctx, '1485 · HENRY TUDOR', 960, 200, 50, '#c2410c', '#ffffff', 8);
} });

// 27 — Tudor era begins -> Henry VIII takes center stage
SHOTS.push({ start: L(27).start, end: spanEnd(27), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#f9ebc7', '#fff9ec', t, 'rays');
  eraBanner(ctx, '1509 AD', 'THE TUDOR ERA · HENRY VIII', '#d97706', lt);
  drawActor(ctx, { role: 'king', x: 960, y: 755, s: 470, arms: { L: [0.9, -2.2], R: [0.9, -2.2] }, face: { eyes: 'smug', mouth: 'smirk' } });
  hText(ctx, 'KING HENRY VIII', 960, 195, 56, '#c2410c', '#ffffff', 8);
} });

// 28 — Wants a male heir -> Pope refuses divorce under Spain's shadow
SHOTS.push({ start: L(28).start, end: spanEnd(28), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#cfead6', '#f2faee', t, 'clean');
  eraBanner(ctx, '1527–1533', 'NO DIVORCE FROM ROME', '#f43f5e', lt);
  drawActor(ctx, { role: 'king', x: 560, y: 745, s: 410, face: { eyes: 'wide', mouth: 'frown', browAng: 0.35 } });
  drawActor(ctx, { role: 'pope', x: 1360, y: 745, s: 410, flip: -1, face: { eyes: 'squint', mouth: 'flat', browAng: 0.25 } });
  hText(ctx, 'POPE: NO!', 1360, 220, 48, '#dc2626', '#ffffff', 7);
} });

// 29 — 1534: Changes England's religion -> Supreme Head of Church of England!
SHOTS.push({ start: L(29).start, end: spanEnd(29), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#cce7fb', '#eef8ff', t, 'embers');
  eraBanner(ctx, '1534 AD', 'ACT OF SUPREMACY · SPLIT FROM ROME', '#e11d48', lt);
  drawActor(ctx, { role: 'king', x: 960, y: 750, s: 450, arms: { L: [2.4, 0.2], R: [2.4, 0.2] }, face: { eyes: 'wide', mouth: 'teeth', browAng: 0.3 } });
  hText(ctx, 'BREAK WITH ROME · 1534', 960, 195, 54, '#c2410c', '#ffffff', 8);
} });

// 30 — Seizes monastery land & Church wealth
SHOTS.push({ start: L(30).start, end: spanEnd(30), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#cce7fb', '#eef8ff', t, 'clean');
  eraBanner(ctx, '1536–1540', 'MONASTERY LANDS & GOLD SEIZED', '#eab308', lt);
  drawChest(ctx, 640, 720, 1.35, 1);
  drawCoins(ctx, 1280, 680, 5, 7, 1.5);
  hText(ctx, 'CHURCH WEALTH CONFISCATED', 960, 220, 48, '#b45309', '#ffffff', 8);
} });

// 31 — Land sold to new Gentry & Merchants -> loyal base tied to Crown!
SHOTS.push({ start: L(31).start, end: spanEnd(31), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#c8ece7', '#effbf9', t, 'rays');
  eraBanner(ctx, 'NEW ALLIANCE', 'WEALTH TIED TO THE CROWN', '#0284c7', lt);
  drawActor(ctx, { role: 'king', x: 520, y: 745, s: 380, face: { eyes: 'smug', mouth: 'smile' } });
  line(ctx, 680, 490, 1240, 490, 12, '#ffd24d');
  drawActor(ctx, { role: 'merchant', x: 1400, y: 745, s: 380, face: { eyes: 'happy', mouth: 'grin' } });
  hText(ctx, 'LOYAL MERCHANT ELITE', 960, 210, 48, '#c2410c', '#ffffff', 7);
} });

// 32 — Henry builds Royal Navy, dockyards & Mary Rose warship!
SHOTS.push({ start: L(32).start, end: spanEnd(32), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#e4dcf8', '#f6f4fe', t, 'clean');
  eraBanner(ctx, '1545', 'BIRTH OF THE ROYAL NAVY · MARY ROSE', '#2563eb', lt);
  drawWaves(ctx, 660, t, '#62c9eb', '#2a8ac9', 1.2);
  drawShipW(ctx, 960, 620, 1.75, t, { hull: '#7a3b1e', sail: '#f8efd8', cannons: true, redCross: true });
  hText(ctx, 'THE MARY ROSE · CANNON NAVY', 960, 180, 46, '#c2410c', '#ffffff', 7);
} });

// 33 — Chaos after Henry: Edward dies young, Mary burns hundreds
SHOTS.push({ start: L(33).start, end: spanEnd(33), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#d5e0ec', '#f0f5fa', t, 'embers', 33);
  eraBanner(ctx, '1547–1558', 'TURMOIL: EDWARD VI & MARY I', '#ef4444', lt);
  drawActor(ctx, { role: 'queen', x: 960, y: 745, s: 420, cols: ['#881337', '#dc2626'], face: { eyes: 'squint', mouth: 'frown', browAng: 0.35 } });
  hText(ctx, 'RELIGIOUS CHAOS', 960, 200, 50, '#be123c', '#ffffff', 7);
} });

// 34 — 1558: 25-year-old Elizabeth I inherits empty treasury & 4M people
SHOTS.push({ start: L(34).start, end: spanEnd(34), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#f9ebc7', '#fff9ec', t, 'grid');
  eraBanner(ctx, '1558 AD', 'ELIZABETH I (AGE 25) · EMPTY VAULT', '#9333ea', lt);
  drawActor(ctx, { role: 'queen', x: 560, y: 745, s: 410, face: { eyes: 'normal', mouth: 'serious' } });
  drawChest(ctx, 1080, 720, 1.15, 0);
  hText(ctx, 'EMPTY TREASURY · 40 LAKH POP.', 1240, 320, 38, '#7e22ce', '#ffffff', 6);
} });

// 35 — Courtiers doubt her -> Superpower Spain looms!
SHOTS.push({ start: L(35).start, end: spanEnd(35), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#f9ebc7', '#fff9ec', t, 'smoke');
  eraBanner(ctx, 'THE RIVAL', 'SPAIN: THE WORLD SUPERPOWER', '#f59e0b', lt);
  drawActor(ctx, { role: 'queen', x: 520, y: 745, s: 360, face: { eyes: 'serious', mouth: 'flat' } });
  drawActor(ctx, { role: 'king', x: 1360, y: 755, s: 520, cols: ['#b45309', '#fbbf24'], face: { eyes: 'smug', mouth: 'grin', browAng: 0.25 } });
  hText(ctx, 'SPANISH EMPIRE', 1360, 175, 48, '#b45309', '#ffffff', 8);
} });

// 36 — American silver/gold floods Spain; Philip II proposal rejected
SHOTS.push({ start: L(36).start, end: spanEnd(36), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#cfead6', '#f2faee', t, 'rays');
  eraBanner(ctx, '1559', 'AMERICAN GOLD · REJECTED PROPOSAL', '#d97706', lt);
  drawShipW(ctx, 560, 620, 1.3, t, { hull: '#6b3818', sail: '#f4d06f' });
  drawCoins(ctx, 960, 670, 4, 8, 1.4);
  drawActor(ctx, { role: 'king', x: 1380, y: 745, s: 390, cols: ['#b45309', '#fbbf24'], face: { eyes: 'wide', mouth: 'frown', browAng: 0.35 } });
} });

// 37 — Clever move: Elizabeth unleashes Francis Drake & sea dogs on Spanish gold!
SHOTS.push({ start: L(37).start, end: spanEnd(37), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#cce7fb', '#eef8ff', t, 'clean');
  eraBanner(ctx, 'PRIVATEERS', 'FRANCIS DRAKE & THE SEA DOGS', '#0284c7', lt);
  drawWaves(ctx, 680, t, '#62c9eb', '#2a8ac9', 1.2);
  drawShipW(ctx, 560, 620, 1.15, t, { hull: '#382218', sail: '#ef4444' });
  drawActor(ctx, { role: 'pirate', x: 960, y: 690, s: 340, face: { eyes: 'smug', mouth: 'grin' } });
  drawChest(ctx, 1380, 670, 1.2, 1);
} });

// 38 — "I know nothing" + 1577-1580 round the world treasure > full year's revenue!
SHOTS.push({ start: L(38).start, end: spanEnd(38), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#c8ece7', '#effbf9', t, 'rays');
  eraBanner(ctx, '1577–1580', 'DRAKE CIRCUMNAVIGATES THE GLOBE', '#d97706', lt);
  drawActor(ctx, { role: 'queen', x: 520, y: 745, s: 410, face: { eyes: 'smug', mouth: 'smirk' } });
  drawWorldContinents(ctx, 1240, 480, 1.0, '#334155', '#ffd24d', 0);
  hText(ctx, 'GOLD > YEARLY BUDGET!', 1240, 210, 42, '#c2410c', '#ffffff', 7);
} });

// 39 — Philip's patience snaps: 130 ships, 30,000 men — Invincible Armada!
SHOTS.push({ start: L(39).start, end: spanEnd(39), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#e4dcf8', '#f6f4fe', t, 'embers');
  eraBanner(ctx, '1588', 'THE "INVINCIBLE" SPANISH ARMADA', '#ef4444', lt);
  drawWaves(ctx, 680, t, '#62c9eb', '#2a8ac9', 1.4);
  for (let i = 0; i < 4; i++) {
    drawShipW(ctx, 420 + i * 360, 580 + (i % 2) * 35, 1.2, t, { ph: i, hull: '#542a16', sail: '#f3e4c2', redCross: true, cannons: true });
  }
  hText(ctx, '130 SHIPS  ·  30,000 MEN', 960, 195, 58, '#c2410c', '#ffffff', 8);
} });

// 40 — England outmatched -> if Armada lands, Empire never happens
SHOTS.push({ start: L(40).start, end: spanEnd(40), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#d5e0ec', '#f0f5fa', t, 'rain');
  eraBanner(ctx, 'DO OR DIE', 'SMALL FLEET VS SUPERPOWER', '#f97316', lt);
  drawShipW(ctx, 560, 610, 0.85, t, { hull: '#3b82f6', sail: '#e2e8f0' });
  hText(ctx, 'VS', 960, 470, 58, '#c2410c', '#ffffff', 8);
  drawShipW(ctx, 1360, 580, 1.75, t, { hull: '#5a2e16', sail: '#f5deb3', redCross: true });
} });

// 41 — July 1588: Crescent formation + hilltop fire beacons warn England
SHOTS.push({ start: L(41).start, end: spanEnd(41), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#fcdcd3', '#fff4ee', t, 'stars');
  eraBanner(ctx, 'JULY 1588', 'CRESCENT ARMADA & FIRE BEACONS', '#fb923c', lt);
  drawWaves(ctx, 680, t, '#62c9eb', '#2a8ac9', 1.3);
  for (let i = 0; i < 3; i++) {
    const fx = 340 + i * 260;
    path(ctx, [[fx - 35, 650], [fx, 510], [fx + 35, 650]]); fillStroke(ctx, '#ff6a1a', 3);
  }
  for (let i = 0; i < 4; i++) {
    drawShipW(ctx, 1180 + i * 165, 590 + Math.abs(i - 1.5) * 28, 0.9, t, { ph: i, redCross: true });
  }
} });

// 42 — Tactics revolution: Board & Melee vs Fast Distance Cannons!
SHOTS.push({ start: L(42).start, end: spanEnd(42), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#f9ebc7', '#fff9ec', t, 'grid');
  eraBanner(ctx, 'NAVAL REVOLUTION', 'SPEED & CANNONS > BOARDING', '#0284c7', lt);
  drawShipW(ctx, 520, 610, 1.1, t, { hull: '#2b3a4f', sail: '#f8fafc', cannons: true });
  const cx = 740 + ((t * 580) % 520);
  circle(ctx, cx, 535, 16); fillStroke(ctx, '#ffd24d', 3);
  drawShipW(ctx, 1400, 600, 1.35, t, { hull: '#5a2e16', sail: '#f3e4c2', redCross: true });
} });

// 43 — Night fireships (Hellburners) scatter Armada at Gravelines!
SHOTS.push({ start: L(43).start, end: spanEnd(43), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stageBg(ctx, '#cfead6', '#f2faee', t, 'embers');
  eraBanner(ctx, 'AUG 1588', 'FIRESHIPS SCATTER THE ARMADA', '#ff6a1a', lt);
  drawWaves(ctx, 680, t, '#62c9eb', '#2a8ac9', 1.5);
  drawShipW(ctx, lerp(360, 860, easeOut(p)), 620, 1.15, t, { fire: true, hull: '#4a2016', sail: '#ff9234' });
  drawShipW(ctx, 1340 + p * 180, 600, 1.25, t, { tilt: 0.12 * p, redCross: true });
} });

// 44 — Storms wreck retreating Spanish fleet off Scotland & Ireland
SHOTS.push({ start: L(44).start, end: spanEnd(44), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stageBg(ctx, '#d5e0ec', '#f0f5fa', t, 'rain', 44);
  eraBanner(ctx, 'ATLANTIC STORMS', 'STORMS SHATTER THE RETREAT', '#2563eb', lt);
  drawWaves(ctx, 660, t, '#62c9eb', '#2a8ac9', 2.2);
  drawShipW(ctx, 760, 630, 1.25, t, { tilt: -0.45, sink: p * 0.65, redCross: true });
  drawShipW(ctx, 1220, 650, 1.1, t, { tilt: 0.38, sink: p * 0.8, redCross: true });
} });

// 45 — Elizabeth's speech + Confidence: England believes it owns the sea!
SHOTS.push({ start: L(45).start, end: spanEnd(45), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#cce7fb', '#eef8ff', t, 'rays');
  eraBanner(ctx, 'TURNING POINT', '"HEART & STOMACH OF A KING"', '#d97706', lt);
  drawActor(ctx, { role: 'queen', x: 720, y: 745, s: 440, arms: { L: [2.4, 0.2], R: [2.4, 0.2] }, face: { eyes: 'wide', mouth: 'grin' } });
  hText(ctx, 'SELF-BELIEF', 1320, 440, 68, '#c2410c', '#ffffff', 9);
  hText(ctx, 'THE SEA IS OURS', 1320, 520, 34, '#0369a1', '#ffffff', 5);
} });

// 46 — 31 Dec 1600: Elizabeth signs East India Company charter
SHOTS.push({ start: L(46).start, end: spanEnd(46), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#c8ece7', '#effbf9', t, 'rays');
  eraBanner(ctx, '31 DEC 1600', 'EAST INDIA COMPANY ROYAL CHARTER', '#d97706', lt);
  drawActor(ctx, { role: 'queen', x: 520, y: 745, s: 380, face: { eyes: 'normal', mouth: 'smile' } });
  drawScroll(ctx, 1140, 460, 560, 420, 'ROYAL CHARTER', ['MONOPOLY: EAST INDIES', 'EAST INDIA COMPANY'], '1600');
} });

// 47 — Initially spices: black pepper, cloves, nutmeg sold like gold!
SHOTS.push({ start: L(47).start, end: spanEnd(47), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#e4dcf8', '#f6f4fe', t, 'rays');
  eraBanner(ctx, 'SPICE TRADE', 'PEPPER · CLOVES · NUTMEG = GOLD', '#f59e0b', lt);
  drawChest(ctx, 640, 720, 1.35, 1);
  rrect(ctx, 980, 320, 520, 320, 22); fillStroke(ctx, '#fffdf8', 5, '#eab308');
  hText(ctx, 'BLACK PEPPER', 1240, 415, 36, '#b45309', '#ffffff', 5);
  hText(ctx, 'CLOVES & NUTMEG', 1240, 480, 34, '#c2410c', '#ffffff', 5);
  hText(ctx, 'GOLD PRICES IN EUROPE', 1240, 548, 28, '#c2410c', '#ffffff', 4);
} });

// 48 — 1608 Surat arrival + Sir Thomas Roe before Jahangir
SHOTS.push({ start: L(48).start, end: spanEnd(48), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#fcdcd3', '#fff4ee', t, 'clean');
  eraBanner(ctx, '1608–1615', 'SURAT · THOMAS ROE AT JAHANGIR COURT', '#fb923c', lt);
  drawIndiaMap(ctx, 500, 485, 1.25, '#d97706', false);
  drawActor(ctx, { role: 'merchant', x: 1080, y: 745, s: 360, face: { eyes: 'normal', mouth: 'smile' } });
  drawActor(ctx, { role: 'indianKing', x: 1480, y: 745, s: 410, flip: -1, face: { eyes: 'smug', mouth: 'smirk' } });
} });

// 49 — 1607 Jamestown Virginia: brutal beginning, yet settlers keep coming
SHOTS.push({ start: L(49).start, end: spanEnd(49), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#f9ebc7', '#fff9ec', t, 'rain');
  eraBanner(ctx, '1607 AD', 'JAMESTOWN · FIRST AMERICAN COLONY', '#16a34a', lt);
  drawShipW(ctx, 560, 620, 1.2, t, { hull: '#5e341c', sail: '#e8dfc8' });
  rrect(ctx, 1020, 380, 460, 290, 14); fillStroke(ctx, '#a66b3c', 5, '#8c6239');
  hText(ctx, 'JAMESTOWN FORT', 1250, 485, 36, '#b45309', '#ffffff', 6);
  hText(ctx, 'HUNGER · HARDSHIP · EXPANSION', 1250, 555, 24, '#334155', '#ffffff', 4);
} });

// 50 — Tobacco, cotton, sugar + bitter truth: African slave labor in chains!
SHOTS.push({ start: L(50).start, end: spanEnd(50), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#d5e0ec', '#f0f5fa', t, 'smoke');
  eraBanner(ctx, 'BITTER TRUTH', 'CROPS BUILT ON ENSLAVED LABOR', '#475569', lt);
  hText(ctx, 'TOBACCO · COTTON · SUGAR', 960, 225, 42, '#b45309', '#ffffff', 6);
  for (let cx = 560; cx <= 1360; cx += 115) {
    circle(ctx, cx, 500, 38); ctx.lineWidth = 14; ctx.strokeStyle = '#64748b'; ctx.stroke();
  }
  hText(ctx, 'ENSLAVED AFRICANS IN CHAINS', 960, 665, 44, '#be123c', '#ffffff', 7);
} });

// 51 — 3M+ Africans across Atlantic -> fueled Bristol, Liverpool, Banks, Factories
SHOTS.push({ start: L(51).start, end: spanEnd(51), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#d5e0ec', '#f0f5fa', t, 'smoke', 51);
  eraBanner(ctx, '1600s–1807', '30 LAKH+ ENSLAVED · DARK FOUNDATION', '#ef4444', lt);
  drawWorldContinents(ctx, 740, 490, 1.05, '#2b3444', '#e03e36', 1);
  rrect(ctx, 1260, 290, 480, 380, 20); fillStroke(ctx, '#fffdf8', 5, '#64748b');
  hText(ctx, '30 LAKH+ LIVES', 1500, 385, 40, '#be123c', '#ffffff', 6);
  hText(ctx, 'BUILT BRISTOL & LIVERPOOL', 1500, 465, 28, '#1e293b', '#ffffff', 4);
  hText(ctx, 'FUNDED BANKS & FACTORIES', 1500, 535, 26, '#c2410c', '#ffffff', 4);
} });

// 52 — Inside politics: Stuart Kings ("Divine Right") vs Parliament ("No Tax Without Us")
SHOTS.push({ start: L(52).start, end: spanEnd(52), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#cce7fb', '#eef8ff', t, 'grid');
  eraBanner(ctx, '1603–1642', 'CROWN VS PARLIAMENT', '#0284c7', lt);
  drawActor(ctx, { role: 'king', x: 560, y: 745, s: 400, face: { eyes: 'smug', mouth: 'teeth', browAng: 0.3 } });
  hText(ctx, 'DIVINE RIGHT!', 560, 220, 38, '#dc2626', '#ffffff', 6);
  drawActor(ctx, { role: 'judge', x: 1360, y: 745, s: 400, flip: -1, face: { eyes: 'normal', mouth: 'serious', browAng: 0.25 } });
  hText(ctx, 'NO TAX WITHOUT PARLIAMENT!', 1360, 220, 34, '#0369a1', '#ffffff', 6);
} });

// 53 — 1642 Civil War -> Parliament wins -> 1649 King Charles I beheaded!
SHOTS.push({ start: L(53).start, end: spanEnd(53), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stageBg(ctx, '#c8ece7', '#effbf9', t, 'embers');
  eraBanner(ctx, '1642–1649', 'CIVIL WAR · KING CHARLES I EXECUTED', '#ef4444', lt);
  drawCrownProp(ctx, 960, lerp(280, 620, easeIn(p)), 1.65, p * 0.9);
  hText(ctx, '1649 · CROWN TOPPLED', 960, 200, 52, '#c2410c', '#ffffff', 8);
} });

// 54 — Cromwell, Restoration, then 1688 James II acts arbitrarily again
SHOTS.push({ start: L(54).start, end: spanEnd(54), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#e4dcf8', '#f6f4fe', t, 'clean');
  eraBanner(ctx, '1653–1688', 'CROMWELL · RESTORATION · JAMES II', '#a855f7', lt);
  drawActor(ctx, { role: 'judge', x: 640, y: 745, s: 375, face: { eyes: 'normal', mouth: 'serious' } });
  drawActor(ctx, { role: 'king', x: 1280, y: 745, s: 375, face: { eyes: 'wide', mouth: 'frown', browAng: 0.35 } });
  hText(ctx, 'PARLIAMENT CANNOT BE IGNORED', 960, 205, 44, '#1e293b', '#ffffff', 7);
} });

// 55 — 1688 Glorious Revolution (William invited) + 1689 Bill of Rights!
SHOTS.push({ start: L(55).start, end: spanEnd(55), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#e4dcf8', '#f6f4fe', t, 'rays');
  eraBanner(ctx, '1688–1689', 'GLORIOUS REVOLUTION · BILL OF RIGHTS', '#16a34a', lt);
  drawScroll(ctx, 960, 465, 760, 430, 'BILL OF RIGHTS · 1689', [
    'PARLIAMENT SUPREMACY SEALED',
    'LAW CONTROLS THE MONARCH',
  ], '1689');
} });

// 56 — Property safe from King -> Wealth attracts Investment!
SHOTS.push({ start: L(56).start, end: spanEnd(56), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#fcdcd3', '#fff4ee', t, 'rays');
  eraBanner(ctx, 'INVESTMENT BOOM', 'SAFE PROPERTY → CAPITAL INFLOW', '#22c55e', lt);
  drawChest(ctx, 640, 710, 1.35, 1);
  drawCoins(ctx, 1280, 670, 5, 8, 1.5);
  hText(ctx, 'SAFE WEALTH = MASSIVE INVESTMENT', 960, 210, 46, '#15803d', '#ffffff', 7);
} });

// 57 — 1694 Bank of England -> Cheap loans -> Outspends bigger France in wars!
SHOTS.push({ start: L(57).start, end: spanEnd(57), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#f9ebc7', '#fff9ec', t, 'grid');
  eraBanner(ctx, '1694 AD', 'BANK OF ENGLAND · NATIONAL CREDIT', '#d97706', lt);
  rrect(ctx, 560, 250, 800, 440, 24); fillStroke(ctx, '#fffdf8', 6, '#ffd24d');
  hText(ctx, 'BANK OF ENGLAND · 1694', 960, 350, 48, '#c2410c', '#ffffff', 7);
  hText(ctx, 'TRUST → CHEAP LOANS → STRONG NAVY', 960, 455, 32, '#0369a1', '#ffffff', 5);
  drawCoins(ctx, 960, 640, 6, 4, 1.15);
} });

// 58 — 1707 England + Scotland = Great Britain (Union Jack, Scottish talent)
SHOTS.push({ start: L(58).start, end: spanEnd(58), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#cfead6', '#f2faee', t, 'rays');
  eraBanner(ctx, '1707 AD', 'ACT OF UNION · GREAT BRITAIN FORMED', '#2563eb', lt);
  drawUnionJack(ctx, 680, 270, 560, 320);
  hText(ctx, 'ONE PARLIAMENT · ONE NAVY · ONE MARKET', 960, 690, 40, '#c2410c', '#ffffff', 7);
} });

// 59 — 1756–1763 Seven Years War: First True World War vs France
SHOTS.push({ start: L(59).start, end: spanEnd(59), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#cce7fb', '#eef8ff', t, 'embers');
  eraBanner(ctx, '1756–1763', 'SEVEN YEARS\' WAR · GLOBAL CLASH', '#f97316', lt);
  drawWorldContinents(ctx, 960, 485, 1.4, '#334155', '#ef4444', 1);
  hText(ctx, 'N. AMERICA · CARIBBEAN · AFRICA · INDIA', 960, 175, 38, '#c2410c', '#ffffff', 6);
} });

// 60 — 1757 Plassey: Siraj-ud-Daulah (50,000) vs Robert Clive (3,000)
SHOTS.push({ start: L(60).start, end: spanEnd(60), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#cce7fb', '#eef8ff', t, 'embers');
  eraBanner(ctx, '23 JUN 1757', 'BATTLE OF PLASSEY · 50,000 VS 3,000', '#fb923c', lt);
  drawActor(ctx, { role: 'indianKing', x: 540, y: 745, s: 410, face: { eyes: 'normal', mouth: 'serious' } });
  hText(ctx, '50,000 TROOPS', 540, 230, 42, '#b45309', '#ffffff', 6);
  hText(ctx, 'VS', 960, 470, 62, '#c2410c', '#ffffff', 9);
  drawActor(ctx, { role: 'redcoat', x: 1380, y: 745, s: 370, flip: -1, face: { eyes: 'smug', mouth: 'smirk' } });
  hText(ctx, '3,000 CLIVE TROOPS', 1380, 230, 42, '#be123c', '#ffffff', 6);
} });

// 61 — Betrayal: Mir Jafar bribed -> Nawab falls, Puppet installed
SHOTS.push({ start: L(61).start, end: spanEnd(61), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#c8ece7', '#effbf9', t, 'smoke');
  eraBanner(ctx, 'BETRAYAL', 'MIR JAFAR BRIBED · PUPPET RULE', '#ef4444', lt);
  drawActor(ctx, { role: 'indianKing', x: 640, y: 745, s: 380, face: { eyes: 'smug', mouth: 'grin' } });
  for (let x = 560; x <= 720; x += 65) line(ctx, x, 140, x, 370, 3, '#ffd24d');
  drawCoins(ctx, 1180, 670, 4, 6, 1.45);
  hText(ctx, 'BOUGHT BEFORE BATTLE', 1180, 270, 44, '#be123c', '#ffffff', 7);
} });

// 62 — Won via conspiracy & internal division + 1765 Diwani rights (Bengal, Bihar, Odisha)
SHOTS.push({ start: L(62).start, end: spanEnd(62), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#e4dcf8', '#f6f4fe', t, 'grid');
  eraBanner(ctx, '1765 AD', 'DIWANI TAX RIGHTS · BENGAL, BIHAR, ODISHA', '#f59e0b', lt);
  drawIndiaMap(ctx, 640, 490, 1.35, '#94a3b8', true);
  drawScroll(ctx, 1320, 470, 520, 380, 'TREATY 1765', ['EIC TAX COLLECTION', 'BENGAL · BIHAR · ODISHA'], 'DIWANI');
} });

// 63 — Bengal wealth flows to London & funds bigger Indian Sepoy armies!
SHOTS.push({ start: L(63).start, end: spanEnd(63), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stageBg(ctx, '#fcdcd3', '#fff4ee', t, 'rays');
  eraBanner(ctx, 'EXTRACTION LOOP', 'BENGAL TAX WEALTH BUILDS EIC ARMY', '#eab308', lt);
  drawIndiaMap(ctx, 480, 490, 1.15, '#d97706', true);
  line(ctx, 680, 440, 1200, 360, 10, '#ffd24d');
  drawCoins(ctx, lerp(680, 1200, p), lerp(440, 360, p), 2, 4, 1.0);
  drawActor(ctx, { role: 'redcoat', x: 1420, y: 745, s: 380, flip: -1, face: { eyes: 'normal', mouth: 'serious' } });
} });

// 64 — 1763 Canada won + France expelled from India -> 13 American Colonies rebel!
SHOTS.push({ start: L(64).start, end: spanEnd(64), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#f9ebc7', '#fff9ec', t, 'embers');
  eraBanner(ctx, '1763–1775', 'AMERICA REBELS OVER WAR TAXES', '#f87171', lt);
  drawWorldContinents(ctx, 760, 490, 1.15, '#334155', '#e03e36', 1);
  circle(ctx, 450, 420, 75); ctx.lineWidth = 8; ctx.strokeStyle = '#fbbf24'; ctx.stroke();
  hText(ctx, '13 COLONIES REVOLT!', 1410, 430, 42, '#be123c', '#ffffff', 6);
} });

// 65 — 1776 Independence -> 1783 Britain loses America -> builds Second Empire!
SHOTS.push({ start: L(65).start, end: spanEnd(65), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stageBg(ctx, '#f9ebc7', '#fff9ec', t, 'clean');
  eraBanner(ctx, '1776–1783', 'AMERICA LOST → SECOND EMPIRE RISES', '#0284c7', lt);
  if (p < 0.45) {
    hText(ctx, '1776 · USA INDEPENDENT', 960, 430, 62, '#1d4ed8', '#ffffff', 9);
  } else {
    drawWorldContinents(ctx, 960, 490, 1.35, '#334155', '#e03e36', 2);
    hText(ctx, 'FOCUS SHIFTS TO INDIA & AUSTRALIA', 960, 175, 42, '#c2410c', '#ffffff', 7);
  }
} });

// 66 — 1760s Northern England: Industrial Revolution — Machine Textiles!
SHOTS.push({ start: L(66).start, end: spanEnd(66), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#cfead6', '#f2faee', t, 'smoke');
  eraBanner(ctx, 'c. 1760', 'THE INDUSTRIAL REVOLUTION BEGINS', '#f97316', lt);
  drawSpinningJenny(ctx, 960, 520, t, 1.65);
  hText(ctx, 'HAND LOOM → MACHINE', 960, 195, 52, '#c2410c', '#ffffff', 8);
} });

// 67 — Spinning Jenny + James Watt Steam Engine drives factories, mines, trains!
SHOTS.push({ start: L(67).start, end: spanEnd(67), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#cce7fb', '#eef8ff', t, 'smoke', 67);
  eraBanner(ctx, '1769–1780s', 'JAMES WATT\'S STEAM ENGINE', '#fb923c', lt);
  drawWattEngine(ctx, 960, 520, t, 1.55);
  hText(ctx, 'STEAM POWER CHANGES HISTORY', 960, 185, 48, '#b45309', '#ffffff', 7);
} });

// 68 — Coal + Iron + Capital + Colonial Raw Materials & Captive Markets!
SHOTS.push({ start: L(68).start, end: spanEnd(68), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#c8ece7', '#effbf9', t, 'grid');
  eraBanner(ctx, 'THE ENGINE', 'COAL · IRON · CAPITAL · COLONIAL MARKETS', '#0284c7', lt);
  rrect(ctx, 260, 320, 420, 260, 20); fillStroke(ctx, '#fffdf8', 5, '#64748b');
  hText(ctx, 'COAL & IRON', 470, 450, 38, '#c2410c', '#ffffff', 5);
  rrect(ctx, 750, 320, 420, 260, 20); fillStroke(ctx, '#fffdf8', 5, '#ffd24d');
  hText(ctx, 'BANKS & MILLS', 960, 450, 38, '#c2410c', '#ffffff', 5);
  rrect(ctx, 1240, 320, 420, 260, 20); fillStroke(ctx, '#fffdf8', 5, '#ef4444');
  hText(ctx, 'RAW COTTON IN', 1450, 420, 32, '#be123c', '#ffffff', 5);
  hText(ctx, 'CLOTH SOLD BACK', 1450, 485, 32, '#15803d', '#ffffff', 5);
} });

// 69 — Manchester mills, 1825 Steam Railway, 1851 Crystal Palace ("Workshop of World")
SHOTS.push({ start: L(69).start, end: spanEnd(69), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stageBg(ctx, '#e4dcf8', '#f6f4fe', t, 'rays');
  eraBanner(ctx, '1825–1851', 'RAILWAYS & THE CRYSTAL PALACE', '#0284c7', lt);
  line(ctx, 120, 690, 1800, 690, 12, '#64748b');
  drawSteamTrain(ctx, lerp(360, 1540, ease(p)), 665, t, 1.35);
  hText(ctx, 'WORKSHOP OF THE WORLD · 1851', 960, 220, 52, '#0369a1', '#ffffff', 8);
} });

// 70 — Dark side: Child labor 14-14 hrs in soot & coal mines!
SHOTS.push({ start: L(70).start, end: spanEnd(70), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#d5e0ec', '#f0f5fa', t, 'smoke', 70);
  eraBanner(ctx, 'HUMAN COST', '14-14 HR CHILD LABOR & SOOT', '#475569', lt);
  drawActor(ctx, { role: 'worker', x: 640, y: 745, s: 290, face: { eyes: 'squint', mouth: 'frown' } });
  drawActor(ctx, { role: 'worker', x: 960, y: 745, s: 290, face: { eyes: 'x', mouth: 'frown' } });
  hText(ctx, '14–14 HOURS IN MINES & MILLS', 1240, 320, 40, '#be123c', '#ffffff', 6);
} });

// 71 — Indian textiles crushed by cheap machine imports & tariffs -> Raw cotton colony!
SHOTS.push({ start: L(71).start, end: spanEnd(71), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#d5e0ec', '#f0f5fa', t, 'smoke');
  eraBanner(ctx, 'DE-INDUSTRIALIZATION', 'MILLIONS OF INDIAN WEAVERS RUINED', '#ef4444', lt);
  drawActor(ctx, { role: 'peasant', x: 620, y: 745, s: 390, face: { eyes: 'wide', mouth: 'frown', browAng: -0.25 } });
  rrect(ctx, 1020, 310, 540, 320, 20); fillStroke(ctx, '#fffdf8', 5, '#ef4444');
  hText(ctx, 'HEAVY TAX ON INDIAN CLOTH', 1290, 420, 30, '#be123c', '#ffffff', 5);
  hText(ctx, 'FORCED TO SELL RAW COTTON', 1290, 505, 30, '#b45309', '#ffffff', 5);
} });

// 72 — India's share of World GDP shrinks: ~25% (1700) -> ~4% (1947)
SHOTS.push({ start: L(72).start, end: spanEnd(72), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#f9ebc7', '#fff9ec', t, 'grid');
  eraBanner(ctx, 'ECONOMIC DRAIN', 'INDIA\'S SHARE OF WORLD ECONOMY', '#f59e0b', lt);
  drawPieShare(ctx, 640, 470, 175, 0.25, '#16a34a', '1700 AD · ~25%');
  hText(ctx, '→', 960, 470, 92, '#dc2626', '#ffffff', 8);
  drawPieShare(ctx, 1280, 470, 175, 0.04, '#dc2626', '1947 AD · ~4%');
} });

// 73 — Napoleon conquers Europe -> only Britain survives across the sea!
SHOTS.push({ start: L(73).start, end: spanEnd(73), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#cfead6', '#f2faee', t, 'embers');
  eraBanner(ctx, '1800–1815', 'NAPOLEON CONQUERS EUROPE · NOT BRITAIN', '#2563eb', lt);
  drawActor(ctx, { role: 'napoleon', x: 640, y: 745, s: 390, face: { eyes: 'squint', mouth: 'frown', browAng: 0.35 } });
  drawBritainSil(ctx, 1340, 480, 1.35, '#e03e36', '#38bdf8');
  hText(ctx, 'STOPPED BY THE SEA', 1340, 210, 42, '#0369a1', '#ffffff', 7);
} });

// 74 — 1805 Trafalgar: Admiral Nelson cuts Franco-Spanish line in half!
SHOTS.push({ start: L(74).start, end: spanEnd(74), tr: 'whip', draw(ctx, lt, t, dur) {
  const p = clamp(lt / dur);
  stageBg(ctx, '#cce7fb', '#eef8ff', t, 'embers');
  eraBanner(ctx, '21 OCT 1805', 'BATTLE OF TRAFALGAR · NELSON TACTICS', '#d97706', lt);
  drawWaves(ctx, 680, t, '#62c9eb', '#2a8ac9', 1.4);
  for (let i = 0; i < 3; i++) drawShipW(ctx, 1260 + i * 210, 560, 0.9, t, { ph: i, hull: '#5c2c16', sail: '#f3e4c2' });
  drawShipW(ctx, lerp(340, 1180, ease(p)), 615, 1.25, t, { hull: '#1e3a8a', sail: '#f8fafc', cannons: true });
} });

// 75 — 0 British ships lost, ~22 Enemy ships lost; Nelson dies victorious -> Unrivaled Seas!
SHOTS.push({ start: L(75).start, end: spanEnd(75), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#cce7fb', '#eef8ff', t, 'rays');
  eraBanner(ctx, 'NAVAL SUPREMACY', '0 LOST VS 22 ENEMY · NELSON FALLS', '#0284c7', lt);
  drawActor(ctx, { role: 'admiral', x: 620, y: 745, s: 410, face: { eyes: 'happy', mouth: 'smile' } });
  rrect(ctx, 1020, 310, 560, 320, 22); fillStroke(ctx, '#fffdf8', 5, '#ffd24d');
  hText(ctx, 'BRITISH SHIPS LOST: 0', 1300, 405, 36, '#15803d', '#ffffff', 5);
  hText(ctx, 'ENEMY SHIPS LOST: ~22', 1300, 480, 36, '#be123c', '#ffffff', 5);
  hText(ctx, 'UNRIVALED ON THE OCEANS', 1300, 555, 28, '#c2410c', '#ffffff', 4);
} });

// 76 — 1815 Waterloo: Wellington defeats Napoleon finally!
SHOTS.push({ start: L(76).start, end: spanEnd(76), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#c8ece7', '#effbf9', t, 'embers');
  eraBanner(ctx, '18 JUN 1815', 'WATERLOO · NAPOLEON DEFEATED', '#ef4444', lt);
  drawActor(ctx, { role: 'redcoat', x: 640, y: 745, s: 410, arms: { L: [0.4, -0.1], R: [2.4, 0.2] }, face: { eyes: 'normal', mouth: 'grin' } });
  drawActor(ctx, { role: 'napoleon', x: 1320, y: 745, s: 380, lean: 0.35, face: { eyes: 'x', mouth: 'frown' } });
  hText(ctx, 'NO EUROPEAN RIVAL LEFT', 960, 200, 50, '#c2410c', '#ffffff', 8);
} });

// 77 — 1815–1914 Pax Britannica: Two-Power Standard Royal Navy!
SHOTS.push({ start: L(77).start, end: spanEnd(77), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#e4dcf8', '#f6f4fe', t, 'rays');
  eraBanner(ctx, '1815–1914', 'PAX BRITANNICA · THE LONE SUPERPOWER', '#d97706', lt);
  drawWaves(ctx, 680, t, '#62c9eb', '#2a8ac9', 1.1);
  for (let i = 0; i < 3; i++) drawShipW(ctx, 480 + i * 480, 610, 1.35, t, { ph: i, hull: '#1e293b', sail: '#f8fafc', cannons: true, redCross: true });
  hText(ctx, 'NAVY > NEXT TWO NAVIES COMBINED', 960, 195, 46, '#c2410c', '#ffffff', 8);
} });

// 78 — Gibraltar, Singapore, Hong Kong, 1875 Suez Canal, £ Pound & London Finance
SHOTS.push({ start: L(78).start, end: spanEnd(78), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#fcdcd3', '#fff4ee', t, 'grid');
  eraBanner(ctx, '1875 AD', 'CHOKEPOINTS · SUEZ CANAL · £ STERLING', '#0284c7', lt);
  drawWorldContinents(ctx, 760, 495, 1.15, '#334155', '#e03e36', 2);
  rrect(ctx, 1320, 280, 460, 410, 22); fillStroke(ctx, '#fffdf8', 5, '#ffd24d');
  hText(ctx, '£ STERLING', 1550, 380, 48, '#c2410c', '#ffffff', 6);
  hText(ctx, 'GIBRALTAR · SUEZ', 1550, 470, 28, '#1e293b', '#ffffff', 4);
  hText(ctx, 'SINGAPORE · HONG KONG', 1550, 535, 28, '#0369a1', '#ffffff', 4);
} });

// 79 — 1839 Opium War: Gunboats force China to hand over Hong Kong
SHOTS.push({ start: L(79).start, end: spanEnd(79), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#f9ebc7', '#fff9ec', t, 'embers');
  eraBanner(ctx, '1839–1842', 'OPIUM WAR · HONG KONG CEDED', '#ef4444', lt);
  drawWaves(ctx, 680, t, '#62c9eb', '#2a8ac9', 1.3);
  drawShipW(ctx, 640, 615, 1.35, t, { hull: '#334155', sail: '#f8fafc', cannons: true });
  rrect(ctx, 1120, 320, 480, 280, 20); fillStroke(ctx, '#fffdf8', 5, '#ef4444');
  hText(ctx, 'HONG KONG CEDED', 1360, 430, 40, '#be123c', '#ffffff', 6);
  hText(ctx, 'GUNBOAT DIPLOMACY', 1360, 505, 28, '#c2410c', '#ffffff', 4);
} });

// 80 — 1857 Revolt crushed -> 1858 India transferred to British Crown
SHOTS.push({ start: L(80).start, end: spanEnd(80), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#f9ebc7', '#fff9ec', t, 'embers');
  eraBanner(ctx, '1857–1858', 'REVOLT CRUSHED · BRITISH CROWN RULE', '#ef4444', lt);
  drawIndiaMap(ctx, 640, 490, 1.35, '#b91c1c', false);
  drawCrownProp(ctx, 1280, 420, 1.85);
  hText(ctx, '1858 · BRITISH RAJ BEGINS', 1280, 585, 42, '#c2410c', '#ffffff', 7);
} });

// 81 — 19th century famines + 1943 Bengal Famine (30 lakh deaths while food exported)
SHOTS.push({ start: L(81).start, end: spanEnd(81), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#d5e0ec', '#f0f5fa', t, 'smoke', 81);
  eraBanner(ctx, '1943', 'BENGAL FAMINE · 30 LAKH DEAD', '#475569', lt);
  drawIndiaMap(ctx, 600, 490, 1.25, '#475569', true);
  rrect(ctx, 1020, 300, 560, 350, 20); fillStroke(ctx, '#fffdf8', 5, '#64748b');
  hText(ctx, '1943 BENGAL FAMINE', 1300, 400, 40, '#be123c', '#ffffff', 6);
  hText(ctx, '~30 LAKH LIVES LOST', 1300, 475, 36, '#0f172a', '#ffffff', 5);
  hText(ctx, 'GRAIN EXPORTED FOR WAR', 1300, 548, 28, '#475569', '#ffffff', 4);
} });

// 82 — 1920 Peak: 45 Crore people, 1/4 Earth -> WWI bombs & US debt cracks!
SHOTS.push({ start: L(82).start, end: spanEnd(82), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#cce7fb', '#eef8ff', t, 'embers');
  eraBanner(ctx, '1914–1920s', 'PEAK 45 CRORE · WWI DEBT CRACKS', '#f59e0b', lt);
  drawWorldContinents(ctx, 740, 490, 1.15, '#334155', '#e03e36', 2);
  rrect(ctx, 1280, 300, 480, 350, 20); fillStroke(ctx, '#fffdf8', 5, '#ef4444');
  hText(ctx, '45 CRORE · 1/4 EARTH', 1520, 400, 36, '#c2410c', '#ffffff', 5);
  hText(ctx, 'BANKRUPTED BY WWI', 1520, 480, 34, '#be123c', '#ffffff', 5);
  hText(ctx, 'DEBT TO USA', 1520, 548, 30, '#15803d', '#ffffff', 4);
} });

// 83 — Freedom struggles rise (Gandhi leads millions) + WWII leaves Britain broke
SHOTS.push({ start: L(83).start, end: spanEnd(83), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#c8ece7', '#effbf9', t, 'clean');
  eraBanner(ctx, '1930s–1945', 'FREEDOM MOVEMENTS & WWII EXHAUSTION', '#d97706', lt);
  drawActor(ctx, { role: 'gandhi', x: 640, y: 745, s: 410, face: { eyes: 'normal', mouth: 'serious' } });
  drawActor(ctx, { role: 'citizen', x: 900, y: 745, s: 340, face: { eyes: 'wide', mouth: 'smile' } });
  hText(ctx, 'QUIT INDIA · MASS STRUGGLE', 1240, 320, 42, '#b45309', '#ffffff', 7);
} });

// 84 — 1947 India Free -> Jewel leaves Crown -> Decolonization wave
SHOTS.push({ start: L(84).start, end: spanEnd(84), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#e4dcf8', '#f6f4fe', t, 'rays');
  eraBanner(ctx, '15 AUG 1947', 'INDIA INDEPENDENT · DECOLONIZATION', '#16a34a', lt);
  drawIndiaMap(ctx, 640, 490, 1.35, '#22c55e', false);
  rrect(ctx, 1020, 310, 560, 320, 22); fillStroke(ctx, '#fffdf8', 5, '#4ade80');
  hText(ctx, '1947 · FREE INDIA', 1300, 425, 50, '#c2410c', '#ffffff', 7);
  hText(ctx, 'EMPIRE DISMANTLES', 1300, 510, 34, '#15803d', '#ffffff', 5);
} });

// 85 — 1956 Suez Crisis (US pressure) & 1997 Hong Kong returned to China!
SHOTS.push({ start: L(85).start, end: spanEnd(85), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#e4dcf8', '#f6f4fe', t, 'clean');
  eraBanner(ctx, '1956 & 1997', 'END OF THE BRITISH EMPIRE', '#2563eb', lt);
  rrect(ctx, 320, 310, 580, 330, 22); fillStroke(ctx, '#fffdf8', 5, '#60a5fa');
  hText(ctx, '1956 · SUEZ CRISIS', 610, 425, 38, '#0369a1', '#ffffff', 6);
  hText(ctx, 'USA TAKES THE LEAD', 610, 500, 30, '#1e293b', '#ffffff', 4);
  rrect(ctx, 1020, 310, 580, 330, 22); fillStroke(ctx, '#fffdf8', 5, '#f87171');
  hText(ctx, '1997 · HONG KONG', 1310, 425, 38, '#be123c', '#ffffff', 6);
  hText(ctx, 'FINAL CHAPTER ENDS', 1310, 500, 30, '#1e293b', '#ffffff', 4);
} });

// 86 — Full 6-Pillar Synthesis: Sea + Navy + Parliament + Bank + Industry + Colonial Plunder
SHOTS.push({ start: L(86).start, end: spanEnd(86), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#fcdcd3', '#fff4ee', t, 'rays');
  eraBanner(ctx, 'SUMMARY', 'THE 6 PILLARS OF POWER', '#d97706', lt);
  const cols = [
    ['1. ISLAND SEA', '#38bdf8'], ['2. ROYAL NAVY', '#60a5fa'],
    ['3. PARLIAMENT', '#4ade80'], ['4. BANK & CREDIT', '#ffd24d'],
    ['5. INDUSTRY', '#fb923c'], ['6. COLONIAL WEALTH', '#ef4444'],
  ];
  cols.forEach(([lbl, col], idx) => {
    const cx = 360 + (idx % 3) * 600, cy = idx < 3 ? 330 : 580;
    rrect(ctx, cx - 240, cy - 85, 480, 170, 18); fillStroke(ctx, '#1b2640', 5, col);
    hText(ctx, lbl, cx, cy, 34, col, '#ffffff', 5);
  });
} });

// 87 — The One Promised Secret: TRUST IN RULES & RULE OF LAW!
SHOTS.push({ start: L(87).start, end: spanEnd(87), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#f9ebc7', '#fff9ec', t, 'rays');
  eraBanner(ctx, 'THE #1 SECRET', 'TRUST IN RULES & THE RULE OF LAW', '#d97706', lt);
  drawBalanceScale(ctx, 560, 495, 0, 1.35, 'LAW', 'KING');
  rrect(ctx, 940, 260, 720, 440, 24); fillStroke(ctx, '#fffdf8', 6, '#ffd24d');
  hText(ctx, 'TRUE SUPERPOWER:', 1300, 355, 36, '#0369a1', '#ffffff', 5);
  hText(ctx, 'TRUST IN LAW', 1300, 445, 58, '#c2410c', '#ffffff', 8);
  hText(ctx, 'COURTS · PROPERTY RIGHTS · LIMITS', 1300, 545, 28, '#1e293b', '#ffffff', 4);
} });

// 88 — Trust breeds trade & invention — given at home, denied to colonies!
SHOTS.push({ start: L(88).start, end: spanEnd(88), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#cfead6', '#f2faee', t, 'clean');
  eraBanner(ctx, 'DOUBLE STANDARD', 'TRUST AT HOME · DENIED TO COLONIES', '#fb923c', lt);
  rrect(ctx, 220, 270, 660, 440, 22); fillStroke(ctx, '#fffdf8', 5, '#4ade80');
  hText(ctx, 'BRITAIN', 550, 360, 46, '#15803d', '#ffffff', 7);
  hText(ctx, 'FAIR COURTS & RIGHTS', 550, 470, 32, '#1e293b', '#ffffff', 4);
  hText(ctx, 'INNOVATION & TRUST', 550, 540, 32, '#c2410c', '#ffffff', 4);

  rrect(ctx, 1040, 270, 660, 440, 22); fillStroke(ctx, '#fffdf8', 5, '#ef4444');
  hText(ctx, 'COLONIES', 1370, 360, 46, '#be123c', '#ffffff', 7);
  hText(ctx, 'EXTRACTION & FORCE', 1370, 470, 32, '#1e293b', '#ffffff', 4);
  hText(ctx, 'NO EQUAL RIGHTS', 1370, 540, 32, '#be123c', '#ffffff', 4);
} });

// 89 — Changed the world (building & destroying): Neither pure hero nor pure villain — Truth lies between
SHOTS.push({ start: L(89).start, end: spanEnd(89), tr: 'whip', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#cce7fb', '#eef8ff', t, 'stars');
  eraBanner(ctx, 'THE FULL TRUTH', 'NEITHER PURE HERO NOR PURE VILLAIN', '#d97706', lt);
  drawBalanceScale(ctx, 960, 495, Math.sin(t * 1.4) * 0.06, 1.5, 'CREATION', 'DESTRUCTION');
} });

// 90 — Outro: What was England's greatest strength? Comment & tell which Empire next! (@HARDTORELATE)
SHOTS.push({ start: L(90).start, end: spanEnd(90), tr: 'cut', draw(ctx, lt, t, dur) {
  stageBg(ctx, '#cce7fb', '#eef8ff', t, 'rays');
  eraBanner(ctx, '@HARDTORELATE', 'SUBSCRIBE & COMMENT NEXT EMPIRE', '#d97706', lt);
  drawActor(ctx, { role: 'citizen', x: 520, y: 745, s: 390, cols: ['#e03e36', '#ffd24d'], arms: { L: [2.4, 0.2], R: [0.6, -0.3] }, face: { eyes: 'happy', mouth: 'grin' } });
  rrect(ctx, 840, 270, 820, 420, 24); fillStroke(ctx, '#fffdf8', 6, '#ffd24d');
  hText(ctx, 'YOUR OPINION?', 1250, 365, 52, '#c2410c', '#ffffff', 8);
  hText(ctx, 'WHICH EMPIRE SHOULD WE COVER NEXT?', 1250, 470, 30, '#0f172a', '#ffffff', 5);
  hText(ctx, 'COMMENT BELOW  ·  @HARDTORELATE', 1250, 560, 28, '#0369a1', '#ffffff', 4);
} });
