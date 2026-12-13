/* 2D Exotic Documentary Visual Engine — Ink Wobble, 7 Animated Fonts, Bespoke Biomes & Framed Evidence */
(function (root) {
  const INK = '#21191a';
  const CREAM = '#fbf5e8';

  function mkRng(s) {
    let x = (s >>> 0) || 1;
    return () => {
      x ^= x << 13; x ^= x >>> 17; x ^= x << 5;
      return ((x >>> 0) % 100000) / 100000;
    };
  }

  function clamp(v, lo, hi) { return Math.max(lo, Math.min(hi, v)); }
  function easeOutBack(x) { const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); }
  function easeOutCubic(x) { return 1 - Math.pow(1 - clamp(x, 0, 1), 3); }

  function wobblePts(pts, closed = false, j = 2.4, step = 18, seed = 1) {
    const r = mkRng(seed), src = closed ? [...pts, pts[0]] : pts, out = [];
    for (let i = 0; i < src.length - 1; i++) {
      const [x1, y1] = src[i], [x2, y2] = src[i + 1];
      const n = Math.max(1, Math.floor(Math.hypot(x2 - x1, y2 - y1) / step));
      for (let k = 0; k < n; k++) {
        out.push([
          x1 + (x2 - x1) * k / n + (r() - 0.5) * 2 * j,
          y1 + (y2 - y1) * k / n + (r() - 0.5) * 2 * j,
        ]);
      }
    }
    out.push(src[src.length - 1]);
    return out;
  }

  function dLine(g, pts, lw = 5, col = INK, seed = 1) {
    const p = wobblePts(pts, false, 2.2, 16, seed);
    g.beginPath(); g.moveTo(p[0][0], p[0][1]);
    for (let i = 1; i < p.length; i++) g.lineTo(p[i][0], p[i][1]);
    g.lineWidth = lw; g.strokeStyle = col; g.lineCap = 'round'; g.lineJoin = 'round'; g.stroke();
  }

  function dPoly(g, pts, fill, lw = 5, seed = 1, col = INK) {
    const p = wobblePts(pts, true, 2.2, 18, seed);
    g.beginPath(); g.moveTo(p[0][0], p[0][1]);
    for (let i = 1; i < p.length; i++) g.lineTo(p[i][0], p[i][1]);
    g.closePath();
    if (fill) { g.fillStyle = fill; g.fill(); }
    if (lw > 0) { g.lineWidth = lw; g.strokeStyle = col; g.lineJoin = 'round'; g.stroke(); }
  }

  function dRect(g, x, y, w, h, fill, lw = 5, seed = 1, col = INK) {
    dPoly(g, [[x, y], [x + w, y], [x + w, y + h], [x, y + h]], fill, lw, seed, col);
  }

  function dOval(g, cx, cy, rx, ry, fill, lw = 5, seed = 1, col = INK) {
    const pts = [];
    for (let i = 0; i < 28; i++) {
      const a = (i / 28) * Math.PI * 2;
      pts.push([cx + rx * Math.cos(a), cy + ry * Math.sin(a)]);
    }
    dPoly(g, pts, fill, lw, seed, col);
  }

  function dRoundRect(g, x, y, w, h, r, fill, stroke, lw = 3) {
    g.beginPath();
    g.moveTo(x + r, y);
    g.lineTo(x + w - r, y); g.quadraticCurveTo(x + w, y, x + w, y + r);
    g.lineTo(x + w, y + h - r); g.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
    g.lineTo(x + r, y + h); g.quadraticCurveTo(x, y + h, x, y + h - r);
    g.lineTo(x, y + r); g.quadraticCurveTo(x, y, x + r, y);
    g.closePath();
    if (fill) { g.fillStyle = fill; g.fill(); }
    if (stroke && lw > 0) { g.lineWidth = lw; g.strokeStyle = stroke; g.stroke(); }
  }

  function dGlow(g, cx, cy, r, col, alpha = 0.45) {
    const gr = g.createRadialGradient(cx, cy, 0, cx, cy, r);
    gr.addColorStop(0, col);
    gr.addColorStop(1, 'rgba(0,0,0,0)');
    g.save(); g.globalAlpha = alpha; g.fillStyle = gr;
    g.beginPath(); g.arc(cx, cy, r, 0, Math.PI * 2); g.fill(); g.restore();
  }

  // Soft aesthetic & dramatic chapter palettes (light parchment + soft sage/sky + dramatic dusk!)
  const MOODS = {
    midnight_reel: { skyTop: '#0d0c1d', skyBot: '#301d42', light: false, acc: '#ff4d6d', acc2: '#ffd166', ink: '#f8f2e4', paper: '#19142b', ground: '#141022' },
    medieval_dusk: { skyTop: '#261422', skyBot: '#6b2737', light: false, acc: '#ff7b54', acc2: '#f6c270', ink: '#fff4de', paper: '#351d2a', ground: '#21111a' },
    bavaria_cream: { skyTop: '#f6ecd7', skyBot: '#e3cca4', light: true,  acc: '#a33226', acc2: '#2f5d62', ink: '#241a16', paper: '#fbf4e3', ground: '#cdb082' },
    owl_amber:     { skyTop: '#f2e4c9', skyBot: '#d9b589', light: true,  acc: '#8b2635', acc2: '#1f4e5f', ink: '#241a16', paper: '#f9eed9', ground: '#bc9668' },
    edict_storm:   { skyTop: '#22283a', skyBot: '#4c5773', light: false, acc: '#e06d53', acc2: '#f4d35e', ink: '#f6f3ec', paper: '#2c3347', ground: '#1a1e2c' },
    colonial_sky:  { skyTop: '#e3eff6', skyBot: '#b6d3e3', light: true,  acc: '#1d4e89', acc2: '#c14953', ink: '#1d2731', paper: '#f7f9fb', ground: '#8cb1c7' },
    dollar_mint:   { skyTop: '#e7f0e4', skyBot: '#c1d6bd', light: true,  acc: '#255c3c', acc2: '#b38a3b', ink: '#1d2a20', paper: '#f3f7f0', ground: '#8ea98b' },
    banking_sepia: { skyTop: '#efe2ce', skyBot: '#cfb795', light: true,  acc: '#7c2d12', acc2: '#1e3a5f', ink: '#251a14', paper: '#f8efe0', ground: '#b1946e' },
    templar_stone: { skyTop: '#2a222d', skyBot: '#5c4152', light: false, acc: '#f4a261', acc2: '#e76f51', ink: '#fdf4e3', paper: '#392d3d', ground: '#1f1822' },
    redwood_sage:  { skyTop: '#dce6dc', skyBot: '#a7c0ac', light: true,  acc: '#1b4332', acc2: '#bc4749', ink: '#16261d', paper: '#eff5ef', ground: '#78967f' },
    concert_neon:  { skyTop: '#1c1138', skyBot: '#5c266e', light: false, acc: '#ff5d8f', acc2: '#00f5d4', ink: '#ffffff', paper: '#29174d', ground: '#160b2b' },
    pop_pastel:    { skyTop: '#f8e3eb', skyBot: '#deb5cf', light: true,  acc: '#9d174d', acc2: '#1e40af', ink: '#2a1622', paper: '#fdf4f8', ground: '#c48cb1' },
    ivy_club:      { skyTop: '#252627', skyBot: '#464d56', light: false, acc: '#e2c07d', acc2: '#d9483b', ink: '#f4efe6', paper: '#32363d', ground: '#1c1e22' },
    cia_dossier:   { skyTop: '#dfe7ed', skyBot: '#b6c7d4', light: true,  acc: '#b91c1c', acc2: '#0f4c81', ink: '#141e27', paper: '#f2f5f7', ground: '#8ca1b2' },
    nwo_slate:     { skyTop: '#162133', skyBot: '#314b6e', light: false, acc: '#4cc9f0', acc2: '#f72585', ink: '#f1f5f9', paper: '#1f2e45', ground: '#111926' },
    wall_street:   { skyTop: '#e8eef5', skyBot: '#c1d1e3', light: true,  acc: '#0f4c81', acc2: '#d97706', ink: '#16202e', paper: '#f8fafc', ground: '#8da4bf' },
    psyche_warm:   { skyTop: '#f5eae2', skyBot: '#dfc3b4', light: true,  acc: '#7e22ce', acc2: '#c2410c', ink: '#241816', paper: '#fcf6f2', ground: '#bf9b89' },
    ai_cyber:      { skyTop: '#0b132b', skyBot: '#1c2541', light: false, acc: '#00f5d4', acc2: '#ff4d6d', ink: '#e0fbfc', paper: '#15203b', ground: '#080e1f' },
    dawn_outro:    { skyTop: '#2b244d', skyBot: '#f08a6c', light: false, acc: '#ffd166', acc2: '#8ecae6', ink: '#fff8e8', paper: '#3a2c54', ground: '#2a1e38' },
  };

  // Pre-baked paper/film grain canvas (192x192)
  const grainCv = document.createElement('canvas'); grainCv.width = grainCv.height = 192;
  (() => {
    const gg = grainCv.getContext('2d'), id = gg.createImageData(192, 192), r = mkRng(1776);
    for (let i = 0; i < id.data.length; i += 4) {
      const v = 128 + (r() - 0.5) * 65;
      id.data[i] = id.data[i + 1] = id.data[i + 2] = v; id.data[i + 3] = 22;
    }
    gg.putImageData(id, 0, 0);
  })();

  // Hand-drawn Eye of Providence / Illuminati eye emblem
  function drawDoodleEye(g, cx, cy, r, t, inkCol, irisCol, pulse = 1) {
    const blink = Math.abs(Math.sin(t * 0.7)) > 0.97 ? 0.15 : 1.0;
    const h = r * 0.55 * blink;
    g.save();
    const n = 18, topPts = [], botPts = [];
    for (let i = 0; i <= n; i++) {
      const u = i / n;
      const x = cx - r + u * r * 2;
      const arch = Math.sin(u * Math.PI);
      topPts.push([x, cy - arch * h]);
      botPts.push([cx + r - u * r * 2, cy + arch * h]);
    }
    dPoly(g, [...topPts, ...botPts], '#fffdf7', 4.5, 91, inkCol);
    if (blink > 0.3) {
      dOval(g, cx + Math.sin(t * 1.4) * (r * 0.14), cy, r * 0.28, r * 0.28 * blink, irisCol, 3.5, 92, inkCol);
      dOval(g, cx + Math.sin(t * 1.4) * (r * 0.14), cy, r * 0.11, r * 0.11 * blink, '#120f14', 0, 93, inkCol);
      g.fillStyle = '#ffffff';
      g.beginPath(); g.arc(cx - r * 0.08, cy - r * 0.08, r * 0.06, 0, Math.PI * 2); g.fill();
    }
    // Radiating sketchy rays
    for (let k = 0; k < 12; k++) {
      const a = (k / 12) * Math.PI * 2 + t * 0.12;
      const r1 = r * (1.12 + 0.08 * Math.sin(t * 2 + k));
      const r2 = r * (1.38 + 0.12 * Math.cos(t * 3 + k) * pulse);
      g.strokeStyle = irisCol; g.lineWidth = 2.5; g.globalAlpha = 0.55;
      g.beginPath();
      g.moveTo(cx + Math.cos(a) * r1, cy + Math.sin(a) * r1);
      g.lineTo(cx + Math.cos(a) * r2, cy + Math.sin(a) * r2);
      g.stroke();
    }
    g.restore();
  }

  // Hand-drawn 2D Exotic Owl of Minerva sprite
  function drawDoodleOwl(g, cx, cy, scale, t, m) {
    g.save();
    g.translate(cx, cy + Math.sin(t * 2.0) * 6);
    g.scale(scale, scale);
    // Wing flaps
    const flap = Math.sin(t * 4.2) * 14;
    dPoly(g, [[-26, -15], [-72, -32 + flap], [-65, 22 + flap * 0.5], [-24, 30]], m.acc2, 4, 21, m.ink);
    dPoly(g, [[26, -15], [72, -32 + flap], [65, 22 + flap * 0.5], [24, 30]], m.acc2, 4, 22, m.ink);
    // Body & head
    dOval(g, 0, 12, 34, 44, m.paper, 4.5, 23, m.ink);
    dPoly(g, [[-28, -32], [-18, -56], [-6, -38], [6, -38], [18, -56], [28, -32], [26, -6], [-26, -6]], m.paper, 4.5, 24, m.ink);
    // Big owl eyes
    dOval(g, -13, -18, 12, 12, '#ffffff', 3.5, 25, m.ink);
    dOval(g, 13, -18, 12, 12, '#ffffff', 3.5, 26, m.ink);
    dOval(g, -13, -18, 5, 5, m.acc, 0, 27, m.ink);
    dOval(g, 13, -18, 5, 5, m.acc, 0, 28, m.ink);
    // Beak & claws
    dPoly(g, [[-5, -11], [5, -11], [0, -1]], '#eab308', 3, 29, m.ink);
    dLine(g, [[-14, 54], [-18, 66], [-10, 66]], 3.5, m.ink, 30);
    dLine(g, [[14, 54], [10, 66], [18, 66]], 3.5, m.ink, 31);
    g.restore();
  }

  // Hand-drawn 2D Exotic Silhouette Person (investigator / audience / star)
  function drawDoodlePerson(g, cx, cy, scale, t, pose, m) {
    g.save();
    g.translate(cx, cy);
    g.scale(scale, scale);
    const sway = Math.sin(t * 2.1) * 4;
    // Hat / Silhouette torso
    dPoly(g, [[-34, 110], [-26, 22 + sway], [26, 22 + sway], [34, 110]], m.acc2, 4.5, 41, m.ink);
    dOval(g, sway * 0.4, -8, 22, 24, m.paper, 4.5, 42, m.ink);
    if (pose === 'phone') {
      // Holding glowing phone
      dLine(g, [[22, 32], [48, 26], [62, 6]], 5, m.ink, 43);
      dRoundRect(g, 52, -26, 26, 44, 5, '#18181b', m.acc, 3);
      dGlow(g, 65, -4, 48, m.acc, 0.35 + 0.15 * Math.sin(t * 5));
    } else if (pose === 'fedora') {
      // Detective hat + magnifying glass
      dPoly(g, [[-36, -24 + sway * 0.2], [36, -24 + sway * 0.2], [20, -48], [-20, -48]], m.ink, 4, 44, m.acc2);
      dLine(g, [[22, 36], [56, 22]], 5, m.ink, 45);
      dOval(g, 68, 12, 18, 18, 'rgba(255,255,255,0.28)', 4, 46, m.acc);
    } else if (pose === 'think') {
      // Question marks floating above head
      g.fillStyle = m.acc; g.font = '800 32px Poppins'; g.textAlign = 'center';
      g.fillText('?', -26, -42 + Math.sin(t * 3) * 6);
      g.fillText('?', 28, -50 + Math.cos(t * 2.4) * 6);
    }
    g.restore();
  }

  // Bespoke Multi-Layer Environments per biome
  function drawBiome(g, bg, m, t, seed) {
    const r = mkRng(seed + 101);
    const frameWobble = Math.floor(t * 6); // 6 fps subtle boil

    // Atmospheric drifting bokeh / dust motes / stars
    for (let i = 0; i < 42; i++) {
      const px = ((r() * W * 1.1) + t * (10 + (i % 5) * 6)) % W;
      const py = (r() * (H * 0.78));
      const sz = 1.5 + (i % 4) * 1.3;
      const tw = m.light ? 0.18 + 0.15 * Math.sin(t * 2 + i) : 0.3 + 0.65 * (0.5 + 0.5 * Math.sin(t * 2.6 + i));
      g.save();
      g.globalAlpha = tw;
      g.fillStyle = (i % 6 === 0) ? m.acc2 : m.ink;
      g.beginPath(); g.arc(px, py, sz, 0, Math.PI * 2); g.fill();
      g.restore();
    }

    // Subtle soft glowing gradient orb behind hero diorama
    dGlow(g, 520, 480, 440, m.acc2, m.light ? 0.16 : 0.22);
    dGlow(g, 1380, 500, 460, m.acc, m.light ? 0.14 : 0.24);

    if (bg === 'night_room' || bg === 'ai_future' || bg === 'nwo_web') {
      // Cyber / Night Matrix grid horizon + distant silhouettes
      g.save();
      g.strokeStyle = m.acc2; g.globalAlpha = m.light ? 0.12 : 0.16; g.lineWidth = 1.5;
      for (let gx = 0; gx < W; gx += 120) {
        g.beginPath(); g.moveTo(gx, 650); g.lineTo(W / 2 + (gx - W / 2) * 0.35, 340); g.stroke();
      }
      for (let gy = 360; gy < 920; gy += 65) {
        g.beginPath(); g.moveTo(0, gy); g.lineTo(W, gy); g.stroke();
      }
      g.restore();
      if (bg === 'night_room') {
        // Window with glowing eye outside & doodle watcher on left
        dRect(g, 110, 180, 310, 360, 'rgba(20,14,35,0.6)', 5, 11 + frameWobble % 3, m.acc);
        drawDoodleEye(g, 265, 340, 74, t, m.ink, m.acc, 1.3);
        drawDoodlePerson(g, 290, 690, 1.5, t, 'phone', m);
      } else {
        // Connected world nodes animated lines
        const nodes = [[160, 260], [340, 190], [520, 310], [240, 470], [490, 540], [180, 670], [660, 410]];
        g.save(); g.strokeStyle = m.acc; g.lineWidth = 2.5; g.globalAlpha = 0.45;
        for (let a = 0; a < nodes.length; a++) {
          for (let b = a + 1; b < nodes.length; b++) {
            if ((a + b) % 2 === 0) {
              g.beginPath(); g.moveTo(nodes[a][0], nodes[a][1]); g.lineTo(nodes[b][0], nodes[b][1]); g.stroke();
            }
          }
        }
        nodes.forEach((nd, i) => {
          const pulse = 8 + Math.sin(t * 3 + i) * 3;
          dOval(g, nd[0], nd[1], pulse, pulse, m.acc2, 2.5, 70 + i, m.ink);
        });
        g.restore();
        if (bg === 'ai_future') drawDoodleEye(g, 410, 680, 62, t, m.ink, m.acc, 1.2);
      }
    } else if (bg === 'medieval' || bg === 'templar') {
      // Gothic pointed arches & candle silhouettes
      for (let i = 0; i < 4; i++) {
        const ax = 120 + i * 240;
        dPoly(g, [[ax, 840], [ax, 340], [ax + 90, 200], [ax + 180, 340], [ax + 180, 840]], 'rgba(0,0,0,0.16)', 4, 200 + i, m.ink);
      }
      // Flickering candles
      for (let c = 0; c < 3; c++) {
        const cx = 190 + c * 210, cy = 720;
        dRect(g, cx - 12, cy, 24, 90, CREAM, 3.5, 300 + c, m.ink);
        const fh = 22 + Math.sin(t * 9 + c * 2) * 5;
        dGlow(g, cx, cy - 16, 65, '#f59e0b', 0.45);
        dPoly(g, [[cx - 9, cy - 4], [cx, cy - 4 - fh], [cx + 9, cy - 4]], '#fbbf24', 2.5, 310 + c, '#ea580c');
      }
    } else if (bg === 'bavaria' || bg === 'ladder' || bg === 'raid') {
      // Bavarian Ingolstadt Gables + Rotating Cipher Gear + Owl of Minerva
      const hills = [[0, 740], [280, 650], [640, 700], [1050, 640], [1500, 690], [1920, 650], [1920, 1080], [0, 1080]];
      dPoly(g, hills, m.ground, 4, 401, m.ink);
      // Gable spires on left skyline
      for (let b = 0; b < 4; b++) {
        const bx = 90 + b * 155, bh = 160 + (b % 2) * 70;
        dRect(g, bx, 690 - bh, 125, bh, m.paper, 4, 410 + b, m.ink);
        dPoly(g, [[bx - 10, 690 - bh], [bx + 62, 620 - bh], [bx + 135, 690 - bh]], m.acc, 4, 420 + b, m.ink);
      }
      // Rotating cipher wheel / stepped hierarchy pyramid
      if (bg === 'ladder') {
        const steps = ['3. ILLUMINATUS MAJOR', '2. ILLUMINATUS MINOR', '1. MINERVAL INITIATE'];
        for (let s = 0; s < 3; s++) {
          const w = 310 + s * 110, x = 410 - w / 2, y = 440 + s * 76;
          dRect(g, x, y, w, 62, s === 0 ? m.acc : m.paper, 4, 450 + s, m.ink);
          g.fillStyle = s === 0 ? '#ffffff' : m.ink;
          g.font = '800 20px Poppins'; g.textAlign = 'center'; g.textBaseline = 'middle';
          g.fillText(steps[s], 410, y + 32);
        }
        drawDoodleOwl(g, 410, 310, 1.35, t, m);
      } else {
        drawDoodleOwl(g, 240, 300, 1.1, t, m);
      }
    } else if (bg === 'revolution' || bg === 'washington') {
      // Quill, historical timeline ribbon & ocean waves / Atlantic path
      for (let w = 0; w < 3; w++) {
        const wy = 710 + w * 65, pts = [];
        for (let x = 0; x <= W; x += 90) pts.push([x, wy + Math.sin(x * 0.015 + t * 2 + w) * 14]);
        pts.push([W, 1080], [0, 1080]);
        dPoly(g, pts, w === 0 ? m.ground : 'rgba(0,0,0,0.08)', 3.5, 501 + w, m.ink);
      }
      // Animated ship/timeline arrow
      const sx = 170 + ((t * 45) % 450);
      dPoly(g, [[sx, 670], [sx + 95, 670], [sx + 75, 705], [sx + 18, 705]], m.acc, 4, 520, m.ink);
      dPoly(g, [[sx + 46, 670], [sx + 46, 595], [sx + 84, 650]], CREAM, 3.5, 521, m.ink);
    } else if (bg === 'seal_diagram') {
      // Live animated $1 Great Seal geometry diagram on left!
      const px = 440, py = 540, sc = 230;
      const apex = [px, py - sc * 0.9];
      dGlow(g, apex[0], apex[1] + 20, 140, m.acc2, 0.35);
      drawDoodleEye(g, apex[0], apex[1] + 15, 52, t, m.ink, m.acc2, 1.15);
      // 13 masonry levels building upwards
      for (let row = 0; row < 13; row++) {
        const u0 = 0.25 + (row / 13) * 0.75, u1 = 0.25 + ((row + 1) / 13) * 0.75;
        const y0 = py - sc * 0.45 + (row / 13) * (sc * 1.18);
        const y1 = py - sc * 0.45 + ((row + 1) / 13) * (sc * 1.18);
        dPoly(g, [[px - sc * u0, y0], [px + sc * u0, y0], [px + sc * u1, y1], [px - sc * u1, y1]],
          row === 12 ? m.acc : m.paper, 2.5, 600 + row, m.ink);
      }
      g.fillStyle = '#ffffff'; g.font = '800 22px JetBrainsMono'; g.textAlign = 'center';
      g.fillText('MDCCLXXVI  (1776 · 13 COLONIES)', px, py + sc * 0.68);
    } else if (bg === 'banking' || bg === 'wall_street' || bg === 'epstein') {
      // Skyscrapers / Court columns & sweeping graph trend
      for (let b = 0; b < 7; b++) {
        const bx = 70 + b * 125, bh = 180 + ((b * 97) % 240);
        dRect(g, bx, 790 - bh, 98, bh, m.paper, 3.5, 700 + b, m.ink);
      }
      const chartPts = [];
      for (let i = 0; i < 8; i++) chartPts.push([110 + i * 95, 630 - Math.sin(i * 1.1 + t * 0.8) * 110 - i * 18]);
      dLine(g, chartPts, 6, m.acc, 720);
      chartPts.forEach((pt, i) => dOval(g, pt[0], pt[1], 9, 9, m.acc2, 3, 730 + i, m.ink));
    } else if (bg === 'redwood') {
      // Towering California Redwoods + subtle campfire glow
      for (let p = 0; p < 7; p++) {
        const px = 90 + p * 125 + Math.sin(t + p) * 3;
        dRect(g, px - 14, 240, 28, 600, '#4a3525', 4, 800 + p, m.ink);
        dPoly(g, [[px, 160], [px - 80, 420], [px + 80, 420]], m.ground, 4, 810 + p, m.ink);
        dPoly(g, [[px, 280], [px - 95, 560], [px + 95, 560]], m.ground, 4, 820 + p, m.ink);
      }
      drawDoodleOwl(g, 430, 320, 1.3, t, m);
    } else if (bg === 'stage') {
      // Animated concert truss spot beams & audio equalizer
      for (let s = 0; s < 4; s++) {
        const sx = 160 + s * 190, angle = Math.sin(t * 1.8 + s) * 0.25;
        g.save();
        g.globalAlpha = 0.20; g.fillStyle = s % 2 ? m.acc2 : m.acc;
        g.beginPath(); g.moveTo(sx, 110);
        g.lineTo(sx + Math.sin(angle - 0.16) * 760, 860);
        g.lineTo(sx + Math.sin(angle + 0.16) * 760, 860);
        g.closePath(); g.fill(); g.restore();
      }
      for (let bar = 0; bar < 24; bar++) {
        const bh = 35 + Math.abs(Math.sin(t * 5.2 + bar * 0.55)) * 135;
        dRect(g, 90 + bar * 32, 790 - bh, 22, bh, bar % 2 ? m.acc : m.acc2, 2.5, 860 + bar, m.ink);
      }
    } else if (bg === 'mkultra') {
      // CIA 1953 filing drawers, spinning tape reels & spiral
      for (let rIdx = 0; rIdx < 2; rIdx++) {
        const rx = 250 + rIdx * 240, ry = 590, ang = t * 2.4 * (rIdx ? -1 : 1);
        dOval(g, rx, ry, 74, 74, m.paper, 5, 900 + rIdx, m.ink);
        dOval(g, rx, ry, 20, 20, m.acc, 3, 905 + rIdx, m.ink);
        for (let k = 0; k < 3; k++) {
          const a = ang + (k * Math.PI * 2) / 3;
          dLine(g, [[rx + Math.cos(a) * 20, ry + Math.sin(a) * 20], [rx + Math.cos(a) * 66, ry + Math.sin(a) * 66]], 5, m.ink, 910 + k);
        }
      }
      dLine(g, [[250, 516], [490, 516]], 4, m.acc, 920);
      // Hypnosis concentric rings
      for (let ring = 1; ring <= 4; ring++) {
        const rr = ((ring * 32 + t * 24) % 130) + 12;
        g.save(); g.strokeStyle = m.acc; g.globalAlpha = 1 - rr / 150; g.lineWidth = 3;
        g.beginPath(); g.arc(370, 370, rr, 0, Math.PI * 2); g.stroke(); g.restore();
      }
    } else if (bg === 'brain_bias') {
      // Psychology Apophenia: random stars forced into a triangle pattern!
      const pts = [[200, 520], [380, 280], [560, 520], [320, 410], [450, 430], [280, 620], [500, 610]];
      drawDoodlePerson(g, 190, 700, 1.35, t, 'think', m);
      dPoly(g, [pts[0], pts[1], pts[2]], 'rgba(255,200,90,0.12)', 4.5, 940, m.acc);
      pts.forEach((p, i) => dOval(g, p[0], p[1], 11 + Math.sin(t * 3 + i) * 3, 11, i < 3 ? m.acc : m.acc2, 3, 950 + i, m.ink));
    } else {
      // Club / Pop / Dawn Outro iconic hills + floating 2D Exotic lantern/eye
      dPoly(g, [[0, 740], [380, 640], [790, 720], [1260, 650], [1920, 730], [1920, 1080], [0, 1080]], m.ground, 4, 980, m.ink);
      drawDoodleEye(g, 390, 500, 76, t, m.ink, m.acc, 1.1);
    }
  }

  // Draw the curated archival evidence photo INSIDE an animated 2D Exotic Frame (NEVER fullscreen!)
  function drawEvidenceProp(g, shot, m, t, localT, shotDur) {
    const fn = shot.asset;
    const img = fn && root.ASSETS ? root.ASSETS[fn] : null;
    if (!img) return;

    const p = clamp(localT / Math.max(0.5, shotDur), 0, 1);
    const enter = easeOutBack(clamp(localT / 0.55, 0, 1));
    const sway = Math.sin(t * 1.45 + (shot.id || 0)) * 0.018;
    const floatY = Math.sin(t * 2.1 + (shot.id || 0)) * 7;

    // Right-stage evidence anchor zone (in 1920x1080, left column holds kinetic poster/diorama, right column showcases interactive framed evidence!)
    const cx = 1365, cy = 495 + floatY;
    const ftype = shot.frameType || 'corkboard';

    g.save();
    g.translate(cx, cy);
    g.scale(enter, enter);
    g.rotate(sway);

    let boxW = 640, boxH = 470;
    if (ftype === 'phone') {
      boxW = 370; boxH = 610;
      dRoundRect(g, -boxW / 2 - 22, -boxH / 2 - 44, boxW + 44, boxH + 92, 40, '#141418', m.acc, 5);
      dRoundRect(g, -38, -boxH / 2 - 26, 76, 8, 4, '#2d2d35', null, 0);
    } else if (ftype === 'parchment') {
      boxW = 630; boxH = 490;
      dPoly(g, [
        [-boxW / 2 - 28, -boxH / 2 - 22], [boxW / 2 + 24, -boxH / 2 - 14],
        [boxW / 2 + 30, boxH / 2 + 20], [-boxW / 2 - 22, boxH / 2 + 26]
      ], '#ead8b4', 5, 110 + (shot.id || 0), '#3b2c1d');
    } else if (ftype === 'cia_dossier') {
      boxW = 610; boxH = 475;
      // Manila tab folder
      dPoly(g, [[-boxW / 2 - 24, -boxH / 2 - 48], [-80, -boxH / 2 - 48], [-50, -boxH / 2 - 18], [boxW / 2 + 24, -boxH / 2 - 18], [boxW / 2 + 24, boxH / 2 + 24], [-boxW / 2 - 24, boxH / 2 + 24]], '#d7bd8e', 5, 120, '#3a2a1a');
      g.fillStyle = '#7f1d1d'; g.font = '800 18px JetBrainsMono'; g.textAlign = 'left';
      g.fillText('CIA-FOIA // MK-ARCHIVE', -boxW / 2, -boxH / 2 - 26);
    } else if (ftype === 'stage_monitor') {
      boxW = 680; boxH = 445;
      dRoundRect(g, -boxW / 2 - 22, -boxH / 2 - 22, boxW + 44, boxH + 62, 18, '#171722', m.acc2, 5);
      // Flashing REC light
      if (Math.floor(t * 2) % 2 === 0) {
        dOval(g, boxW / 2 - 58, -boxH / 2 + 22, 8, 8, '#ef4444', 0, 1, '#ef4444');
      }
      g.fillStyle = '#00f5d4'; g.font = '700 16px JetBrainsMono'; g.textAlign = 'left';
      g.fillText('CAM-04 // ZOOM ANALYSIS', -boxW / 2 + 12, boxH / 2 + 24);
    } else if (ftype === 'currency_lab') {
      boxW = 610; boxH = 485;
      dRect(g, -boxW / 2 - 22, -boxH / 2 - 22, boxW + 44, boxH + 62, '#edf3ea', 5, 130, m.ink);
    } else {
      // Corkboard polaroid / museum portrait frame with pushpins & red clue thread!
      boxW = 630; boxH = 470;
      // Drop shadow
      dRoundRect(g, -boxW / 2 - 10, -boxH / 2 - 6, boxW + 32, boxH + 74, 8, 'rgba(0,0,0,0.28)', null, 0);
      // Frame mat
      dRect(g, -boxW / 2 - 20, -boxH / 2 - 20, boxW + 40, boxH + 74, ftype === 'portrait_frame' ? '#e7d7b9' : '#faf7f0', 5, 140 + (shot.id || 0), m.ink);
      // Brass/red pushpin + red yarn thread leading left to hero!
      dLine(g, [[0, -boxH / 2 - 14], [-580, -boxH / 2 - 70]], 3.5, '#dc2626', 145);
      dOval(g, 0, -boxH / 2 - 14, 13, 13, '#dc2626', 3, 146, m.ink);
    }

    // Clip inner photo box & apply smooth Ken Burns crop inside frame
    g.save();
    g.beginPath(); g.rect(-boxW / 2, -boxH / 2, boxW, boxH); g.clip();
    const kbScale = 1.03 + 0.09 * p;
    const scaleBase = Math.max(boxW / img.width, boxH / img.height) * kbScale;
    const dw = img.width * scaleBase, dh = img.height * scaleBase;
    const panX = Math.sin(p * Math.PI) * 14, panY = (p - 0.5) * -16;
    g.drawImage(img, -dw / 2 + panX, -dh / 2 + panY, dw, dh);

    // Subtle film-scan / redaction bar or lens highlight inside photo
    if (ftype === 'stage_monitor' || ftype === 'cyber_hud') {
      const scanY = -boxH / 2 + ((t * 140) % boxH);
      g.fillStyle = 'rgba(0,245,212,0.16)';
      g.fillRect(-boxW / 2, scanY, boxW, 6);
    }
    if (shot.focusCircle) {
      // Animated hand-drawn red forensics loop highlighting clue!
      const prog = easeOutCubic(clamp((localT - 0.4) / 0.8, 0, 1));
      g.strokeStyle = '#ff2a55'; g.lineWidth = 6;
      g.beginPath();
      g.arc(shot.focusCircle[0] * boxW, shot.focusCircle[1] * boxH, shot.focusCircle[2] || 75, 0, Math.PI * 2 * prog);
      g.stroke();
    }
    g.restore();

    // Inner photo border
    dRect(g, -boxW / 2, -boxH / 2, boxW, boxH, null, 3.5, 160 + (shot.id || 0), m.ink);

    // Handwritten archival label below photo inside mat
    if (shot.evidenceTag && ftype !== 'stage_monitor' && ftype !== 'phone') {
      g.fillStyle = '#241a16'; g.font = '700 22px JetBrainsMono'; g.textAlign = 'center';
      g.fillText(shot.evidenceTag, 0, boxH / 2 + 34);
    }

    // Animated Red Stamp (VERIFIED FACT / MYTH / BANNED / DECLASSIFIED)
    if (shot.stamp) {
      const stP = easeOutBack(clamp((localT - 0.55) / 0.35, 0, 1));
      if (stP > 0.05) {
        g.save();
        g.translate(boxW / 2 - 95, -boxH / 2 + 64);
        g.rotate(-0.18);
        g.scale(stP, stP);
        const isFact = /FACT|REAL|DOC|RECORD/i.test(shot.stamp);
        const sCol = isFact ? '#15803d' : '#dc2626';
        dRoundRect(g, -110, -24, 220, 48, 8, 'rgba(255,250,240,0.92)', sCol, 4);
        g.fillStyle = sCol; g.font = '800 21px InterT'; g.textAlign = 'center'; g.textBaseline = 'middle';
        g.fillText(shot.stamp, 0, 1);
        g.restore();
      }
    }
    g.restore();
  }

  // 7 Expressive 2D Exotic Kinetic Headline Styles on Left Stage!
  function drawKineticHeadline(g, shot, m, t, localT) {
    const title = shot.headline || '';
    const sub = shot.subline || '';
    if (!title && !sub) return;
    const style = shot.fontStyle || 'poster';
    const enter = easeOutBack(clamp(localT / 0.45, 0, 1));
    const hx = 105, hy = 250;

    g.save();
    g.globalAlpha = clamp(localT / 0.28, 0, 1);

    if (style === 'tiles') {
      // Tilted paper tile badges!
      const words = title.split(' ');
      let tx = hx, ty = hy;
      words.forEach((w, idx) => {
        const wP = easeOutBack(clamp((localT - idx * 0.08) / 0.35, 0, 1));
        g.save();
        g.font = '800 48px InterT';
        const tw = g.measureText(w).width + 38;
        if (tx + tw > 880) { tx = hx; ty += 80; }
        g.translate(tx + tw / 2, ty + 32);
        g.rotate((idx % 2 === 0 ? -0.045 : 0.045) + Math.sin(t * 2 + idx) * 0.015);
        g.scale(wP, wP);
        dRoundRect(g, -tw / 2, -32, tw, 64, 12, idx % 2 === 0 ? m.acc : m.paper, m.ink, 4);
        g.fillStyle = idx % 2 === 0 ? '#ffffff' : m.ink;
        g.textAlign = 'center'; g.textBaseline = 'middle';
        g.fillText(w, 0, 2);
        g.restore();
        tx += tw + 14;
      });
    } else if (style === 'chalk' || style === 'sketch') {
      const jitterX = Math.sin(Math.floor(t * 8) * 1.7) * 1.4;
      g.translate(hx + jitterX, hy + 40);
      g.font = style === 'sketch' ? '700 58px Pixel' : '800 58px InterT';
      g.textAlign = 'left';
      g.strokeStyle = m.acc; g.lineWidth = 5;
      g.strokeText(title, 0, 0, 860);
      g.fillStyle = m.ink;
      g.fillText(title, 0, 0, 860);
      // Hand-drawn scribble underline
      const uw = Math.min(720, g.measureText(title).width) * clamp(enter, 0, 1);
      dLine(g, [[0, 18], [uw, 16]], 5, m.acc2, 501 + Math.floor(t * 4) % 3);
    } else if (style === 'retro' || style === 'marker') {
      g.translate(hx, hy + 42);
      g.font = style === 'retro' ? '700 62px Pixel' : '800 62px InterT';
      g.textAlign = 'left';
      const offset = 5 * enter;
      g.fillStyle = m.acc; g.fillText(title, offset, offset, 860);
      g.fillStyle = m.acc2; g.fillText(title, -offset * 0.4, -offset * 0.4, 860);
      g.fillStyle = m.ink; g.fillText(title, 0, 0, 860);
    } else if (style === 'dreamy') {
      g.translate(hx, hy + 42);
      g.font = '700 58px Lora'; g.textAlign = 'left';
      g.shadowColor = m.acc2; g.shadowBlur = 24;
      g.fillStyle = m.ink; g.fillText(title, 0, Math.sin(t * 2.2) * 5, 860);
    } else {
      // 'poster': High-impact block with thick contrast outline
      g.translate(hx, hy + 42);
      g.scale(0.92 + 0.08 * enter, 0.92 + 0.08 * enter);
      g.font = '800 62px InterT'; g.textAlign = 'left';
      g.lineWidth = 10; g.strokeStyle = m.light ? '#ffffff' : '#09090d';
      g.strokeText(title, 0, 0, 860);
      g.fillStyle = m.ink; g.fillText(title, 0, 0, 860);
    }

    // Crisp subline callout tag beneath kinetic headline
    if (sub) {
      const subY = style === 'tiles' ? hy + 178 : hy + 112;
      g.font = '700 28px NotoSansDevanagari, Poppins';
      const sw = Math.min(820, g.measureText(sub).width + 38);
      dRoundRect(g, hx, subY - 24, sw, 46, 10, m.light ? 'rgba(255,255,255,0.82)' : 'rgba(15,15,24,0.72)', m.acc2, 2.5);
      g.fillStyle = m.acc2; g.textAlign = 'left'; g.textBaseline = 'middle';
      g.fillText(sub, hx + 18, subY, sw - 32);
    }

    // Key Fact / Bullet Point Box on bottom-left (fills scene dynamically without cluttering center!)
    if (shot.factNote) {
      const fAlpha = clamp((localT - 0.35) / 0.45, 0, 1);
      g.save();
      g.globalAlpha = fAlpha;
      const fy = 740;
      dRoundRect(g, hx, fy, 740, 118, 16, m.light ? 'rgba(255,252,244,0.88)' : 'rgba(18,16,30,0.80)', m.acc, 3);
      g.fillStyle = m.acc; g.font = '800 18px JetBrainsMono'; g.textAlign = 'left';
      g.fillText(shot.factTag || 'KEY CONTEXT', hx + 22, fy + 30);
      g.fillStyle = m.ink; g.font = '600 25px NotoSansDevanagari, Poppins';
      g.fillText(shot.factNote, hx + 22, fy + 76, 695);
      g.restore();
    }
    g.restore();
  }

  // Top Header Chapter Bar & Corner-Hopping @HARDTORELATE Handle Watermark
  function drawChrome(g, shot, m, t) {
    // Top-left Chapter Pill
    g.save();
    const label = shot.chapter || 'THE ILLUMINATI ARCHIVES';
    g.font = '700 21px JetBrainsMono, NotoSansDevanagari';
    const pw = Math.min(720, g.measureText(label).width + 44);
    dRoundRect(g, 48, 36, pw, 44, 22, m.light ? 'rgba(255,252,245,0.86)' : 'rgba(12,12,20,0.78)', m.acc, 2.5);
    g.fillStyle = m.acc;
    g.beginPath(); g.arc(72, 58, 6, 0, Math.PI * 2); g.fill();
    g.fillStyle = m.ink; g.textAlign = 'left'; g.textBaseline = 'middle';
    g.fillText(label, 90, 58);

    // Top-right Mode Badge (FACT CHECK STATUS)
    const status = shot.statusLabel || 'EVIDENCE FILE';
    const sw = Math.max(220, g.measureText(status).width + 40);
    const isVerified = /DOCUMENTED|REAL|HISTORICAL|FACT/i.test(status);
    const bCol = isVerified ? '#16a34a' : (/MYTH|HOAX|FALSE/i.test(status) ? '#dc2626' : m.acc2);
    dRoundRect(g, W - sw - 48, 36, sw, 44, 22, bCol, m.ink, 2.5);
    g.fillStyle = '#ffffff'; g.textAlign = 'center'; g.font = '800 19px InterT';
    g.fillText(status, W - sw / 2 - 48, 58);
    g.restore();

    // 2D Exotic Corner-Hopping @HARDTORELATE Watermark (hops subtly away from bottom caption center!)
    const corners = [
      [W - 48, H - 36, 'right'],
      [48, H - 36, 'left'],
      [W - 48, 114, 'right'],
      [48, 114, 'left'],
    ];
    const hopIdx = Math.floor(t / 16) % corners.length;
    const [wx, wy, align] = corners[hopIdx];
    g.save();
    g.globalAlpha = 0.62;
    g.fillStyle = m.ink; g.font = '800 22px JetBrainsMono'; g.textAlign = align; g.textBaseline = 'middle';
    g.fillText('@HARDTORELATE', wx, wy);
    g.restore();
  }

  // Word-synced bilingual subtitle pill at bottom center
  function drawCaptions(g, activeLine, activeWords, m, t) {
    if (!activeLine || !activeWords.length) return;
    // Show sliding window of max 10 words around currently spoken word so subtitles stay punchy & crisp!
    let curIdx = activeWords.findIndex(w => t >= w.start && t <= w.end + 0.08);
    if (curIdx < 0) {
      curIdx = activeWords.reduce((best, w, i) => (t >= w.start ? i : best), 0);
    }
    const winSize = 10;
    const pageIdx = Math.floor(curIdx / winSize);
    const slice = activeWords.slice(pageIdx * winSize, (pageIdx + 1) * winSize);
    if (!slice.length) return;

    g.save();
    g.font = '700 34px NotoSansDevanagari, Poppins';
    const gap = 14;
    const widths = slice.map(w => g.measureText(w.w).width);
    const totalW = widths.reduce((a, b) => a + b, 0) + gap * (slice.length - 1);
    const pillW = Math.min(W - 360, totalW + 64);
    const pillH = 74;
    const px = (W - pillW) / 2, py = H - 110;

    dRoundRect(g, px, py, pillW, pillH, 18, 'rgba(12, 12, 18, 0.84)', m.acc, 2.5);

    // Clip and render words centered with glowing active word highlight
    let wx = W / 2 - Math.min(totalW, pillW - 44) / 2;
    const scaleX = totalW > pillW - 44 ? (pillW - 44) / totalW : 1;
    g.translate(W / 2, py + pillH / 2 + 2);
    g.scale(scaleX, 1);
    g.textBaseline = 'middle'; g.textAlign = 'left';
    let curX = -totalW / 2;
    slice.forEach((w, idx) => {
      const ww = widths[idx];
      const isActive = t >= w.start && t <= w.end + 0.08;
      const isSpoken = t >= w.start;
      g.fillStyle = isActive ? '#ffd166' : (isSpoken ? '#ffffff' : 'rgba(255,255,255,0.68)');
      if (isActive) {
        g.save();
        g.fillStyle = 'rgba(255, 77, 109, 0.36)';
        dRoundRect(g, curX - 6, -24, ww + 12, 46, 8, 'rgba(255,77,109,0.40)', null, 0);
        g.restore();
        g.fillStyle = '#ffd166';
      }
      g.fillText(w.w, curX, 0);
      curX += ww + gap;
    });
    g.restore();
  }

  function applyPostAndGrain(g, t, m, isOutro, outroProgress) {
    // Film grain overlay
    g.save();
    g.globalAlpha = m.light ? 0.14 : 0.22;
    const pat = g.createPattern(grainCv, 'repeat');
    if (pat) {
      g.fillStyle = pat;
      g.translate(((t * 37) % 64), ((t * 23) % 64));
      g.fillRect(-64, -64, W + 128, H + 128);
    }
    g.restore();

    // Subtle cinema vignette
    const vg = g.createRadialGradient(W / 2, H / 2, H * 0.38, W / 2, H / 2, W * 0.65);
    vg.addColorStop(0, 'rgba(0,0,0,0)');
    vg.addColorStop(1, isOutro ? `rgba(8,6,14,${0.45 + 0.35 * outroProgress})` : 'rgba(8,6,14,0.34)');
    g.fillStyle = vg; g.fillRect(0, 0, W, H);
  }

  root.EXOTIC2D = {
    MOODS,
    drawBiome,
    drawEvidenceProp,
    drawKineticHeadline,
    drawChrome,
    drawCaptions,
    applyPostAndGrain,
    dRoundRect,
    drawDoodleEye,
    clamp,
    easeOutBack,
  };
})(window);
