// ---------- AREA 51: 2.5D-3D Depth Studio Art + Embedded Archival Display Engine ----------
const GF = UI_FONT;

// Preload ALL 47 curated archival assets before Chromium begins capturing any frame!
const ASSET_FILES = [
  'groom_map', 'moon_apollo', 'stealth_hangar', 'autopsy_b47', 'fence_warn',
  'desert_saucer', 'roswell_lights', 'storm_crowd', 'camo_cam', 'blue_book',
  'u2_blue', 'phoenix_news', 'storm_alien', 'kenneth_news', 'u2_clouds',
  'gazette_1952', 'roswell_july9', 'brazel_ranch', 'roswell_july8', 'f117_night',
  'underground_cutaway', 'elem_115', 'lazar_knapp', 'lazar_1989', 'lazar_lab',
  's4_hangar_green', 'lab_exam', 'night_uap', 'hangar_41', 'cryo_tank',
  'uap_beam', 'hangar_blueprint', 'bio_tube', 'desert_glow_ufo', 'f117_sky',
  'multi_pods', 'have_blue_wood', 'a12_pylon', 'a12_front_bw', 'sr71_top',
  'u2_shadow', 'u2_pair', 'u2_silver', 'u2_55741', 'coldwar_comp',
  'paradise_ranch', 'a12_ramp',
];
const ASSETS = {};
window.ASSETS_READY = Promise.all(ASSET_FILES.map(key => new Promise(resolve => {
  const im = new Image();
  im.onload = () => {
    if (im.decode) im.decode().catch(() => {}).finally(resolve);
    else resolve();
  };
  im.onerror = () => resolve();
  im.src = `assets/${key}.jpg`;
  ASSETS[key] = im;
})));

function tText(ctx, str, x, y, size, fill = '#0f172a', stroke = '#ffffff', sw = 0, weight = 700, align = 'center') {
  ctx.font = `${weight} ${size}px ${GF}`;
  ctx.textAlign = align;
  ctx.textBaseline = 'middle';
  if (sw > 0) {
    ctx.lineWidth = sw; ctx.strokeStyle = stroke; ctx.lineJoin = 'round';
    ctx.strokeText(str, x, y);
  }
  ctx.fillStyle = fill;
  ctx.fillText(str, x, y);
}

// 3D Extruded Cabinet Box with Shadow & Lit Bevel
function box3D(ctx, x, y, w, h, dx = 18, dy = -12, cFront = '#f8fafc', cTop = '#ffffff', cSide = '#cbd5e1', lw = 3.5) {
  ctx.save();
  // Soft floor drop shadow
  ctx.fillStyle = 'rgba(15, 23, 42, 0.14)';
  ctx.beginPath();
  ctx.moveTo(x + 8, y + h); ctx.lineTo(x + w + dx + 14, y + h);
  ctx.lineTo(x + w + dx + 24, y + h - dy * 0.7); ctx.lineTo(x + dx + 8, y + h - dy * 0.7);
  ctx.closePath(); ctx.fill();

  // Top face
  ctx.beginPath();
  ctx.moveTo(x, y); ctx.lineTo(x + dx, y + dy); ctx.lineTo(x + w + dx, y + dy); ctx.lineTo(x + w, y);
  ctx.closePath(); fillStroke(ctx, cTop, lw, '#1e293b');
  // Right 3D thickness face
  ctx.beginPath();
  ctx.moveTo(x + w, y); ctx.lineTo(x + w + dx, y + dy); ctx.lineTo(x + w + dx, y + h + dy); ctx.lineTo(x + w, y + h);
  ctx.closePath(); fillStroke(ctx, cSide, lw, '#1e293b');
  // Front face
  ctx.beginPath(); ctx.rect(x, y, w, h);
  fillStroke(ctx, cFront, lw, '#1e293b');
  ctx.restore();
}

// 3D Glowing Cylinder / Cryo Tube / Pillar
function cyl3D(ctx, cx, cy, rx, ry, h, bodyCol = '#38bdf8', topCol = '#bae6fd', t = 0, glow = true) {
  ctx.save();
  ellipse(ctx, cx + 10, cy + 8, rx * 1.15, ry * 1.2, 0);
  ctx.fillStyle = 'rgba(15,23,42,0.18)'; ctx.fill();

  // Bottom metal ring base
  ellipse(ctx, cx, cy, rx * 1.08, ry * 1.12, 0);
  fillStroke(ctx, '#475569', 3.5, '#0f172a');

  // Vertical glass/metal column
  const g = ctx.createLinearGradient(cx - rx, 0, cx + rx, 0);
  g.addColorStop(0, bodyCol); g.addColorStop(0.32, '#e0f2fe'); g.addColorStop(0.75, bodyCol); g.addColorStop(1, '#1e293b');
  ctx.beginPath();
  ctx.moveTo(cx - rx, cy); ctx.lineTo(cx - rx, cy - h);
  ctx.ellipse(cx, cy - h, rx, ry, 0, Math.PI, 0, false);
  ctx.lineTo(cx + rx, cy);
  ctx.ellipse(cx, cy, rx, ry, 0, 0, Math.PI, false);
  ctx.closePath();
  ctx.fillStyle = g;
  if (glow) ctx.globalAlpha = 0.85;
  ctx.fill();
  ctx.globalAlpha = 1;
  ctx.lineWidth = 3.5; ctx.strokeStyle = '#0f172a'; ctx.stroke();

  if (glow) {
    ctx.save();
    ctx.beginPath(); ctx.rect(cx - rx + 4, cy - h + 6, rx * 2 - 8, h - 12); ctx.clip();
    for (let i = 0; i < 9; i++) {
      const bx = cx - rx * 0.65 + ((i * 37) % (rx * 1.3));
      const by = cy - ((t * (38 + (i % 4) * 14) + i * 55) % (h - 20));
      circle(ctx, bx + Math.sin(t * 3 + i) * 6, by, 4 + (i % 3) * 3);
      ctx.fillStyle = 'rgba(255,255,255,0.65)'; ctx.fill();
    }
    // Specular glass streak
    ctx.fillStyle = 'rgba(255,255,255,0.34)';
    ctx.fillRect(cx - rx * 0.68, cy - h, rx * 0.24, h);
    ctx.restore();
  }

  // Top metallic cap
  ellipse(ctx, cx, cy - h, rx * 1.06, ry * 1.08, 0);
  fillStroke(ctx, topCol, 3.5, '#0f172a');
  ctx.restore();
}

function drawPastelCloud(ctx, x, y, s, alpha = 0.8) {
  ctx.save(); ctx.globalAlpha = alpha;
  const bumps = [[-1.05, .14, .44], [-.5, -.2, .62], [.12, -.35, .72], [.74, -.08, .54], [1.18, .18, .38]];
  ctx.beginPath();
  bumps.forEach(([bx, by, br]) => {
    ctx.moveTo(x + (bx + br) * s, y + by * s);
    ctx.arc(x + bx * s, y + by * s, br * s, 0, TAU);
  });
  ctx.rect(x - 1.2 * s, y + 0.04 * s, 2.4 * s, 0.36 * s);
  ctx.fillStyle = '#ffffff'; ctx.fill();
  ctx.lineWidth = Math.max(2, s * 0.04); ctx.strokeStyle = 'rgba(100,145,190,0.28)'; ctx.stroke();
  ctx.restore();
}

// Rich 2.5D-3D Parallax Environment Backdrop (Light Pastel Documentary Aesthetic!)
function stage25D(ctx, theme = 'desert', t = 0, opts = {}) {
  const camX = opts.camX || Math.sin(t * 0.25) * 35;
  const horizon = opts.horizon || 690;

  const PALETTES = {
    desert: {
      skyTop: '#bae6fd', skyBot: '#fef3c7',
      ridgeFar: '#d8b4a0', ridgeMid: '#d9916b', groundTop: '#f5deb3', groundBot: '#e8c48e',
      gridCol: 'rgba(146, 64, 14, 0.14)',
    },
    hangar: {
      skyTop: '#d8effa', skyBot: '#f1f5f9',
      ridgeFar: '#cbd5e1', ridgeMid: '#94a3b8', groundTop: '#e2e8f0', groundBot: '#cbd5e1',
      gridCol: 'rgba(30, 41, 59, 0.12)',
    },
    lab: {
      skyTop: '#dbeafe', skyBot: '#eff6ff',
      ridgeFar: '#bfdbfe', ridgeMid: '#93c5fd', groundTop: '#e0f2fe', groundBot: '#bae6fd',
      gridCol: 'rgba(3, 105, 161, 0.11)',
    },
    twilight: {
      skyTop: '#a5b4fc', skyBot: '#fce7f3',
      ridgeFar: '#818cf8', ridgeMid: '#6366f1', groundTop: '#ddd6fe', groundBot: '#c4b5fd',
      gridCol: 'rgba(67, 56, 202, 0.14)',
    },
    briefing: {
      skyTop: '#fef9e7', skyBot: '#f3e5cc',
      ridgeFar: '#e5d1b0', ridgeMid: '#cbb086', groundTop: '#ebd5b3', groundBot: '#d9bc8c',
      gridCol: 'rgba(120, 53, 15, 0.10)',
    },
    viral: {
      skyTop: '#d1fae5', skyBot: '#fce7f3',
      ridgeFar: '#99f6e4', ridgeMid: '#f9a8d4', groundTop: '#e0f2fe', groundBot: '#dcfce7',
      gridCol: 'rgba(15, 23, 42, 0.08)',
    },
  };
  const C = PALETTES[theme] || PALETTES.desert;

  // 1. Sky gradient covering full overscan
  const sg = ctx.createLinearGradient(0, -160, 0, horizon + 60);
  sg.addColorStop(0, C.skyTop); sg.addColorStop(1, C.skyBot);
  ctx.fillStyle = sg; ctx.fillRect(-500, -300, W + 1000, H + 600);

  // Soft pastel clouds / volumetric sunbeams / stars
  if (theme === 'desert' || theme === 'hangar' || theme === 'viral') {
    for (let i = 0; i < 4; i++) {
      const cx = ((i * 580 + t * (16 + i * 5) - camX * 0.12) % 2400) - 240;
      const cy = 115 + i * 58 + Math.sin(t * 0.7 + i) * 5;
      drawPastelCloud(ctx, cx, cy, 58 + (i % 2) * 22, 0.72);
    }
  }
  if (theme === 'twilight') {
    const R = rng(51);
    for (let i = 0; i < 28; i++) {
      const x = R() * W, y = R() * (horizon - 80);
      sparkle(ctx, x, y, 7 + 6 * Math.abs(Math.sin(t * 2.2 + i)), 0.65);
    }
  }

  // Diagonal volumetric sunbeams / skylight shafts
  ctx.save();
  ctx.globalAlpha = 0.22;
  for (let i = 0; i < 5; i++) {
    const bx = 220 + i * 380 + Math.sin(t * 0.3 + i) * 25;
    ctx.beginPath();
    ctx.moveTo(bx, -100); ctx.lineTo(bx + 150, -100);
    ctx.lineTo(bx - 120, horizon + 60); ctx.lineTo(bx - 300, horizon + 60);
    ctx.closePath();
    ctx.fillStyle = '#ffffff'; ctx.fill();
  }
  ctx.restore();

  // 2. Parallax Distant Sky & Mountain Silhouettes (for outdoor/hangar depth)
  if (theme === 'desert' || theme === 'twilight') {
    // Far Nevada sierra ridge (0.18x parallax)
    ctx.beginPath(); ctx.moveTo(-400, horizon);
    const farPts = [[-300, 95], [-50, 145], [220, 72], [500, 130], [820, 88], [1160, 152], [1480, 68], [1760, 136], [2180, 90]];
    farPts.forEach(([px, h]) => ctx.lineTo(px - camX * 0.18, horizon - h));
    ctx.lineTo(W + 400, horizon); ctx.closePath();
    ctx.fillStyle = C.ridgeFar; ctx.fill();

    // Midground 3D shaded desert mesas / flattop buttes (0.42x parallax)
    const mesas = [
      [180, 190, 95], [640, 220, 118], [1280, 260, 108], [1780, 210, 125],
    ];
    mesas.forEach(([mx, mw, mh]) => {
      const x = mx - camX * 0.42;
      // Lit left bevel + shadowed right slope
      ctx.beginPath();
      ctx.moveTo(x - mw * 0.65, horizon);
      ctx.lineTo(x - mw * 0.32, horizon - mh);
      ctx.lineTo(x + mw * 0.32, horizon - mh);
      ctx.lineTo(x + mw * 0.68, horizon);
      ctx.closePath();
      fillStroke(ctx, C.ridgeMid, 2.5, 'rgba(30,41,59,0.28)');
      ctx.beginPath();
      ctx.moveTo(x + mw * 0.1, horizon - mh); ctx.lineTo(x + mw * 0.32, horizon - mh);
      ctx.lineTo(x + mw * 0.68, horizon); ctx.lineTo(x + mw * 0.15, horizon);
      ctx.closePath();
      ctx.fillStyle = 'rgba(30, 41, 59, 0.15)'; ctx.fill();
    });
  } else if (theme === 'hangar' || theme === 'lab') {
    // 3D Interior Ceiling Trusses & Overhead Skylight Ribbing
    ctx.save();
    for (let i = -2; i <= 10; i++) {
      const x = i * 240 - (camX * 0.35) % 240;
      ctx.fillStyle = 'rgba(51, 65, 85, 0.14)';
      ctx.fillRect(x, 0, 26, horizon);
    }
    ctx.fillStyle = 'rgba(15, 23, 42, 0.12)';
    ctx.fillRect(-300, 0, W + 600, 56);
    // Blinking industrial safety lamps
    for (let lx = 260; lx < 1800; lx += 460) {
      ellipse(ctx, lx - camX * 0.3, 66, 48, 14, 0);
      fillStroke(ctx, '#fef08a', 3, '#334155');
    }
    ctx.restore();
  }

  // 3. Perspective 3D Ground Plane (Horizon -> Bottom)
  const gg = ctx.createLinearGradient(0, horizon, 0, H + 120);
  gg.addColorStop(0, C.groundTop); gg.addColorStop(1, C.groundBot);
  ctx.fillStyle = gg; ctx.fillRect(-400, horizon, W + 800, H - horizon + 200);

  // Vanishing-point perspective rays on floor (gives instant 3D camera feel!)
  const vx = W / 2 - camX * 0.25, vy = horizon - 140;
  ctx.save();
  ctx.beginPath(); ctx.rect(-400, horizon, W + 800, H - horizon + 200); ctx.clip();
  ctx.strokeStyle = C.gridCol; ctx.lineWidth = 2.5;
  for (let gx = -900; gx <= W + 900; gx += 160) {
    ctx.beginPath(); ctx.moveTo(vx + (gx - vx) * 0.14, horizon); ctx.lineTo(gx - camX * 1.15, H + 80); ctx.stroke();
  }
  for (let i = 1; i <= 5; i++) {
    const fy = horizon + Math.pow(i / 5, 1.8) * (H - horizon + 60);
    ctx.beginPath(); ctx.moveTo(-400, fy); ctx.lineTo(W + 400, fy); ctx.stroke();
  }
  ctx.restore();

  // Horizon crisp border
  line(ctx, -400, horizon, W + 400, horizon, 3.5, 'rgba(15, 23, 42, 0.25)');

  // 4. Floating Live Pastel Micro-Particles / Desert Dust Motes (never static!)
  ctx.save();
  const Rdot = rng(707);
  for (let i = 0; i < 18; i++) {
    const px = (Rdot() * W + t * (28 + (i % 3) * 14) - camX * 0.8) % W;
    const py = 120 + (Rdot() * 720 + Math.sin(t * 1.4 + i) * 24) % 760;
    ctx.globalAlpha = 0.25 + 0.18 * Math.sin(t * 2.5 + i);
    circle(ctx, px, py, 3 + (i % 4) * 2.2);
    ctx.fillStyle = i % 2 ? '#ffffff' : '#fde047';
    ctx.fill();
  }
  ctx.restore();
}

// Subtle foreground depth props (0.9x - 1.3x faster parallax)
function drawDesertBrush(ctx, x, y, s = 1, t = 0) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  ellipse(ctx, 0, 2, 34, 8, 0); ctx.fillStyle = 'rgba(120,53,15,0.22)'; ctx.fill();
  const sway = Math.sin(t * 2.4 + x * 0.02) * 3;
  ctx.fillStyle = '#84a98c'; ctx.strokeStyle = '#1e293b'; ctx.lineWidth = 2.5;
  ctx.beginPath();
  ctx.moveTo(-26, 0); ctx.quadraticCurveTo(-18 + sway, -32, -8, -10);
  ctx.quadraticCurveTo(sway, -42, 8, -12);
  ctx.quadraticCurveTo(22 + sway, -28, 28, 0);
  ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.restore();
}

// ==============================================================================
// EMBEDDED ARCHIVAL PHOTO DISPLAYS ("Full screen nahi, animation ke andar hi!")
// Styles: 'dossier' | 'newspaper' | 'crt' | 'holo' | 'recon'
// ==============================================================================
function embedArtifact(ctx, key, opts = {}) {
  const im = ASSETS[key];
  const x = opts.x || 960, y = opts.y || 470, maxW = opts.w || 580;
  const lt = opts.lt != null ? opts.lt : 1.0;
  const t = opts.t != null ? opts.t : (window._tNow || 0);
  const style = opts.style || 'dossier';
  const tilt = opts.tilt || 0;
  const label = opts.label || '';
  const stamp = opts.stamp || '';

  const pop = kf(lt, [[0, 0.72], [0.36, 1, backOut]]);
  const natW = (im && im.naturalWidth) ? im.naturalWidth : 800;
  const natH = (im && im.naturalHeight) ? im.naturalHeight : 520;
  const aspect = natW / natH;
  const pw = maxW;
  const ph = Math.min(440, pw / aspect);

  ctx.save();
  ctx.translate(x, y + Math.sin(t * 1.8 + x * 0.01) * 5);
  ctx.rotate(tilt);
  ctx.scale(pop, pop);

  if (style === 'crt') {
    // 3D Retro Cold War CRT Monitor on Lab Console!
    const fw = pw + 76, fh = ph + 78;
    box3D(ctx, -fw / 2, -fh / 2, fw, fh, 26, -18, '#64748b', '#94a3b8', '#475569', 4);
    rrect(ctx, -pw / 2 - 8, -ph / 2 - 14, pw + 16, ph + 16, 16);
    fillStroke(ctx, '#0f172a', 4);
    if (im && im.complete && natW > 0) {
      ctx.save();
      rrect(ctx, -pw / 2, -ph / 2 - 6, pw, ph, 10); ctx.clip();
      ctx.drawImage(im, -pw / 2, -ph / 2 - 6, pw, ph);
      // Scanline CRT shimmer
      const sy = -ph / 2 - 6 + ((t * 140) % ph);
      ctx.fillStyle = 'rgba(125, 211, 252, 0.14)'; ctx.fillRect(-pw / 2, sy, pw, 16);
      ctx.restore();
    }
    // Monitor Dials & Blinking LED
    circle(ctx, fw / 2 - 42, fh / 2 - 18, 7);
    fillStroke(ctx, Math.sin(t * 8) > 0 ? '#22c55e' : '#ef4444', 2.5);
    if (label) tText(ctx, label, -fw / 2 + 24, fh / 2 - 18, 18, '#f8fafc', '#0f172a', 3, 700, 'left');
  } else if (style === 'newspaper') {
    // Archival Newspaper Front-Page Clipping with animated yellow highlighter + pin!
    const fw = pw + 44, fh = ph + 72;
    rrect(ctx, -fw / 2 + 12, -fh / 2 + 14, fw, fh, 6); ctx.fillStyle = 'rgba(15,23,42,0.22)'; ctx.fill();
    rrect(ctx, -fw / 2, -fh / 2, fw, fh, 6); fillStroke(ctx, '#f5ebd6', 4, '#292524');
    // Newspaper header bar
    ctx.fillStyle = '#1c1917'; ctx.fillRect(-fw / 2 + 14, -fh / 2 + 12, fw - 28, 30);
    tText(ctx, label || 'ARCHIVE NEWSPAPER · 1947', 0, -fh / 2 + 27, 17, '#fef3c7', '#1c1917', 0, 700);
    if (im && im.complete && natW > 0) {
      ctx.drawImage(im, -pw / 2, -fh / 2 + 50, pw, ph);
      // Animated highlighter sweep across headline!
      const hlK = kf(lt, [[0.35, 0], [1.1, 1, easeOut]]);
      ctx.fillStyle = 'rgba(253, 224, 71, 0.34)';
      ctx.fillRect(-pw / 2 + 16, -fh / 2 + 66, (pw - 32) * hlK, 38);
    }
    // Red corkboard pushpin at top center
    circle(ctx, 4, -fh / 2 - 4, 14); fillStroke(ctx, '#dc2626', 3.5);
    circle(ctx, 0, -fh / 2 - 8, 5); ctx.fillStyle = '#fca5a5'; ctx.fill();
  } else if (style === 'holo') {
    // 3D Area 51 Hologram Emitter Table Projection!
    cyl3D(ctx, 0, ph / 2 + 78, 110, 18, 32, '#0284c7', '#38bdf8', t, false);
    // Volumetric light beam trapezoid upward
    ctx.save();
    ctx.beginPath();
    ctx.moveTo(-72, ph / 2 + 48); ctx.lineTo(72, ph / 2 + 48);
    ctx.lineTo(pw / 2 + 20, -ph / 2); ctx.lineTo(-pw / 2 - 20, -ph / 2);
    ctx.closePath();
    const hg = ctx.createLinearGradient(0, ph / 2 + 48, 0, -ph / 2);
    hg.addColorStop(0, 'rgba(56, 189, 248, 0.42)'); hg.addColorStop(1, 'rgba(56, 189, 248, 0.05)');
    ctx.fillStyle = hg; ctx.fill();
    ctx.restore();

    rrect(ctx, -pw / 2 - 10, -ph / 2 - 10, pw + 20, ph + 20, 14);
    fillStroke(ctx, 'rgba(14, 116, 144, 0.92)', 3.5, '#38bdf8');
    if (im && im.complete && natW > 0) {
      ctx.save(); rrect(ctx, -pw / 2, -ph / 2, pw, ph, 10); ctx.clip();
      ctx.drawImage(im, -pw / 2, -ph / 2, pw, ph);
      ctx.restore();
    }
    if (label) tText(ctx, label, 0, ph / 2 + 28, 20, '#0284c7', '#ffffff', 5);
  } else if (style === 'recon') {
    // Aerial Recon HUD Camera Frame (LAT 37°14'N)
    rrect(ctx, -pw / 2 - 14, -ph / 2 - 14, pw + 28, ph + 44, 10);
    fillStroke(ctx, '#0f172a', 4, '#38bdf8');
    if (im && im.complete && natW > 0) {
      ctx.save(); rrect(ctx, -pw / 2, -ph / 2, pw, ph, 6); ctx.clip();
      ctx.drawImage(im, -pw / 2, -ph / 2, pw, ph);
      // Targeting crosshairs inside photo
      ctx.strokeStyle = 'rgba(250, 204, 21, 0.72)'; ctx.lineWidth = 2;
      circle(ctx, 0, 0, 48); ctx.stroke();
      line(ctx, -70, 0, 70, 0, 1.5, 'rgba(250,204,21,0.55)');
      line(ctx, 0, -70, 0, 70, 1.5, 'rgba(250,204,21,0.55)');
      ctx.restore();
    }
    circle(ctx, -pw / 2 + 12, ph / 2 + 14, 6); ctx.fillStyle = Math.sin(t * 7) > 0 ? '#ef4444' : '#7f1d1d'; ctx.fill();
    tText(ctx, label || 'REC ● 37°14′N 115°48′W', 10, ph / 2 + 14, 17, '#38bdf8', '#0f172a', 0);
  } else {
    // Classic 3D Kraft/Cream Classified Dossier Folder + Polaroid Pin + Red Stamp!
    const fw = pw + 46, fh = ph + 78;
    // Folder back tab
    rrect(ctx, -fw / 2, -fh / 2 - 22, 190, 32, 8); fillStroke(ctx, '#d6b685', 3.5, '#1e293b');
    tText(ctx, 'FILE #51', -fw / 2 + 95, -fh / 2 - 7, 16, '#451a03', '', 0, 700);
    rrect(ctx, -fw / 2 + 10, -fh / 2 + 12, fw, fh, 12); ctx.fillStyle = 'rgba(15,23,42,0.18)'; ctx.fill();
    rrect(ctx, -fw / 2, -fh / 2, fw, fh, 12); fillStroke(ctx, '#f6e7cb', 4, '#1e293b');
    // Photo Polaroid border
    rrect(ctx, -pw / 2 - 6, -fh / 2 + 18, pw + 12, ph + 12, 6); fillStroke(ctx, '#ffffff', 3, '#334155');
    if (im && im.complete && natW > 0) {
      ctx.drawImage(im, -pw / 2, -fh / 2 + 24, pw, ph);
    }
    if (label) tText(ctx, label, 0, -fh / 2 + ph + 52, 22, '#1e293b', '#ffffff', 3, 700);
  }

  // Animated TOP SECRET / VERIFIED / MYTH BUSTED Stamp Slams In!
  if (stamp) {
    const stSc = kf(lt, [[0.35, 2.2], [0.58, 1.0, backOut]]);
    const stAl = kf(lt, [[0.34, 0], [0.42, 0.94]]);
    const col = /myth|debunk|fake/i.test(stamp) ? '#dc2626' : (/fact|real|declass/i.test(stamp) ? '#059669' : '#dc2626');
    if (stAl > 0.01) {
      ctx.save(); ctx.translate(pw * 0.25, -ph * 0.26); ctx.rotate(-0.18);
      ctx.scale(stSc, stSc); ctx.globalAlpha = stAl;
      rrect(ctx, -110, -24, 220, 48, 8);
      fillStroke(ctx, 'rgba(255,255,255,0.9)', 4, col);
      tText(ctx, stamp, 0, 1, 22, col, '', 0, 700);
      ctx.restore();
    }
  }
  ctx.restore();
}

// ==============================================================================
// HERO ANIMATED 2.5D-3D VEHICLES & PROPS
// ==============================================================================
function drawSaucer3D(ctx, x, y, s = 1, t = 0, opts = {}) {
  const bob = Math.sin(t * 2.8) * 10;
  ctx.save(); ctx.translate(x, y + bob); ctx.scale(s, s);

  // Volumetric Alien Tractor Beam underneath
  if (opts.beam) {
    ctx.save();
    ctx.beginPath(); ctx.moveTo(-45, 24); ctx.lineTo(45, 24);
    ctx.lineTo(145, 270); ctx.lineTo(-145, 270); ctx.closePath();
    const bg = ctx.createLinearGradient(0, 24, 0, 270);
    bg.addColorStop(0, opts.beamCol || 'rgba(56, 189, 248, 0.55)');
    bg.addColorStop(1, 'rgba(56, 189, 248, 0.02)');
    ctx.fillStyle = bg; ctx.fill();
    ctx.restore();
  }

  // Underside engine hub
  ellipse(ctx, 0, 24, 62, 16, 0); fillStroke(ctx, '#334155', 3.5);
  ellipse(ctx, 0, 26, 28, 9, 0); fillStroke(ctx, opts.glow || '#38bdf8', 2.5);

  // Main brushed metallic saucer disc with 3D specular band
  const dg = ctx.createLinearGradient(-150, -18, 150, 22);
  dg.addColorStop(0, '#94a3b8'); dg.addColorStop(0.35, '#f8fafc'); dg.addColorStop(0.7, '#cbd5e1'); dg.addColorStop(1, '#475569');
  ellipse(ctx, 0, 6, 156, 36, 0); ctx.fillStyle = dg; ctx.fill();
  ctx.lineWidth = 4; ctx.strokeStyle = '#0f172a'; ctx.stroke();

  // Animated chasing rim lights
  for (let i = -3; i <= 3; i++) {
    const on = Math.floor(t * 8) % 7 === (i + 3);
    circle(ctx, i * 38, 10 + (Math.abs(i) < 2 ? 4 : 0), 7.5);
    fillStroke(ctx, on ? '#fde047' : '#38bdf8', 2.2);
  }

  // Translucent glass cockpit dome
  ctx.beginPath(); ctx.arc(0, -4, 64, Math.PI, 0); ctx.closePath();
  const cmg = ctx.createLinearGradient(-40, -64, 30, 0);
  cmg.addColorStop(0, '#e0f2fe'); cmg.addColorStop(1, '#0284c7');
  fillStroke(ctx, cmg, 4, '#0f172a');
  ellipse(ctx, -20, -34, 18, 7, -0.45); ctx.fillStyle = 'rgba(255,255,255,0.75)'; ctx.fill();
  ctx.restore();
}

function drawJet3D(ctx, kind = 'u2', x, y, s = 1, t = 0) {
  ctx.save(); ctx.translate(x, y + Math.sin(t * 3.5) * 6); ctx.scale(s, s);
  if (kind === 'f117') {
    // Iconic Angular Faceted F-117 Nighthawk Stealth Diamond
    ctx.beginPath();
    ctx.moveTo(155, 0); ctx.lineTo(-95, -96); ctx.lineTo(-140, -65);
    ctx.lineTo(-80, 0); ctx.lineTo(-140, 65); ctx.lineTo(-95, 96);
    ctx.closePath(); fillStroke(ctx, '#1e293b', 4, '#0f172a');
    // 3D faceted stealth bevels
    ctx.beginPath(); ctx.moveTo(155, 0); ctx.lineTo(-80, 0); ctx.lineTo(-95, -96); ctx.closePath();
    ctx.fillStyle = '#475569'; ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(65, 0); ctx.lineTo(15, -16); ctx.lineTo(15, 16); ctx.closePath();
    fillStroke(ctx, '#f59e0b', 2.5);
  } else if (kind === 'a12') {
    // Mach 3.2 Titanium A-12 OXCART with glowing afterburners!
    ctx.fillStyle = 'rgba(249, 115, 22, 0.72)';
    for (const ey of [-34, 34]) {
      const fl = 44 + Math.sin(t * 28 + ey) * 14;
      ctx.beginPath(); ctx.moveTo(-125, ey - 10); ctx.lineTo(-125 - fl, ey); ctx.lineTo(-125, ey + 10); ctx.closePath(); ctx.fill();
    }
    // Delta fuselage + blended chines
    ctx.beginPath();
    ctx.moveTo(168, 0); ctx.lineTo(50, -24); ctx.lineTo(-118, -76); ctx.lineTo(-132, -16);
    ctx.lineTo(-132, 16); ctx.lineTo(-118, 76); ctx.lineTo(50, 24);
    ctx.closePath(); fillStroke(ctx, '#334155', 4, '#0f172a');
    for (const ey of [-34, 34]) { rrect(ctx, -126, ey - 14, 92, 28, 10); fillStroke(ctx, '#1e293b', 3); }
    ellipse(ctx, 72, 0, 22, 8, 0); fillStroke(ctx, '#38bdf8', 2.5);
    // Sonic shockwave chevron at nose!
    ctx.strokeStyle = 'rgba(255,255,255,0.68)'; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(115, -75); ctx.lineTo(176, 0); ctx.lineTo(115, 75); ctx.stroke();
  } else if (kind === 'janet') {
    // White Boeing 737 with Red JANET stripe
    ctx.beginPath(); ctx.moveTo(-150, -8); ctx.quadraticCurveTo(0, -34, 155, -2);
    ctx.quadraticCurveTo(165, 16, 130, 22); ctx.lineTo(-145, 20); ctx.closePath();
    fillStroke(ctx, '#ffffff', 4, '#0f172a');
    // Unmistakable Crimson Cheatline!
    line(ctx, -142, 6, 148, 6, 8, '#dc2626');
    // Tail & swept wing
    ctx.beginPath(); ctx.moveTo(-115, -14); ctx.lineTo(-158, -76); ctx.lineTo(-126, -76); ctx.lineTo(-82, -14); ctx.closePath();
    fillStroke(ctx, '#ffffff', 3.5);
    ctx.beginPath(); ctx.moveTo(12, 12); ctx.lineTo(-56, 72); ctx.lineTo(-28, 72); ctx.lineTo(44, 12); ctx.closePath();
    fillStroke(ctx, '#cbd5e1', 3.5);
  } else if (kind === 'mig') {
    // Soviet MiG-21 with Red Star!
    ctx.beginPath(); ctx.moveTo(-140, -14); ctx.lineTo(145, -12); ctx.lineTo(155, 4); ctx.lineTo(-140, 16); ctx.closePath();
    fillStroke(ctx, '#94a3b8', 3.5);
    ctx.beginPath(); ctx.moveTo(10, -10); ctx.lineTo(-75, -70); ctx.lineTo(-55, -10); ctx.closePath(); fillStroke(ctx, '#cbd5e1', 3);
    ctx.beginPath(); ctx.moveTo(-98, -14); ctx.lineTo(-144, -68); ctx.lineTo(-124, -68); ctx.lineTo(-72, -14); ctx.closePath(); fillStroke(ctx, '#ef4444', 3);
    circle(ctx, -108, -42, 8); ctx.fillStyle = '#fef08a'; ctx.fill();
  } else {
    // High-Altitude Silver/Charcoal U-2 Spy Plane (enormous wingspan + sun glint!)
    ctx.beginPath(); ctx.moveTo(-15, -140); ctx.lineTo(15, -140); ctx.lineTo(18, 140); ctx.lineTo(-18, 140); ctx.closePath();
    fillStroke(ctx, '#e2e8f0', 3.5);
    ellipse(ctx, 0, 0, 118, 18, 0); fillStroke(ctx, '#cbd5e1', 3.5);
    ellipse(ctx, 52, -4, 24, 9, 0); fillStroke(ctx, '#38bdf8', 2.5);
    // Sun flare sparkle on unpainted wing!
    sparkle(ctx, -4, -95, 24 + Math.sin(t * 6) * 6, 0.9);
  }
  ctx.restore();
}

function drawRadarTower3D(ctx, x, y, s = 1, t = 0) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  ellipse(ctx, 0, 2, 48, 10, 0); ctx.fillStyle = 'rgba(15,23,42,0.22)'; ctx.fill();
  // Lattice steel truss legs
  ctx.strokeStyle = '#334155'; ctx.lineWidth = 4;
  ctx.beginPath(); ctx.moveTo(-34, 0); ctx.lineTo(-10, -160); ctx.moveTo(34, 0); ctx.lineTo(10, -160);
  for (let i = 0; i < 4; i++) {
    const yy = -i * 40, ww = 34 - i * 6;
    ctx.moveTo(-ww, yy); ctx.lineTo(ww - 6, yy - 40);
    ctx.moveTo(ww, yy); ctx.lineTo(-ww + 6, yy - 40);
  }
  ctx.stroke();
  // Rotating Dish + Sweeping Radar Wave Arc
  const sw = Math.sin(t * 2.2) * 0.45;
  ctx.save(); ctx.translate(0, -172); ctx.rotate(sw);
  ctx.beginPath(); ctx.arc(0, 0, 42, -1.1, 1.1); ctx.lineWidth = 9; ctx.strokeStyle = '#64748b'; ctx.stroke();
  // Volumetric green radar cone
  ctx.beginPath(); ctx.moveTo(10, 0); ctx.arc(10, 0, 220, -0.28, 0.28); ctx.closePath();
  ctx.fillStyle = 'rgba(34, 197, 94, 0.16)'; ctx.fill();
  ctx.restore();
  ctx.restore();
}

function drawFenceZone3D(ctx, x, y, w = 520, t = 0) {
  ctx.save(); ctx.translate(x, y);
  // Perspective posts & diamond mesh lines
  for (let px = 0; px <= w; px += 130) {
    ctx.fillStyle = '#64748b'; ctx.strokeStyle = '#0f172a'; ctx.lineWidth = 3;
    ctx.fillRect(px - 6, -155, 12, 155); ctx.strokeRect(px - 6, -155, 12, 155);
  }
  ctx.strokeStyle = 'rgba(71, 85, 105, 0.45)'; ctx.lineWidth = 2;
  for (let px = 0; px < w; px += 26) {
    ctx.beginPath(); ctx.moveTo(px, 0); ctx.lineTo(px + 26, -150); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(px + 26, 0); ctx.lineTo(px, -150); ctx.stroke();
  }
  // Top coiled razor wire
  ctx.strokeStyle = '#334155'; ctx.lineWidth = 2.5;
  for (let rx = 16; rx < w - 16; rx += 22) {
    ellipse(ctx, rx, -166, 13, 14, 0.2); ctx.stroke();
  }
  // Warning Sign Post
  box3D(ctx, w * 0.5 - 115, -138, 230, 102, 10, -6, '#fef3c7', '#ffffff', '#d97706', 3.5);
  ctx.fillStyle = '#dc2626'; ctx.fillRect(w * 0.5 - 107, -130, 214, 30);
  tText(ctx, 'WARNING · AREA 51', w * 0.5, -115, 18, '#ffffff', '', 0, 700);
  tText(ctx, 'USE OF DEADLY FORCE', w * 0.5, -80, 17, '#991b1b', '', 0, 700);
  tText(ctx, 'AUTHORIZED', w * 0.5, -56, 17, '#0f172a', '', 0, 700);
  // Blinking beacon atop center post
  circle(ctx, w * 0.5, -184, 11);
  fillStroke(ctx, Math.sin(t * 7) > 0 ? '#ef4444' : '#fca5a5', 2.5);
  ctx.restore();
}

function drawAtom115(ctx, cx, cy, r = 135, t = 0) {
  ctx.save(); ctx.translate(cx, cy);
  for (let k = 0; k < 3; k++) {
    ctx.save(); ctx.rotate(k * Math.PI / 3 + t * 0.4);
    ellipse(ctx, 0, 0, r, r * 0.38, 0);
    ctx.strokeStyle = '#0284c7'; ctx.lineWidth = 3.5; ctx.stroke();
    const ang = t * (2.6 + k * 0.5) + k * 2.1;
    circle(ctx, Math.cos(ang) * r, Math.sin(ang) * r * 0.38, 9);
    fillStroke(ctx, '#fde047', 2.5);
    ctx.restore();
  }
  // Glowing nucleus 115 Mc
  circle(ctx, 0, 0, 44);
  const ng = ctx.createRadialGradient(-10, -10, 6, 0, 0, 44);
  ng.addColorStop(0, '#fde047'); ng.addColorStop(1, '#ef4444');
  fillStroke(ctx, ng, 4, '#0f172a');
  tText(ctx, '115 Mc', 0, 2, 22, '#ffffff', '#0f172a', 4);
  ctx.restore();
}

function drawStatCard3D(ctx, x, y, w, h, title, val, sub, accent = '#e04238', lt = 1, p = 1) {
  const sc = kf(lt, [[0, 0.72], [0.38, 1, backOut]]);
  ctx.save(); ctx.translate(x + w / 2, y + h / 2); ctx.scale(sc, sc);
  box3D(ctx, -w / 2, -h / 2, w, h, 18, -12, '#ffffff', '#f8fafc', '#cbd5e1', 4);
  ctx.fillStyle = accent; ctx.fillRect(-w / 2 + 4, -h / 2 + 4, w - 8, 52);
  tText(ctx, title, 0, -h / 2 + 30, 21, '#ffffff', '', 0, 700);
  tText(ctx, val, 0, 8, 54, accent, '#ffffff', 4, 700);
  tText(ctx, sub, 0, h / 2 - 42, 22, '#334155', '', 0, 700);
  // Progress bar inside card
  rrect(ctx, -w * 0.38, h / 2 - 22, w * 0.76, 10, 5); ctx.fillStyle = '#e2e8f0'; ctx.fill();
  rrect(ctx, -w * 0.38, h / 2 - 22, w * 0.76 * clamp(p * 1.25), 10, 5); ctx.fillStyle = accent; ctx.fill();
  ctx.restore();
}

function eraBanner(ctx, tag, title, col = '#d97706', lt = 0) {
  const k = kf(lt, [[0, 0], [0.28, 1, backOut]]);
  ctx.save();
  ctx.translate(960, 74);
  ctx.scale(0.88 + 0.12 * k, 0.88 + 0.12 * k);
  rrect(ctx, -560, -34, 1120, 68, 20);
  fillStroke(ctx, 'rgba(255,255,255,0.92)', 4, col);
  rrect(ctx, -544, -22, 220, 44, 12);
  ctx.fillStyle = col; ctx.fill();
  tText(ctx, tag, -434, 1, 18, '#ffffff', '', 0, 700);
  tText(ctx, title, 110, 1, 25, '#0f172a', '', 0, 700);
  ctx.restore();
}
