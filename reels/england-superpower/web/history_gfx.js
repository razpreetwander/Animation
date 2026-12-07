// ---------- Historical Documentary Vector Art Library (1920x1080 Widescreen) ----------
const GF = UI_FONT;

function hText(ctx, str, x, y, size, fill = '#fff', stroke = INK, sw = 0, weight = 700, align = 'center') {
  ctx.font = `${weight} ${size}px ${GF}`;
  ctx.textAlign = align;
  ctx.textBaseline = 'middle';
  if (sw > 0) { ctx.lineWidth = sw; ctx.strokeStyle = stroke; ctx.lineJoin = 'round'; ctx.strokeText(str, x, y); }
  ctx.fillStyle = fill;
  ctx.fillText(str, x, y);
}

function stageBg(ctx, top, bot, t = 0, mode = 'clean', seed = 7) {
  const g = ctx.createLinearGradient(0, -150, 0, H + 150);
  g.addColorStop(0, top); g.addColorStop(1, bot);
  ctx.fillStyle = g;
  ctx.fillRect(-900, -500, W + 1800, H + 1000);

  if (mode === 'grid') {
    ctx.strokeStyle = 'rgba(255,255,255,0.045)'; ctx.lineWidth = 2;
    for (let x = -400; x <= W + 400; x += 120) { ctx.beginPath(); ctx.moveTo(x, -200); ctx.lineTo(x, H + 200); ctx.stroke(); }
    for (let y = -200; y <= H + 200; y += 120) { ctx.beginPath(); ctx.moveTo(-400, y); ctx.lineTo(W + 400, y); ctx.stroke(); }
  } else if (mode === 'rays') {
    ctx.save(); ctx.translate(W / 2, H * 0.44); ctx.rotate(t * 0.04);
    ctx.fillStyle = 'rgba(255,225,130,0.05)';
    for (let i = 0; i < 14; i++) {
      const a0 = (i / 14) * TAU, a1 = a0 + 0.16;
      ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.cos(a0) * 2000, Math.sin(a0) * 2000); ctx.lineTo(Math.cos(a1) * 2000, Math.sin(a1) * 2000); ctx.closePath(); ctx.fill();
    }
    ctx.restore();
  } else if (mode === 'stars') {
    const R = rng(seed);
    ctx.save();
    for (let i = 0; i < 48; i++) {
      const x = R() * W, y = R() * H * 0.72, r = 1.5 + R() * 2.8;
      ctx.globalAlpha = 0.35 + 0.65 * Math.abs(Math.sin(t * (1.2 + R() * 1.5) + i));
      circle(ctx, x, y, r); ctx.fillStyle = i % 4 === 0 ? '#ffd87a' : '#fff'; ctx.fill();
    }
    ctx.restore();
  } else if (mode === 'rain') {
    const R = rng(seed);
    ctx.strokeStyle = 'rgba(180,220,255,0.28)'; ctx.lineWidth = 2.5;
    for (let i = 0; i < 42; i++) {
      const x = (R() * W + t * 180) % W, y = (R() * H + t * 920) % H;
      ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - 14, y + 36); ctx.stroke();
    }
  } else if (mode === 'embers') {
    const R = rng(seed);
    ctx.save();
    for (let i = 0; i < 32; i++) {
      const x = (R() * W + Math.sin(t * 1.4 + i) * 35) % W;
      const y = H - ((R() * H + t * (95 + R() * 80)) % H);
      ctx.globalAlpha = 0.4 + 0.5 * Math.sin(t * 3 + i);
      circle(ctx, x, y, 2.5 + R() * 3.5); ctx.fillStyle = i % 2 ? '#ff7d2e' : '#ffd24d'; ctx.fill();
    }
    ctx.restore();
  } else if (mode === 'smoke') {
    const R = rng(seed);
    ctx.save();
    for (let i = 0; i < 14; i++) {
      const x = (R() * W + t * (28 + R() * 20)) % (W + 300) - 150;
      const y = 120 + R() * 500;
      ctx.globalAlpha = 0.08;
      circle(ctx, x, y, 70 + R() * 80); ctx.fillStyle = '#0d0e12'; ctx.fill();
    }
    ctx.restore();
  }
}

function eraBanner(ctx, yearStr, titleStr, col = '#ffd24d', lt = 0.5) {
  const k = clamp(lt / 0.25);
  const dx = lerp(-240, 0, easeOut(k));
  ctx.save();
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.translate(68 + dx, 62);
  ctx.globalAlpha = clamp(lt / 0.14);
  ctx.font = `700 26px ${GF}`;
  const tw = Math.max(260, ctx.measureText(titleStr).width + (yearStr ? 175 : 64));
  rrect(ctx, 0, 0, tw, 56, 12);
  ctx.fillStyle = 'rgba(12, 16, 28, 0.84)'; ctx.fill();
  ctx.lineWidth = 2.5; ctx.strokeStyle = col; ctx.stroke();
  if (yearStr) {
    rrect(ctx, 8, 8, 128, 40, 8); ctx.fillStyle = col; ctx.fill();
    hText(ctx, yearStr, 72, 29, 24, '#131622', '#000', 0, 800);
    hText(ctx, titleStr, 152, 29, 25, '#f8fafc', '#000', 0, 700, 'left');
  } else {
    hText(ctx, titleStr, 26, 29, 25, '#f8fafc', '#000', 0, 700, 'left');
  }
  ctx.restore();
}

function drawWaves(ctx, yBase, t, colA = '#1a5a8a', colB = '#0e3658', rough = 1) {
  const g = ctx.createLinearGradient(0, yBase, 0, H + 300);
  g.addColorStop(0, colA); g.addColorStop(1, colB);
  ctx.beginPath(); ctx.moveTo(-700, H + 400); ctx.lineTo(-700, yBase);
  for (let x = -700; x <= W + 700; x += 65) {
    const wy = yBase + Math.sin(x * 0.012 + t * 2.4) * 14 * rough + Math.cos(x * 0.025 - t * 1.7) * 7 * rough;
    ctx.lineTo(x, wy);
  }
  ctx.lineTo(W + 700, H + 400); ctx.closePath();
  ctx.fillStyle = g; ctx.fill();
  ctx.lineWidth = 4; ctx.strokeStyle = 'rgba(215,244,255,0.55)'; ctx.stroke();
}

function drawBritainSil(ctx, cx, cy, scale = 1, fill = '#d84038', glowCol = null) {
  ctx.save(); ctx.translate(cx, cy); ctx.scale(scale, scale);
  if (glowCol) { ctx.shadowColor = glowCol; ctx.shadowBlur = 32; }
  // Great Britain stylized polygon
  path(ctx, [
    [-22, -165], [14, -158], [32, -135], [18, -112], [28, -92],
    [12, -70], [34, -48], [26, -24], [52, 8], [62, 42],
    [76, 68], [58, 92], [70, 114], [48, 128], [14, 126],
    [-24, 134], [-68, 152], [-76, 140], [-36, 114], [-42, 92],
    [-22, 74], [-48, 56], [-44, 24], [-24, 12], [-34, -20],
    [-52, -48], [-38, -86], [-56, -120], [-34, -148]
  ]);
  fillStroke(ctx, fill, 4.5, INK);
  // Ireland nearby
  path(ctx, [
    [-92, -32], [-66, -34], [-62, 6], [-72, 42], [-102, 52], [-114, 24], [-108, -14]
  ]);
  fillStroke(ctx, fill, 4, INK);
  ctx.restore();
}

function drawIndiaMap(ctx, cx, cy, scale = 1, fill = '#e59a3c', bengalHighlight = false) {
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
    fillStroke(ctx, '#ffd24d', 3.5, '#b82520');
  }
  ctx.restore();
}

function drawWorldContinents(ctx, cx, cy, scale = 1, baseCol = '#3b4a5e', ukCol = '#e03e36', redRegions = 0) {
  ctx.save(); ctx.translate(cx, cy); ctx.scale(scale, scale);
  // Ocean rounded plate
  rrect(ctx, -430, -220, 860, 440, 26);
  fillStroke(ctx, '#132a42', 5, '#46698c');
  // North America
  path(ctx, [[-380, -140], [-230, -165], [-160, -110], [-190, -35], [-240, 12], [-270, 32], [-310, 8], [-350, -65]]);
  fillStroke(ctx, redRegions >= 1 ? ukCol : baseCol, 3);
  // South America
  path(ctx, [[-245, 42], [-175, 58], [-160, 125], [-200, 195], [-228, 175], [-252, 95]]);
  fillStroke(ctx, baseCol, 3);
  // Europe + UK
  path(ctx, [[-95, -140], [20, -155], [40, -68], [-85, -52]]);
  fillStroke(ctx, baseCol, 3);
  // Britain dot
  circle(ctx, -96, -98, 16); fillStroke(ctx, ukCol, 3);
  // Africa
  path(ctx, [[-95, -38], [28, -32], [58, 22], [18, 152], [-22, 148], [-54, 62], [-96, 18]]);
  fillStroke(ctx, redRegions >= 2 ? '#b8322a' : baseCol, 3);
  // Asia + Russia
  path(ctx, [[32, -152], [350, -148], [370, -52], [270, -18], [190, 22], [105, -24], [38, -42]]);
  fillStroke(ctx, baseCol, 3);
  // India highlighted if empire active
  path(ctx, [[122, -26], [174, -22], [156, 62], [134, 58], [114, 14]]);
  fillStroke(ctx, redRegions >= 1 ? ukCol : baseCol, 3);
  // Australia
  path(ctx, [[245, 86], [345, 78], [355, 148], [260, 156], [236, 124]]);
  fillStroke(ctx, redRegions >= 2 ? ukCol : baseCol, 3);
  ctx.restore();
}

function drawUnionJack(ctx, x, y, w, h) {
  ctx.save(); ctx.translate(x, y);
  rrect(ctx, 0, 0, w, h, 6); fillStroke(ctx, '#0e2d74', 3.5);
  ctx.save(); rrect(ctx, 0, 0, w, h, 6); ctx.clip();
  ctx.strokeStyle = '#fff'; ctx.lineWidth = h * 0.19;
  ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(w, h); ctx.moveTo(w, 0); ctx.lineTo(0, h); ctx.stroke();
  ctx.strokeStyle = '#cf1b2b'; ctx.lineWidth = h * 0.085;
  ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(w, h); ctx.moveTo(w, 0); ctx.lineTo(0, h); ctx.stroke();
  ctx.fillStyle = '#fff';
  ctx.fillRect(0, h * 0.36, w, h * 0.28); ctx.fillRect(w * 0.41, 0, w * 0.18, h);
  ctx.fillStyle = '#cf1b2b';
  ctx.fillRect(0, h * 0.41, w, h * 0.18); ctx.fillRect(w * 0.44, 0, w * 0.12, h);
  ctx.restore();
  rrect(ctx, 0, 0, w, h, 6); ctx.lineWidth = 3.5; ctx.strokeStyle = INK; ctx.stroke();
  ctx.restore();
}

function drawActor(ctx, o) {
  const role = o.role || 'citizen';
  const map = {
    king: { cols: ['#9b1c2c', '#d8a634'], vest: '#4d0e17', hat: 'none', badge: 'crown' },
    queen: { cols: ['#b01c2e', '#f2cf66'], vest: '#701020', hat: 'none', badge: 'queenCrown' },
    pope: { cols: ['#f6f2ea', '#d6b24c'], vest: '#9a1d24', hat: 'none', badge: 'mitre' },
    viking: { cols: ['#5a4636', '#7b6350'], vest: '#3a2c22', hat: 'none', badge: 'viking' },
    roman: { cols: ['#b82924', '#c9a243'], vest: '#7a1916', hat: 'none', badge: 'roman' },
    knight: { cols: ['#627084', '#485263'], vest: '#2a3342', hat: 'none', badge: 'knight' },
    admiral: { cols: ['#182d57', '#d8b44c'], vest: '#f6f2ea', hat: 'captain', badge: 'none' },
    napoleon: { cols: ['#1c284a', '#e6e2d6'], vest: '#ffffff', hat: 'captain', badge: 'none' },
    redcoat: { cols: ['#cf2528', '#f6f2ea'], vest: '#f6f2ea', hat: 'captain', badge: 'none' },
    merchant: { cols: ['#2f6848', '#d8a64a'], vest: '#1b3d2b', hat: 'none', badge: 'tophat' },
    judge: { cols: ['#1f222c', '#2a2e3a'], vest: '#f6f2ea', hat: 'none', badge: 'wig' },
    peasant: { cols: ['#7a5c3d', '#5c442c'], vest: '#4a3622', hat: 'none', badge: 'cap' },
    worker: { cols: ['#4b525c', '#343a42'], vest: '#262b31', hat: 'none', badge: 'cap' },
    indianKing: { cols: ['#d4882a', '#ffd24d'], vest: '#8c2824', hat: 'none', badge: 'turban' },
    gandhi: { cols: ['#f6f2ea', '#e8e2d4'], vest: '#dcd6c6', hat: 'none', badge: 'glasses' },
    pirate: { cols: ['#b83028', '#2c2230'], vest: '#3b241c', hat: 'bandana', badge: 'none' },
  };
  const cfg = map[role] || { cols: PAL.blue, hat: 'none', badge: 'none' };
  const opts = Object.assign({ cols: cfg.cols, vest: cfg.vest, hat: cfg.hat }, o);
  drawStick(ctx, opts);

  // Draw historical headgear/details relative to character head center (hx=0, hy=-0.765 * s)
  const s = o.s || 400, flip = o.flip || 1;
  ctx.save();
  ctx.translate(o.x, o.y);
  ctx.scale(s * flip, s * (o.squash || 1));
  ctx.rotate(o.lean || 0);
  ctx.translate(0, (o.bob || 0) - 0.765);
  ctx.rotate(o.headTilt || 0);
  const b = o.badge || cfg.badge;
  if (b === 'crown' || b === 'queenCrown') {
    const gc = b === 'queenCrown' ? '#ffe066' : '#f2c230';
    path(ctx, [[-0.14, -0.13], [-0.16, -0.29], [-0.07, -0.2], [0, -0.32], [0.07, -0.2], [0.16, -0.29], [0.14, -0.13]]);
    fillStroke(ctx, gc, 0.015);
    circle(ctx, 0, -0.19, 0.022); fillStroke(ctx, '#cf2428', 0.008);
    if (b === 'queenCrown') {
      ctx.beginPath(); ctx.arc(0, 0.24, 0.16, Math.PI * 0.1, Math.PI * 0.9);
      ctx.lineWidth = 0.045; ctx.strokeStyle = '#f8f5ec'; ctx.stroke();
    }
  } else if (b === 'mitre') {
    path(ctx, [[-0.13, -0.14], [-0.09, -0.34], [0, -0.4], [0.09, -0.34], [0.13, -0.14]]);
    fillStroke(ctx, '#f8f5ec', 0.015);
    line(ctx, 0, -0.33, 0, -0.18, 0.016, '#d4a22a');
    line(ctx, -0.05, -0.26, 0.05, -0.26, 0.016, '#d4a22a');
  } else if (b === 'viking') {
    ctx.beginPath(); ctx.arc(0, -0.04, 0.195, Math.PI, 0); fillStroke(ctx, '#8b96a6', 0.015);
    path(ctx, [[-0.18, -0.08], [-0.28, -0.26], [-0.14, -0.16]]); fillStroke(ctx, '#f4ebd8', 0.014);
    path(ctx, [[0.18, -0.08], [0.28, -0.26], [0.14, -0.16]]); fillStroke(ctx, '#f4ebd8', 0.014);
  } else if (b === 'roman') {
    ctx.beginPath(); ctx.arc(0, -0.04, 0.195, Math.PI, 0); fillStroke(ctx, '#c9a243', 0.015);
    ctx.beginPath(); ctx.arc(0, -0.16, 0.15, Math.PI, 0); fillStroke(ctx, '#c82828', 0.014);
  } else if (b === 'knight') {
    ctx.beginPath(); ctx.arc(0, -0.04, 0.195, Math.PI, 0); fillStroke(ctx, '#92a0b0', 0.015);
    line(ctx, -0.14, -0.04, 0.14, -0.04, 0.018);
  } else if (b === 'tophat') {
    rrect(ctx, -0.22, -0.16, 0.44, 0.04, 0.015); fillStroke(ctx, '#1b1d26', 0.014);
    rrect(ctx, -0.14, -0.36, 0.28, 0.21, 0.02); fillStroke(ctx, '#222634', 0.014);
    ctx.fillStyle = '#c83434'; ctx.fillRect(-0.14, -0.2, 0.28, 0.035);
  } else if (b === 'wig') {
    circle(ctx, -0.16, -0.02, 0.08); circle(ctx, 0.16, -0.02, 0.08);
    circle(ctx, -0.17, 0.09, 0.07); circle(ctx, 0.17, 0.09, 0.07);
    ctx.fillStyle = '#edeae0'; ctx.fill(); ctx.lineWidth = 0.012; ctx.strokeStyle = INK; ctx.stroke();
  } else if (b === 'turban') {
    ellipse(ctx, 0, -0.14, 0.22, 0.11, -0.08); fillStroke(ctx, '#e29e2a', 0.015);
    circle(ctx, 0.02, -0.22, 0.04); fillStroke(ctx, '#cf2828', 0.012);
  } else if (b === 'glasses') {
    circle(ctx, -0.072, -0.005, 0.055); ctx.lineWidth = 0.012; ctx.strokeStyle = '#333'; ctx.stroke();
    circle(ctx, 0.072, -0.005, 0.055); ctx.stroke();
    line(ctx, -0.017, -0.005, 0.017, -0.005, 0.01, '#333');
  } else if (b === 'cap') {
    ctx.beginPath(); ctx.arc(0, -0.06, 0.19, Math.PI, 0); fillStroke(ctx, '#6d5b4a', 0.014);
    rrect(ctx, -0.05, -0.1, 0.26, 0.04, 0.02); fillStroke(ctx, '#4f4034', 0.012);
  }
  ctx.restore();
}

function drawShipW(ctx, x, y, s, t, o = {}) {
  ctx.save();
  ctx.translate(x, y + (o.sink || 0) * 180 + Math.sin(t * 2.1 + (o.ph || 0)) * 8 * s);
  ctx.rotate((o.tilt || 0) + Math.sin(t * 1.4 + (o.ph || 0)) * 0.03);
  ctx.scale(s * (o.flip || 1), s);
  const hull = o.hull || '#6f361e', sail = o.sail || '#f4ead2', trim = o.trim || '#dfb046';
  for (const [mx, mh] of [[-75, -185], [10, -230], [92, -165]]) {
    rrect(ctx, mx - 5, mh, 10, -mh, 3); fillStroke(ctx, '#5c331a', 3.5);
    ctx.beginPath(); ctx.moveTo(mx - 42, mh + 18); ctx.quadraticCurveTo(mx + 22, mh + 65, mx - 38, mh + 108);
    ctx.lineTo(mx + 44, mh + 104); ctx.quadraticCurveTo(mx + 62, mh + 60, mx + 44, mh + 18); ctx.closePath();
    fillStroke(ctx, sail, 3.5);
    if (o.redCross) { line(ctx, mx + 4, mh + 34, mx + 4, mh + 92, 6, '#c82424'); line(ctx, mx - 20, mh + 62, mx + 28, mh + 62, 6, '#c82424'); }
  }
  path(ctx, [[-145, -48], [-112, 22], [106, 22], [156, -42], [116, -24], [-115, -24]]);
  fillStroke(ctx, hull, 4.5);
  rrect(ctx, -110, -18, 215, 14, 4); fillStroke(ctx, trim, 2.5);
  if (o.cannons) {
    for (let cx = -65; cx <= 65; cx += 42) {
      circle(ctx, cx, -10, 6); fillStroke(ctx, '#1e222a', 2);
    }
  }
  if (o.fire) {
    for (let k = 0; k < 4; k++) {
      const fx = -70 + k * 48, fh = 65 + Math.sin(t * 9 + k) * 18;
      path(ctx, [[fx - 18, -32], [fx, -32 - fh], [fx + 18, -32]]);
      fillStroke(ctx, k % 2 ? '#ff6a1f' : '#ffbf32', 2.5);
    }
  }
  ctx.restore();
}

function drawScroll(ctx, cx, cy, w, h, title, lines = [], stamp = '') {
  ctx.save(); ctx.translate(cx, cy);
  rrect(ctx, -w / 2, -h / 2, w, h, 14); fillStroke(ctx, '#f2dfb3', 5, '#593c1e');
  rrect(ctx, -w / 2 - 14, -h / 2 - 12, w + 28, 28, 12); fillStroke(ctx, '#dfc085', 4, '#593c1e');
  rrect(ctx, -w / 2 - 14, h / 2 - 16, w + 28, 28, 12); fillStroke(ctx, '#dfc085', 4, '#593c1e');
  hText(ctx, title, 0, -h / 2 + 52, 32, '#4a1c14', '#000', 0, 800);
  line(ctx, -w * 0.36, -h / 2 + 78, w * 0.36, -h / 2 + 78, 3, '#8b6336');
  lines.forEach((ln, idx) => hText(ctx, ln, 0, -h / 2 + 118 + idx * 42, 24, '#362618', '#000', 0, 600));
  if (stamp) {
    circle(ctx, w * 0.24, h * 0.26, 44); fillStroke(ctx, '#c82828', 4, '#6e1111');
    hText(ctx, stamp, w * 0.24, h * 0.26, 18, '#ffd24d', '#000', 0, 800);
  }
  ctx.restore();
}

function drawCoins(ctx, cx, cy, cols = 3, rows = 5, scale = 1) {
  ctx.save(); ctx.translate(cx, cy); ctx.scale(scale, scale);
  for (let c = 0; c < cols; c++) {
    const x = (c - (cols - 1) / 2) * 58;
    for (let r = 0; r < rows - (c % 2); r++) {
      const y = -r * 13;
      ellipse(ctx, x, y, 25, 10); fillStroke(ctx, '#e8b42c', 3);
      ellipse(ctx, x, y - 4, 25, 9); fillStroke(ctx, '#ffd84d', 2.5);
    }
  }
  ctx.restore();
}

function drawWattEngine(ctx, cx, cy, t, s = 1) {
  ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s);
  const ang = Math.sin(t * 4.5) * 0.28;
  const rot = t * 4.5;
  // base brick boiler
  rrect(ctx, -210, 40, 420, 110, 12); fillStroke(ctx, '#4b3832', 5);
  rrect(ctx, -180, -70, 95, 110, 10); fillStroke(ctx, '#8c3b2b', 5);
  // chimney + steam puff
  rrect(ctx, -155, -170, 38, 100, 6); fillStroke(ctx, '#262b34', 4);
  const p = (t * 1.4) % 1;
  puff(ctx, -136 - p * 40, -195 - p * 110, 26 + p * 35, t, '#eef4f8', 9, 1 - p);
  // beam pivot
  rrect(ctx, -14, -140, 28, 180, 6); fillStroke(ctx, '#3a4250', 4.5);
  ctx.save(); ctx.translate(0, -130); ctx.rotate(ang);
  rrect(ctx, -170, -14, 340, 28, 8); fillStroke(ctx, '#c89b3c', 4.5);
  circle(ctx, 0, 0, 18); fillStroke(ctx, '#e6be53', 4);
  ctx.restore();
  // flywheel
  ctx.save(); ctx.translate(150, -20); ctx.rotate(rot);
  circle(ctx, 0, 0, 88); ctx.lineWidth = 14; ctx.strokeStyle = '#363d4a'; ctx.stroke();
  circle(ctx, 0, 0, 88); ctx.lineWidth = 4; ctx.strokeStyle = INK; ctx.stroke();
  for (let i = 0; i < 6; i++) {
    const a = i * TAU / 6; line(ctx, 0, 0, Math.cos(a) * 82, Math.sin(a) * 82, 7, '#4c5666');
  }
  circle(ctx, 0, 0, 18); fillStroke(ctx, '#d4a238', 4);
  ctx.restore();
  ctx.restore();
}

function drawSteamTrain(ctx, x, y, t, s = 1) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  const p = (t * 2.2) % 1;
  puff(ctx, -70 - p * 90, -145 - p * 75, 22 + p * 30, t, '#edf2f7', 5, 1 - p);
  rrect(ctx, -120, -70, 220, 75, 14); fillStroke(ctx, '#2b323d', 5);
  rrect(ctx, 35, -135, 85, 70, 8); fillStroke(ctx, '#9e2a24', 5);
  rrect(ctx, -92, -130, 32, 60, 4); fillStroke(ctx, '#d4a238', 4);
  for (const wx of [-80, -15, 65]) {
    ctx.save(); ctx.translate(wx, 18); ctx.rotate(t * 8);
    circle(ctx, 0, 0, 28); fillStroke(ctx, '#586270', 4.5);
    line(ctx, -20, 0, 20, 0, 4, '#cbd5e1'); line(ctx, 0, -20, 0, 20, 4, '#cbd5e1');
    ctx.restore();
  }
  ctx.restore();
}

function drawSpinningJenny(ctx, cx, cy, t, s = 1) {
  ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s);
  rrect(ctx, -170, 20, 340, 24, 6); fillStroke(ctx, '#7b4f2b', 4.5);
  for (const lx of [-140, 140]) { rrect(ctx, lx - 10, 44, 20, 90, 4); fillStroke(ctx, '#633e1f', 4); }
  for (let i = 0; i < 6; i++) {
    const sx = -105 + i * 38;
    rrect(ctx, sx - 6, -55, 12, 75, 4); fillStroke(ctx, '#f2e8cf', 3);
    line(ctx, sx, -55, sx + 30, -110 + Math.sin(t * 7 + i) * 6, 2.5, '#ffd84d');
  }
  ctx.save(); ctx.translate(115, -45); ctx.rotate(t * 5);
  circle(ctx, 0, 0, 58); ctx.lineWidth = 10; ctx.strokeStyle = '#9c6635'; ctx.stroke();
  for (let k = 0; k < 4; k++) { const a = k * Math.PI / 2; line(ctx, 0, 0, Math.cos(a) * 52, Math.sin(a) * 52, 4, '#633e1f'); }
  ctx.restore();
  ctx.restore();
}

function drawBalanceScale(ctx, cx, cy, tilt = 0, s = 1, labelL = '', labelR = '') {
  ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s);
  rrect(ctx, -85, 130, 170, 28, 8); fillStroke(ctx, '#b8862d', 4.5);
  rrect(ctx, -12, -110, 24, 240, 6); fillStroke(ctx, '#d4a238', 4.5);
  ctx.save(); ctx.translate(0, -100); ctx.rotate(tilt);
  rrect(ctx, -190, -10, 380, 20, 8); fillStroke(ctx, '#f0c44d', 4.5);
  for (const [side, lbl] of [[-1, labelL], [1, labelR]]) {
    const px = side * 165;
    line(ctx, px, 6, px - 38, 110, 3, '#cbd5e1');
    line(ctx, px, 6, px + 38, 110, 3, '#cbd5e1');
    path(ctx, [[px - 52, 110], [px + 52, 110], [px + 34, 132], [px - 34, 132]]);
    fillStroke(ctx, '#e2b43c', 4);
    if (lbl) hText(ctx, lbl, px, 94, 22, '#fff', INK, 5);
  }
  ctx.restore();
  ctx.restore();
}

function drawPieShare(ctx, cx, cy, r, frac, colHighlight, label) {
  ctx.save(); ctx.translate(cx, cy);
  circle(ctx, 0, 0, r); fillStroke(ctx, '#253147', 5);
  if (frac > 0) {
    ctx.beginPath(); ctx.moveTo(0, 0);
    ctx.arc(0, 0, r, -Math.PI / 2, -Math.PI / 2 + TAU * clamp(frac));
    ctx.closePath(); fillStroke(ctx, colHighlight, 4.5);
  }
  hText(ctx, label, 0, r + 42, 30, '#fff', INK, 6, 800);
  ctx.restore();
}

function drawCrownProp(ctx, x, y, s = 1, rot = 0, col = '#f4c430') {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s);
  path(ctx, [[-56, 25], [-66, -34], [-26, -4], [0, -52], [26, -4], [66, -34], [56, 25]]);
  fillStroke(ctx, col, 4.5);
  circle(ctx, 0, 4, 9); fillStroke(ctx, '#cf2528', 2.5);
  circle(ctx, -34, 8, 7); fillStroke(ctx, '#2563eb', 2);
  circle(ctx, 34, 8, 7); fillStroke(ctx, '#2563eb', 2);
  ctx.restore();
}
