// ---------- Light-Mode Pastel Documentary Art Library (1920x1080 Widescreen) ----------
const GF = UI_FONT;

function hText(ctx, str, x, y, size, fill = '#1e293b', stroke = '#fffdf8', sw = 0, weight = 700, align = 'center') {
  ctx.font = `${weight} ${size}px ${GF}`;
  ctx.textAlign = align;
  ctx.textBaseline = 'middle';
  if (sw > 0) { ctx.lineWidth = sw; ctx.strokeStyle = stroke; ctx.lineJoin = 'round'; ctx.strokeText(str, x, y); }
  ctx.fillStyle = fill;
  ctx.fillText(str, x, y);
}

function drawSoftCloud(ctx, x, y, s, seed = 1, alpha = 0.85) {
  ctx.save(); ctx.globalAlpha = alpha;
  const R = rng(seed);
  const bumps = [[-1.05, .14, .44], [-.52, -.18, .6], [.1, -.35, .7], [.72, -.1, .52], [1.15, .16, .38]];
  ctx.beginPath();
  bumps.forEach(([bx, by, br]) => {
    const k = .88 + R() * .25;
    ctx.moveTo(x + (bx + br * k) * s, y + by * s);
    ctx.arc(x + bx * s, y + by * s, br * k * s, 0, TAU);
  });
  ctx.rect(x - 1.2 * s, y + .04 * s, 2.4 * s, .36 * s);
  ctx.lineWidth = Math.max(2.5, s * .045); ctx.strokeStyle = 'rgba(100, 145, 185, 0.38)'; ctx.stroke();
  ctx.fillStyle = '#ffffff'; ctx.fill();
  ctx.restore();
}

function stageBg(ctx, top = '#cde8fb', bot = '#f0f8ff', t = 0, mode = 'clean', seed = 7) {
  const g = ctx.createLinearGradient(0, -150, 0, H + 150);
  g.addColorStop(0, top); g.addColorStop(1, bot);
  ctx.fillStyle = g;
  ctx.fillRect(-900, -500, W + 1800, H + 1000);

  // Airy pastel clouds drifting across every scene backdrop
  const Rcloud = rng(seed + 101);
  for (let i = 0; i < 4; i++) {
    const cx = ((Rcloud() * 2300 + t * (16 + i * 5)) % 2400) - 240;
    const cy = 110 + i * 68 + Math.sin(t * 0.7 + i) * 6;
    drawSoftCloud(ctx, cx, cy, 56 + (i % 2) * 24, seed + i * 7, 0.65);
  }

  // Subtle floating aesthetic pastel bubbles/sparkles
  const Rdot = rng(seed + 303);
  const dotCols = ['#7dd3fc', '#86efac', '#fcd34d', '#f9a8d4', '#c4b5fd'];
  ctx.save();
  for (let i = 0; i < 16; i++) {
    const x = (Rdot() * W + Math.sin(t * 0.8 + i) * 28) % W;
    const y = H - ((Rdot() * H + t * (24 + (i % 4) * 10)) % H);
    ctx.globalAlpha = 0.22 + 0.14 * Math.sin(t * 2 + i);
    circle(ctx, x, y, 7 + (i % 4) * 5);
    ctx.fillStyle = dotCols[i % dotCols.length];
    ctx.fill();
  }
  ctx.restore();

  if (mode === 'grid') {
    ctx.strokeStyle = 'rgba(30, 58, 95, 0.055)'; ctx.lineWidth = 2;
    for (let x = -400; x <= W + 400; x += 120) { ctx.beginPath(); ctx.moveTo(x, -200); ctx.lineTo(x, H + 200); ctx.stroke(); }
    for (let y = -200; y <= H + 200; y += 120) { ctx.beginPath(); ctx.moveTo(-400, y); ctx.lineTo(W + 400, y); ctx.stroke(); }
  } else if (mode === 'rays') {
    ctx.save(); ctx.translate(W / 2, H * 0.44); ctx.rotate(t * 0.045);
    ctx.fillStyle = 'rgba(255, 255, 255, 0.28)';
    for (let i = 0; i < 12; i++) {
      const a0 = (i / 12) * TAU, a1 = a0 + 0.14;
      ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.cos(a0) * 2000, Math.sin(a0) * 2000); ctx.lineTo(Math.cos(a1) * 2000, Math.sin(a1) * 2000); ctx.closePath(); ctx.fill();
    }
    ctx.restore();
  } else if (mode === 'stars') {
    const R = rng(seed);
    ctx.save();
    for (let i = 0; i < 24; i++) {
      const x = R() * W, y = R() * H * 0.72;
      const sc = 8 + 7 * Math.abs(Math.sin(t * (1.8 + R()) + i));
      ctx.globalAlpha = 0.48;
      sparkle(ctx, x, y, sc, 0.75);
    }
    ctx.restore();
  } else if (mode === 'rain') {
    const R = rng(seed);
    ctx.strokeStyle = 'rgba(59, 130, 246, 0.32)'; ctx.lineWidth = 3; ctx.lineCap = 'round';
    for (let i = 0; i < 38; i++) {
      const x = (R() * W + t * 180) % W, y = (R() * H + t * 880) % H;
      ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - 12, y + 32); ctx.stroke();
    }
  } else if (mode === 'embers') {
    const R = rng(seed);
    ctx.save();
    for (let i = 0; i < 26; i++) {
      const x = (R() * W + Math.sin(t * 1.4 + i) * 35) % W;
      const y = H - ((R() * H + t * (95 + R() * 75)) % H);
      ctx.globalAlpha = 0.45 + 0.4 * Math.sin(t * 3 + i);
      circle(ctx, x, y, 4 + R() * 4); ctx.fillStyle = i % 2 ? '#f97316' : '#f59e0b'; ctx.fill();
    }
    ctx.restore();
  } else if (mode === 'smoke') {
    const R = rng(seed);
    ctx.save();
    for (let i = 0; i < 12; i++) {
      const x = (R() * W + t * (28 + R() * 20)) % (W + 300) - 150;
      const y = 160 + R() * 460;
      ctx.globalAlpha = 0.22;
      circle(ctx, x, y, 65 + R() * 75); ctx.fillStyle = '#cbd5e1'; ctx.fill();
    }
    ctx.restore();
  }
}

function shotPopFx(ctx, seed, lt, t, dur) {
  const R = rng(seed * 31 + 7);
  ctx.save();
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  // Comic pop burst + expanding ring on shot entrance
  if (lt < 0.48) {
    const k = clamp(lt / 0.48);
    const sx = 180 + R() * 1560, sy = 155 + R() * 240;
    ctx.globalAlpha = (1 - k) * 0.8;
    const bSc = Math.sin(k * Math.PI);
    burst(ctx, sx, sy, 36 * bSc + 8, 9, seed % 2 ? '#fde047' : '#7dd3fc', seed);
    circle(ctx, sx, sy, 22 + k * 95);
    ctx.lineWidth = 4; ctx.strokeStyle = seed % 2 ? '#f59e0b' : '#0ea5e9'; ctx.stroke();
  }
  // Mid-shot energetic pop ring + sparkle accents
  const midT = lt - dur * 0.48;
  if (midT >= 0 && midT < 0.42) {
    const mk = clamp(midT / 0.42);
    const mx = 220 + R() * 1480, my = 180 + R() * 260;
    ctx.globalAlpha = (1 - mk) * 0.72;
    circle(ctx, mx, my, 16 + mk * 80);
    ctx.lineWidth = 3.5; ctx.strokeStyle = '#10b981'; ctx.stroke();
    sparkle(ctx, mx, my, 24 * (1 - mk * 0.4), 1 - mk);
  }
  // Ambient rhythmic floating sparkles
  for (let i = 0; i < 6; i++) {
    const bx = 130 + R() * 1660, by = 140 + R() * 640;
    const ph = ((t + i * 0.45) % 2.1) / 2.1;
    if (ph < 0.4) {
      sparkle(ctx, bx, by, 15 * Math.sin((ph / 0.4) * Math.PI), 0.75);
    }
  }
  // Clean pastel documentary timeline progress bar at very top edge
  const prog = clamp(t / (typeof DUR === 'number' && DUR > 0 ? DUR : 1300));
  ctx.globalAlpha = 0.85;
  ctx.fillStyle = 'rgba(15, 23, 42, 0.1)';
  ctx.fillRect(0, 0, W, 7);
  ctx.fillStyle = '#0ea5e9';
  ctx.fillRect(0, 0, W * prog, 7);
  ctx.restore();
}

function eraBanner(ctx, yearStr, titleStr, col = '#0284c7', lt = 0.5) {
  const k = clamp(lt / 0.25);
  const sc = 0.8 + 0.2 * backOut(k);
  const dx = lerp(-180, 0, easeOut(k));
  ctx.save();
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.translate(64 + dx, 60);
  ctx.scale(sc, sc);
  ctx.globalAlpha = clamp(lt / 0.12);
  ctx.font = `700 25px ${GF}`;
  const tw = Math.max(270, ctx.measureText(titleStr).width + (yearStr ? 185 : 64));
  rrect(ctx, 4, 5, tw, 56, 14); ctx.fillStyle = 'rgba(15, 23, 42, 0.14)'; ctx.fill();
  rrect(ctx, 0, 0, tw, 56, 14);
  ctx.fillStyle = 'rgba(255, 253, 248, 0.96)'; ctx.fill();
  ctx.lineWidth = 3; ctx.strokeStyle = col; ctx.stroke();
  if (yearStr) {
    rrect(ctx, 7, 7, 136, 42, 10); ctx.fillStyle = col; ctx.fill();
    hText(ctx, yearStr, 75, 29, 22, '#ffffff', '#000', 0, 800);
    hText(ctx, titleStr, 158, 29, 24, '#0f172a', '#000', 0, 700, 'left');
  } else {
    hText(ctx, titleStr, 26, 29, 24, '#0f172a', '#000', 0, 700, 'left');
  }
  ctx.restore();
}

function drawWaves(ctx, yBase, t, colA = '#5dc4e8', colB = '#2784c4', rough = 1) {
  const lightA = colA.startsWith('#0') || colA.startsWith('#1') ? '#56c1e6' : colA;
  const lightB = colB.startsWith('#0') || colB.startsWith('#1') ? '#2680bf' : colB;
  const g = ctx.createLinearGradient(0, yBase, 0, H + 300);
  g.addColorStop(0, lightA); g.addColorStop(1, lightB);
  ctx.beginPath(); ctx.moveTo(-700, H + 400); ctx.lineTo(-700, yBase);
  for (let x = -700; x <= W + 700; x += 65) {
    const wy = yBase + Math.sin(x * 0.012 + t * 2.6) * 14 * rough + Math.cos(x * 0.025 - t * 1.8) * 7 * rough;
    ctx.lineTo(x, wy);
  }
  ctx.lineTo(W + 700, H + 400); ctx.closePath();
  ctx.fillStyle = g; ctx.fill();
  ctx.lineWidth = 5; ctx.strokeStyle = 'rgba(255, 255, 255, 0.85)'; ctx.stroke();
}

function drawBritainSil(ctx, cx, cy, scale = 1, fill = '#ef4444', glowCol = null) {
  ctx.save(); ctx.translate(cx, cy); ctx.scale(scale, scale);
  if (glowCol) { ctx.shadowColor = glowCol; ctx.shadowBlur = 22; }
  path(ctx, [
    [-22, -165], [14, -158], [32, -135], [18, -112], [28, -92],
    [12, -70], [34, -48], [26, -24], [52, 8], [62, 42],
    [76, 68], [58, 92], [70, 114], [48, 128], [14, 126],
    [-24, 134], [-68, 152], [-76, 140], [-36, 114], [-42, 92],
    [-22, 74], [-48, 56], [-44, 24], [-24, 12], [-34, -20],
    [-52, -48], [-38, -86], [-56, -120], [-34, -148]
  ]);
  fillStroke(ctx, fill, 4.5, INK);
  path(ctx, [
    [-92, -32], [-66, -34], [-62, 6], [-72, 42], [-102, 52], [-114, 24], [-108, -14]
  ]);
  fillStroke(ctx, fill, 4, INK);
  ctx.restore();
}

function drawIndiaMap(ctx, cx, cy, scale = 1, fill = '#f59e0b', bengalHighlight = false) {
  ctx.save(); ctx.translate(cx, cy); ctx.scale(scale, scale);
  path(ctx, [
    [-18, -145], [8, -150], [26, -124], [12, -98], [45, -72],
    [98, -68], [136, -86], [148, -56], [116, -28], [96, 10],
    [60, 42], [28, 92], [2, 152], [-16, 146], [-46, 86],
    [-72, 22], [-96, -8], [-112, -42], [-78, -64], [-58, -92], [-44, -126]
  ]);
  fillStroke(ctx, fill, 4.5, INK);
  if (bengalHighlight) {
    path(ctx, [[52, -62], [108, -62], [114, -14], [62, -6], [46, -32]]);
    fillStroke(ctx, '#fde047', 3.5, '#dc2626');
  }
  ctx.restore();
}

function drawWorldContinents(ctx, cx, cy, scale = 1, baseCol = '#7ec896', ukCol = '#ef4444', redRegions = 0) {
  ctx.save(); ctx.translate(cx, cy); ctx.scale(scale, scale);
  rrect(ctx, -430, -220, 860, 440, 26);
  fillStroke(ctx, '#bce3f7', 5, '#4c8fb8');
  const land = baseCol.startsWith('#2') || baseCol.startsWith('#3') ? '#87cfa0' : baseCol;
  path(ctx, [[-380, -140], [-230, -165], [-160, -110], [-190, -35], [-240, 12], [-270, 32], [-310, 8], [-350, -65]]);
  fillStroke(ctx, redRegions >= 1 ? ukCol : land, 3);
  path(ctx, [[-245, 42], [-175, 58], [-160, 125], [-200, 195], [-228, 175], [-252, 95]]);
  fillStroke(ctx, land, 3);
  path(ctx, [[-95, -140], [20, -155], [40, -68], [-85, -52]]);
  fillStroke(ctx, land, 3);
  circle(ctx, -96, -98, 16); fillStroke(ctx, ukCol, 3);
  path(ctx, [[-95, -38], [28, -32], [58, 22], [18, 152], [-22, 148], [-54, 62], [-96, 18]]);
  fillStroke(ctx, redRegions >= 2 ? '#e04f47' : land, 3);
  path(ctx, [[32, -152], [350, -148], [370, -52], [270, -18], [190, 22], [105, -24], [38, -42]]);
  fillStroke(ctx, land, 3);
  path(ctx, [[122, -26], [174, -22], [156, 62], [134, 58], [114, 14]]);
  fillStroke(ctx, redRegions >= 1 ? ukCol : land, 3);
  path(ctx, [[245, 86], [345, 78], [355, 148], [260, 156], [236, 124]]);
  fillStroke(ctx, redRegions >= 2 ? ukCol : land, 3);
  ctx.restore();
}

function drawUnionJack(ctx, x, y, w, h) {
  ctx.save(); ctx.translate(x, y);
  rrect(ctx, 0, 0, w, h, 8); fillStroke(ctx, '#174299', 4);
  ctx.save(); rrect(ctx, 0, 0, w, h, 8); ctx.clip();
  ctx.strokeStyle = '#fff'; ctx.lineWidth = h * 0.19;
  ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(w, h); ctx.moveTo(w, 0); ctx.lineTo(0, h); ctx.stroke();
  ctx.strokeStyle = '#e02430'; ctx.lineWidth = h * 0.085;
  ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(w, h); ctx.moveTo(w, 0); ctx.lineTo(0, h); ctx.stroke();
  ctx.fillStyle = '#fff';
  ctx.fillRect(0, h * 0.36, w, h * 0.28); ctx.fillRect(w * 0.41, 0, w * 0.18, h);
  ctx.fillStyle = '#e02430';
  ctx.fillRect(0, h * 0.41, w, h * 0.18); ctx.fillRect(w * 0.44, 0, w * 0.12, h);
  ctx.restore();
  rrect(ctx, 0, 0, w, h, 8); ctx.lineWidth = 4; ctx.strokeStyle = INK; ctx.stroke();
  ctx.restore();
}

function drawActor(ctx, o) {
  const role = o.role || 'citizen';
  const map = {
    king: { cols: ['#c82333', '#f5b82e'], vest: '#7c1220', hat: 'none', badge: 'crown' },
    queen: { cols: ['#d62839', '#ffd966'], vest: '#921426', hat: 'none', badge: 'queenCrown' },
    pope: { cols: ['#fffdf8', '#e5b842'], vest: '#b91c1c', hat: 'none', badge: 'mitre' },
    viking: { cols: ['#7b5e43', '#a38262'], vest: '#4d3826', hat: 'none', badge: 'viking' },
    roman: { cols: ['#dc2626', '#eab308'], vest: '#991b1b', hat: 'none', badge: 'roman' },
    knight: { cols: ['#7b8a9c', '#cbd5e1'], vest: '#475569', hat: 'none', badge: 'knight' },
    admiral: { cols: ['#1d4ed8', '#f5b82e'], vest: '#fffdf8', hat: 'captain', badge: 'none' },
    napoleon: { cols: ['#1e3a8a', '#f8fafc'], vest: '#ffffff', hat: 'captain', badge: 'none' },
    redcoat: { cols: ['#ef4444', '#fffdf8'], vest: '#fffdf8', hat: 'captain', badge: 'none' },
    merchant: { cols: ['#16a34a', '#fbbf24'], vest: '#15803d', hat: 'none', badge: 'tophat' },
    judge: { cols: ['#334155', '#475569'], vest: '#fffdf8', hat: 'none', badge: 'wig' },
    peasant: { cols: ['#a17449', '#7d5633'], vest: '#634326', hat: 'none', badge: 'cap' },
    worker: { cols: ['#64748b', '#94a3b8'], vest: '#475569', hat: 'none', badge: 'cap' },
    indianKing: { cols: ['#ea580c', '#ffd24d'], vest: '#b91c1c', hat: 'none', badge: 'turban' },
    gandhi: { cols: ['#fffdf8', '#f1ead8'], vest: '#e7dec8', hat: 'none', badge: 'glasses' },
    pirate: { cols: ['#dc2626', '#3b2f42'], vest: '#523428', hat: 'bandana', badge: 'none' },
  };
  const cfg = map[role] || { cols: PAL.blue, hat: 'none', badge: 'none' };
  const tNow = typeof window._tNow === 'number' ? window._tNow : 0;
  const seedX = (o.x || 0) * 0.013;
  const liveBob = o.bob != null ? o.bob : Math.sin(tNow * 4.4 + seedX) * 0.015;
  const liveTilt = o.headTilt != null ? o.headTilt : Math.sin(tNow * 2.4 + seedX) * 0.035;
  const baseArms = o.arms || { L: [0.3, -0.15], R: [0.3, -0.15] };
  const animArms = o.arms ? baseArms : {
    L: [0.32 + Math.sin(tNow * 3.1 + seedX) * 0.08, -0.15],
    R: [0.32 - Math.sin(tNow * 2.8 + seedX) * 0.09, -0.15],
  };
  const f = Object.assign({ blink: ((tNow + seedX) % 3.4) > 3.24 ? 1 : 0 }, o.face || {});
  const opts = Object.assign(
    { cols: cfg.cols, vest: cfg.vest, hat: cfg.hat },
    o,
    { bob: liveBob, headTilt: liveTilt, arms: animArms, face: f }
  );
  drawStick(ctx, opts);

  const s = o.s || 400, flip = o.flip || 1;
  ctx.save();
  ctx.translate(o.x, o.y);
  ctx.scale(s * flip, s * (o.squash || 1));
  ctx.rotate(o.lean || 0);
  ctx.translate(0, liveBob - 0.765);
  ctx.rotate(liveTilt);
  const b = o.badge || cfg.badge;
  if (b === 'crown' || b === 'queenCrown') {
    const gc = b === 'queenCrown' ? '#ffe066' : '#f4c430';
    path(ctx, [[-0.14, -0.13], [-0.16, -0.29], [-0.07, -0.2], [0, -0.32], [0.07, -0.2], [0.16, -0.29], [0.14, -0.13]]);
    fillStroke(ctx, gc, 0.015);
    circle(ctx, 0, -0.19, 0.022); fillStroke(ctx, '#ef4444', 0.008);
    if (b === 'queenCrown') {
      ctx.beginPath(); ctx.arc(0, 0.24, 0.16, Math.PI * 0.1, Math.PI * 0.9);
      ctx.lineWidth = 0.045; ctx.strokeStyle = '#ffffff'; ctx.stroke();
    }
  } else if (b === 'mitre') {
    path(ctx, [[-0.13, -0.14], [-0.09, -0.34], [0, -0.4], [0.09, -0.34], [0.13, -0.14]]);
    fillStroke(ctx, '#fffdf8', 0.015);
    line(ctx, 0, -0.33, 0, -0.18, 0.016, '#eab308');
    line(ctx, -0.05, -0.26, 0.05, -0.26, 0.016, '#eab308');
  } else if (b === 'viking') {
    ctx.beginPath(); ctx.arc(0, -0.04, 0.195, Math.PI, 0); fillStroke(ctx, '#94a3b8', 0.015);
    path(ctx, [[-0.18, -0.08], [-0.28, -0.26], [-0.14, -0.16]]); fillStroke(ctx, '#fef3c7', 0.014);
    path(ctx, [[0.18, -0.08], [0.28, -0.26], [0.14, -0.16]]); fillStroke(ctx, '#fef3c7', 0.014);
  } else if (b === 'roman') {
    ctx.beginPath(); ctx.arc(0, -0.04, 0.195, Math.PI, 0); fillStroke(ctx, '#eab308', 0.015);
    ctx.beginPath(); ctx.arc(0, -0.16, 0.15, Math.PI, 0); fillStroke(ctx, '#ef4444', 0.014);
  } else if (b === 'knight') {
    ctx.beginPath(); ctx.arc(0, -0.04, 0.195, Math.PI, 0); fillStroke(ctx, '#cbd5e1', 0.015);
    line(ctx, -0.14, -0.04, 0.14, -0.04, 0.018);
  } else if (b === 'tophat') {
    rrect(ctx, -0.22, -0.16, 0.44, 0.04, 0.015); fillStroke(ctx, '#1e293b', 0.014);
    rrect(ctx, -0.14, -0.36, 0.28, 0.21, 0.02); fillStroke(ctx, '#334155', 0.014);
    ctx.fillStyle = '#ef4444'; ctx.fillRect(-0.14, -0.2, 0.28, 0.035);
  } else if (b === 'wig') {
    circle(ctx, -0.16, -0.02, 0.08); circle(ctx, 0.16, -0.02, 0.08);
    circle(ctx, -0.17, 0.09, 0.07); circle(ctx, 0.17, 0.09, 0.07);
    ctx.fillStyle = '#f8fafc'; ctx.fill(); ctx.lineWidth = 0.012; ctx.strokeStyle = INK; ctx.stroke();
  } else if (b === 'turban') {
    ellipse(ctx, 0, -0.14, 0.22, 0.11, -0.08); fillStroke(ctx, '#f59e0b', 0.015);
    circle(ctx, 0.02, -0.22, 0.04); fillStroke(ctx, '#ef4444', 0.012);
  } else if (b === 'glasses') {
    circle(ctx, -0.072, -0.005, 0.055); ctx.lineWidth = 0.012; ctx.strokeStyle = '#1e293b'; ctx.stroke();
    circle(ctx, 0.072, -0.005, 0.055); ctx.stroke();
    line(ctx, -0.017, -0.005, 0.017, -0.005, 0.01, '#1e293b');
  } else if (b === 'cap') {
    ctx.beginPath(); ctx.arc(0, -0.06, 0.19, Math.PI, 0); fillStroke(ctx, '#8b6e55', 0.014);
    rrect(ctx, -0.05, -0.1, 0.26, 0.04, 0.02); fillStroke(ctx, '#6b513d', 0.012);
  }
  ctx.restore();
}

function drawShipW(ctx, x, y, s, t, o = {}) {
  ctx.save();
  ctx.translate(x, y + (o.sink || 0) * 180 + Math.sin(t * 2.1 + (o.ph || 0)) * 9 * s);
  ctx.rotate((o.tilt || 0) + Math.sin(t * 1.4 + (o.ph || 0)) * 0.032);
  ctx.scale(s * (o.flip || 1), s);
  const hull = o.hull || '#9c522b', sail = o.sail || '#fffaf0', trim = o.trim || '#f5c242';
  for (const [mx, mh] of [[-75, -185], [10, -230], [92, -165]]) {
    rrect(ctx, mx - 5, mh, 10, -mh, 3); fillStroke(ctx, '#754322', 3.5);
    ctx.beginPath(); ctx.moveTo(mx - 42, mh + 18); ctx.quadraticCurveTo(mx + 22, mh + 65, mx - 38, mh + 108);
    ctx.lineTo(mx + 44, mh + 104); ctx.quadraticCurveTo(mx + 62, mh + 60, mx + 44, mh + 18); ctx.closePath();
    fillStroke(ctx, sail, 3.5);
    if (o.redCross) { line(ctx, mx + 4, mh + 34, mx + 4, mh + 92, 6, '#dc2626'); line(ctx, mx - 20, mh + 62, mx + 28, mh + 62, 6, '#dc2626'); }
  }
  path(ctx, [[-145, -48], [-112, 22], [106, 22], [156, -42], [116, -24], [-115, -24]]);
  fillStroke(ctx, hull, 4.5);
  rrect(ctx, -110, -18, 215, 14, 4); fillStroke(ctx, trim, 2.5);
  if (o.cannons) {
    for (let cx = -65; cx <= 65; cx += 42) {
      circle(ctx, cx, -10, 6); fillStroke(ctx, '#334155', 2);
    }
  }
  if (o.fire) {
    for (let k = 0; k < 4; k++) {
      const fx = -70 + k * 48, fh = 65 + Math.sin(t * 9 + k) * 18;
      path(ctx, [[fx - 18, -32], [fx, -32 - fh], [fx + 18, -32]]);
      fillStroke(ctx, k % 2 ? '#f97316' : '#fbbf24', 2.5);
    }
  }
  ctx.restore();
}

function drawScroll(ctx, cx, cy, w, h, title, lines = [], stamp = '') {
  ctx.save(); ctx.translate(cx, cy);
  rrect(ctx, -w / 2 + 8, -h / 2 + 10, w, h, 16); ctx.fillStyle = 'rgba(30,41,59,0.14)'; ctx.fill();
  rrect(ctx, -w / 2, -h / 2, w, h, 14); fillStroke(ctx, '#fff7df', 5, '#7c5329');
  rrect(ctx, -w / 2 - 14, -h / 2 - 12, w + 28, 28, 12); fillStroke(ctx, '#edd29c', 4, '#7c5329');
  rrect(ctx, -w / 2 - 14, h / 2 - 16, w + 28, 28, 12); fillStroke(ctx, '#edd29c', 4, '#7c5329');
  hText(ctx, title, 0, -h / 2 + 52, 32, '#7c2d12', '#000', 0, 800);
  line(ctx, -w * 0.36, -h / 2 + 78, w * 0.36, -h / 2 + 78, 3, '#b48a5a');
  lines.forEach((ln, idx) => hText(ctx, ln, 0, -h / 2 + 118 + idx * 42, 24, '#332418', '#000', 0, 600));
  if (stamp) {
    circle(ctx, w * 0.24, h * 0.26, 44); fillStroke(ctx, '#dc2626', 4, '#7f1d1d');
    hText(ctx, stamp, w * 0.24, h * 0.26, 18, '#fef08a', '#000', 0, 800);
  }
  ctx.restore();
}

function drawCoins(ctx, cx, cy, cols = 3, rows = 5, scale = 1) {
  ctx.save(); ctx.translate(cx, cy); ctx.scale(scale, scale);
  for (let c = 0; c < cols; c++) {
    const x = (c - (cols - 1) / 2) * 58;
    for (let r = 0; r < rows - (c % 2); r++) {
      const y = -r * 13;
      ellipse(ctx, x, y, 25, 10); fillStroke(ctx, '#f59e0b', 3);
      ellipse(ctx, x, y - 4, 25, 9); fillStroke(ctx, '#fde047', 2.5);
    }
  }
  ctx.restore();
}

function drawWattEngine(ctx, cx, cy, t, s = 1) {
  ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s);
  const ang = Math.sin(t * 4.5) * 0.28;
  const rot = t * 4.5;
  rrect(ctx, -210, 40, 420, 110, 12); fillStroke(ctx, '#a15c45', 5);
  rrect(ctx, -180, -70, 95, 110, 10); fillStroke(ctx, '#cf4b38', 5);
  rrect(ctx, -155, -170, 38, 100, 6); fillStroke(ctx, '#475569', 4);
  const p = (t * 1.4) % 1;
  puff(ctx, -136 - p * 40, -195 - p * 110, 26 + p * 35, t, '#ffffff', 9, 1 - p);
  rrect(ctx, -14, -140, 28, 180, 6); fillStroke(ctx, '#64748b', 4.5);
  ctx.save(); ctx.translate(0, -130); ctx.rotate(ang);
  rrect(ctx, -170, -14, 340, 28, 8); fillStroke(ctx, '#eab308', 4.5);
  circle(ctx, 0, 0, 18); fillStroke(ctx, '#fde047', 4);
  ctx.restore();
  ctx.save(); ctx.translate(150, -20); ctx.rotate(rot);
  circle(ctx, 0, 0, 88); ctx.lineWidth = 14; ctx.strokeStyle = '#475569'; ctx.stroke();
  circle(ctx, 0, 0, 88); ctx.lineWidth = 4; ctx.strokeStyle = INK; ctx.stroke();
  for (let i = 0; i < 6; i++) {
    const a = i * TAU / 6; line(ctx, 0, 0, Math.cos(a) * 82, Math.sin(a) * 82, 7, '#64748b');
  }
  circle(ctx, 0, 0, 18); fillStroke(ctx, '#eab308', 4);
  ctx.restore();
  ctx.restore();
}

function drawSteamTrain(ctx, x, y, t, s = 1) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  const p = (t * 2.2) % 1;
  puff(ctx, -70 - p * 90, -145 - p * 75, 22 + p * 30, t, '#ffffff', 5, 1 - p);
  rrect(ctx, -120, -70, 220, 75, 14); fillStroke(ctx, '#334155', 5);
  rrect(ctx, 35, -135, 85, 70, 8); fillStroke(ctx, '#dc2626', 5);
  rrect(ctx, -92, -130, 32, 60, 4); fillStroke(ctx, '#eab308', 4);
  for (const wx of [-80, -15, 65]) {
    ctx.save(); ctx.translate(wx, 18); ctx.rotate(t * 8);
    circle(ctx, 0, 0, 28); fillStroke(ctx, '#64748b', 4.5);
    line(ctx, -20, 0, 20, 0, 4, '#f1f5f9'); line(ctx, 0, -20, 0, 20, 4, '#f1f5f9');
    ctx.restore();
  }
  ctx.restore();
}

function drawSpinningJenny(ctx, cx, cy, t, s = 1) {
  ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s);
  rrect(ctx, -170, 20, 340, 24, 6); fillStroke(ctx, '#9c6635', 4.5);
  for (const lx of [-140, 140]) { rrect(ctx, lx - 10, 44, 20, 90, 4); fillStroke(ctx, '#7c4f24', 4); }
  for (let i = 0; i < 6; i++) {
    const sx = -105 + i * 38;
    rrect(ctx, sx - 6, -55, 12, 75, 4); fillStroke(ctx, '#fffdf8', 3);
    line(ctx, sx, -55, sx + 30, -110 + Math.sin(t * 7 + i) * 6, 3, '#f59e0b');
  }
  ctx.save(); ctx.translate(115, -45); ctx.rotate(t * 5);
  circle(ctx, 0, 0, 58); ctx.lineWidth = 10; ctx.strokeStyle = '#b4743b'; ctx.stroke();
  for (let k = 0; k < 4; k++) { const a = k * Math.PI / 2; line(ctx, 0, 0, Math.cos(a) * 52, Math.sin(a) * 52, 4, '#7c4f24'); }
  ctx.restore();
  ctx.restore();
}

function drawBalanceScale(ctx, cx, cy, tilt = 0, s = 1, labelL = '', labelR = '') {
  ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s);
  rrect(ctx, -85, 130, 170, 28, 8); fillStroke(ctx, '#d97706', 4.5);
  rrect(ctx, -12, -110, 24, 240, 6); fillStroke(ctx, '#f59e0b', 4.5);
  ctx.save(); ctx.translate(0, -100); ctx.rotate(tilt);
  rrect(ctx, -190, -10, 380, 20, 8); fillStroke(ctx, '#fbbf24', 4.5);
  for (const [side, lbl] of [[-1, labelL], [1, labelR]]) {
    const px = side * 165;
    line(ctx, px, 6, px - 38, 110, 3.5, '#64748b');
    line(ctx, px, 6, px + 38, 110, 3.5, '#64748b');
    path(ctx, [[px - 52, 110], [px + 52, 110], [px + 34, 132], [px - 34, 132]]);
    fillStroke(ctx, '#f59e0b', 4);
    if (lbl) hText(ctx, lbl, px, 92, 22, '#0f172a', '#fffdf8', 5);
  }
  ctx.restore();
  ctx.restore();
}

function drawPieShare(ctx, cx, cy, r, frac, colHighlight, label) {
  ctx.save(); ctx.translate(cx, cy);
  circle(ctx, 6, 8, r); ctx.fillStyle = 'rgba(30,41,59,0.12)'; ctx.fill();
  circle(ctx, 0, 0, r); fillStroke(ctx, '#e2e8f0', 5);
  if (frac > 0) {
    ctx.beginPath(); ctx.moveTo(0, 0);
    ctx.arc(0, 0, r, -Math.PI / 2, -Math.PI / 2 + TAU * clamp(frac));
    ctx.closePath(); fillStroke(ctx, colHighlight, 4.5);
  }
  hText(ctx, label, 0, r + 42, 30, '#0f172a', '#fffdf8', 6, 800);
  ctx.restore();
}

function drawCrownProp(ctx, x, y, s = 1, rot = 0, col = '#fbbf24') {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s);
  path(ctx, [[-56, 25], [-66, -34], [-26, -4], [0, -52], [26, -4], [66, -34], [56, 25]]);
  fillStroke(ctx, col, 4.5);
  circle(ctx, 0, 4, 9); fillStroke(ctx, '#ef4444', 2.5);
  circle(ctx, -34, 8, 7); fillStroke(ctx, '#3b82f6', 2);
  circle(ctx, 34, 8, 7); fillStroke(ctx, '#3b82f6', 2);
  ctx.restore();
}
