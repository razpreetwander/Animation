const SHOTS = [];
const LT = (i, fb) => (typeof LINES !== 'undefined' && LINES[i]) ? LINES[i].start : fb;
const END_ALL = (typeof LINES !== 'undefined' && LINES.length) ? LINES[LINES.length - 1].end + 0.8 : 54.0;

function hudTag(ctx, num, label, accent = '#ffd84d') {
  ctx.save();
  rrect(ctx, 64, 150, 440, 56, 28);
  fillStroke(ctx, 'rgba(10,12,24,0.85)', 3, accent);
  text(ctx, `WORLD ${num}/11 · ${label}`, 284, 179, 24, accent, INK, 0, 'Poppins', 700);
  ctx.restore();
}

// WORLD 01/11: DAN KOE MONOCHROME LINE TREE (Line 0)
SHOTS.push({
  start: 0.0, end: LT(1, 5.0), tr: 'whip',
  draw(ctx, lt, t) {
    ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
    ctx.strokeStyle = '#fff'; ctx.lineCap = 'round';
    const branch = (x, y, a, len, d) => {
      if (d > 5) return;
      const p = clamp((lt - d * 0.32) * 2.5);
      if (p <= 0) return;
      const x2 = x + Math.sin(a) * len * p, y2 = y - Math.cos(a) * len * p;
      line(ctx, x, y, x2, y2, Math.max(1.5, 6 - d), '#fff');
      branch(x2, y2, a - 0.34, len * 0.78, d + 1);
      branch(x2, y2, a + 0.34, len * 0.78, d + 1);
    };
    branch(540, 1240, 0, 220, 0);
    circle(ctx, 540, 1240 - clamp(lt / 2) * 320, 16); ctx.fillStyle = '#fff'; ctx.fill();
    hudTag(ctx, '01', 'DAN KOE LINE ART', '#ffffff');
  }
});

// WORLD 02/11: MINIMALISTIC GRAPHICS STAIRS + ORBIT (Line 1)
SHOTS.push({
  start: LT(1, 5.0), end: LT(2, 10.0), tr: 'whip',
  draw(ctx, lt, t) {
    ctx.fillStyle = '#070709'; ctx.fillRect(0, 0, W, H);
    const n = 5, stepW = 110;
    for (let k = 0; k < n; k++) {
      const bx = 200 + k * 145, by = 1220 - k * 155;
      rrect(ctx, bx - stepW / 2, by, stepW, 1000, 8);
      fillStroke(ctx, null, 3.5, '#fff');
    }
    const prog = clamp(lt / 3.0) * (n - 1);
    const ki = Math.min(n - 2, Math.floor(prog)), kf_ = prog - ki;
    const x = lerp(200 + ki * 145, 200 + (ki + 1) * 145, kf_);
    const y = lerp(1220 - ki * 155, 1220 - (ki + 1) * 155, kf_) - 32 - Math.sin(kf_ * Math.PI) * 115;
    circle(ctx, x, y, 28); ctx.fillStyle = '#fff'; ctx.fill();
    ctx.save(); ctx.strokeStyle = '#fff'; ctx.lineWidth = 3; ctx.setLineDash([8, 10]);
    circle(ctx, 780, 560, 130); ctx.stroke(); ctx.restore();
    hudTag(ctx, '02', 'MINIMALIST STEPS', '#e2e8f0');
  }
});

// WORLD 03/11: SWISS GRAPH EXPONENTIAL BREAKDOWN (Line 2)
SHOTS.push({
  start: LT(2, 10.0), end: LT(3, 15.0), tr: 'whip',
  draw(ctx, lt, t) {
    ctx.fillStyle = '#fafafa'; ctx.fillRect(0, 0, W, H);
    ctx.strokeStyle = 'rgba(0,0,0,0.08)'; ctx.lineWidth = 2;
    for (let y = 500; y <= 1300; y += 160) line(ctx, 90, y, 990, y, 2, 'rgba(0,0,0,0.08)');
    const p = clamp(lt / 2.8);
    ctx.beginPath(); ctx.moveTo(100, 1240);
    for (let k = 0; k <= 30 * p; k++) {
      const u = k / 30;
      ctx.lineTo(100 + u * 860, 1240 - Math.pow(u, 2.4) * 740);
    }
    ctx.strokeStyle = '#111'; ctx.lineWidth = 11; ctx.stroke();
    const tx = 100 + p * 860, ty = 1240 - Math.pow(p, 2.4) * 740;
    circle(ctx, tx, ty, 18); ctx.fillStyle = '#ef4444'; ctx.fill();
    text(ctx, `$${Math.round(Math.pow(p, 2) * 900)}M+`, 540, 380, 124, '#111', INK, 0, 'Poppins', 700);
    hudTag(ctx, '03', 'GRAPH TELEMETRY', '#38bdf8');
  }
});

// WORLD 04/11: 3D ISOMETRIC MAP ROUTE CITY (Line 3)
SHOTS.push({
  start: LT(3, 15.0), end: LT(4, 20.0), tr: 'whip',
  draw(ctx, lt, t) {
    ctx.fillStyle = '#eef0f1'; ctx.fillRect(0, 0, W, H);
    // Green park & curving blue river
    ctx.fillStyle = '#cde6cf'; ctx.fillRect(100, 420, 320, 260); ctx.fillRect(640, 860, 340, 320);
    ctx.strokeStyle = '#99cde4'; ctx.lineWidth = 48;
    ctx.beginPath(); ctx.moveTo(0, 620); ctx.bezierCurveTo(360, 520, 720, 780, 1080, 640); ctx.stroke();
    // Isometric white building roofs
    [[140, 760, 180, 140], [420, 460, 220, 160], [660, 440, 240, 190], [220, 960, 210, 170]].forEach(([bx, by, bw, bh]) => {
      ctx.fillStyle = '#d1d5db'; ctx.fillRect(bx + 18, by + 24, bw, bh);
      ctx.fillStyle = '#ffffff'; ctx.fillRect(bx, by, bw, bh);
    });
    // Animated blue GPS route + red pin
    const rp = clamp(lt / 2.6);
    ctx.strokeStyle = '#2f7cf6'; ctx.lineWidth = 16; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(220, 1180);
    if (rp > 0.3) ctx.lineTo(540, 1180);
    if (rp > 0.6) ctx.lineTo(540, 780);
    if (rp > 0.8) ctx.lineTo(800, 780);
    ctx.stroke();
    circle(ctx, 800, 720 - Math.abs(Math.sin(t * 6)) * 22, 34); fillStroke(ctx, '#ef4444', 6);
    hudTag(ctx, '04', 'MAP ROUTE GPS', '#2f7cf6');
  }
});

// WORLD 05/11: KURZGESAGT COSMIC FLAT PLANETS (Line 4)
SHOTS.push({
  start: LT(4, 20.0), end: LT(5, 25.0), tr: 'whip',
  draw(ctx, lt, t) {
    const g = ctx.createRadialGradient(540, 760, 60, 540, 760, 880);
    g.addColorStop(0, '#321f7a'); g.addColorStop(1, '#0b0829');
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    for (let i = 0; i < 45; i++) {
      circle(ctx, (i * 197) % W, (i * 313) % H, (i % 3) + 2);
      ctx.fillStyle = '#e0dcff'; ctx.fill();
    }
    // Saturn-like flat vector ringed planet + glow
    circle(ctx, 540, 780, 220); ctx.fillStyle = '#3aa0ff'; ctx.fill();
    ctx.save(); ctx.beginPath(); ctx.arc(540, 780, 220, 0, TAU); ctx.clip();
    ctx.fillStyle = '#3cf2a0'; ellipse(ctx, 470, 720, 95, 65); ctx.fill();
    ctx.fillStyle = '#15104a'; ellipse(ctx, 430, 780, 225, 270); ctx.fill();
    ctx.restore();
    ctx.strokeStyle = '#ffd24a'; ctx.lineWidth = 22;
    ellipse(ctx, 540, 780, 390, 90, -0.25); ctx.stroke();
    hudTag(ctx, '05', 'KURZGESAGT COSMOS', '#3cf2a0');
  }
});

// WORLD 06/11: BREAKDOWN 3D EXPLODED DEVICE LAYERS (Line 5)
SHOTS.push({
  start: LT(5, 25.0), end: LT(6, 30.0), tr: 'whip',
  draw(ctx, lt, t) {
    ctx.fillStyle = '#0d101b'; ctx.fillRect(0, 0, W, H);
    const sep = clamp(lt / 1.8) * 105;
    const cols = ['#1e293b', '#334155', '#0284c7', '#f08a5d', '#94a3b8'];
    const labels = ['COVER GLASS', 'OLED PANEL', 'LOGIC CHIP', 'BATTERY', 'CHASSIS'];
    for (let i = 4; i >= 0; i--) {
      const cy = 580 + i * (45 + sep);
      ctx.save(); ctx.translate(540, cy); ctx.transform(1, -0.22, 0.85, 0.45, 0, 0);
      rrect(ctx, -160, -160, 320, 320, 26); fillStroke(ctx, cols[i], 5, '#e2e8f0');
      ctx.restore();
      line(ctx, 730, cy - 20, 820, cy - 20, 3, '#f08a5d');
      text(ctx, labels[i], 835, cy - 20, 22, '#fff', INK, 0, 'Poppins', 700, 'left');
    }
    hudTag(ctx, '06', '3D BREAKDOWN LAYERS', '#F08A5D');
  }
});

// WORLD 07/11: LOW-POLY PS1 PIXELATED MANOR (Line 6)
SHOTS.push({
  start: LT(6, 30.0), end: LT(7, 35.0), tr: 'whip',
  draw(ctx, lt, t) {
    ctx.fillStyle = '#1f1529'; ctx.fillRect(0, 0, W, H);
    // Deliberately blocky retro pixel grid overlay simulating 360x640 PS1 render
    const ps = 24;
    for (let y = 320; y < 1300; y += ps) for (let x = 140; x < 940; x += ps) {
      const inRoof = y < 600 && Math.abs(x - 540) < (y - 320) * 1.1;
      const inBody = y >= 600 && Math.abs(x - 540) < 300;
      if (inRoof || inBody) {
        const isWin = y > 720 && y < 860 && (Math.abs(x - 390) < 48 || Math.abs(x - 690) < 48);
        ctx.fillStyle = isWin ? (lt < 2.2 ? '#ffb84d' : '#ff2222') : (inRoof ? '#322242' : '#4a3a5e');
        ctx.fillRect(x, y, ps - 2, ps - 2);
      }
    }
    hudTag(ctx, '07', 'LOW-POLY PS1 MANOR', '#fff21a');
  }
});

// WORLD 08/11: MINECRAFT BLOCK-BY-BLOCK VOXEL TOWN (Line 7)
SHOTS.push({
  start: LT(7, 35.0), end: LT(8, 40.0), tr: 'whip',
  draw(ctx, lt, t) {
    ctx.fillStyle = '#0e172a'; ctx.fillRect(0, 0, W, H);
    const bs = 74;
    const rows = [
      [0, '#4c8a38', '#387028'], [1, '#4c8a38', '#387028'],
      [2, '#8b3e33', '#6b2c23'], [3, '#38bdf8', '#0284c7'], [4, '#8b3e33', '#6b2c23'],
    ];
    for (let gx = -3; gx <= 3; gx++) {
      rows.forEach(([ry, cTop, cSide], i) => {
        const bx = 540 + gx * bs, by = 1140 - ry * bs;
        const drop = clamp((lt - (i * 0.25 + (gx + 3) * 0.08)) * 3.5);
        if (drop <= 0) return;
        const yy = by - (1 - drop) * 260;
        rrect(ctx, bx - bs / 2, yy - bs / 2, bs - 4, bs - 4, 6);
        fillStroke(ctx, (ry === 3 && Math.abs(gx) % 2 === 1) ? cTop : (ry === 0 ? cTop : '#8b3e33'), 4, '#111');
      });
    }
    text(ctx, 'VOXEL CODE', 540, 480, 92, '#ffe45c', '#111', 12, 'Poppins', 700);
    hudTag(ctx, '08', 'MINECRAFT VOXELS', '#ffe45c');
  }
});

// WORLD 09/11: BRIGHT CARTOON STICK-FIGURE CREW (Line 8)
SHOTS.push({
  start: LT(8, 40.0), end: LT(9, 44.5), tr: 'whip',
  draw(ctx, lt, t) {
    const sky = ctx.createLinearGradient(0, 0, 0, H);
    sky.addColorStop(0, '#58b4e8'); sky.addColorStop(1, '#d8f0fc');
    ctx.fillStyle = sky; ctx.fillRect(0, 0, W, H);
    drawCloud(ctx, 260, 320, 120, 3); drawCloud(ctx, 820, 420, 100, 4);
    ctx.fillStyle = '#5bb86e'; ctx.fillRect(0, 1300, W, 620); line(ctx, 0, 1300, W, 1300, 7, INK);
    burst(ctx, 540, 860, 260, 12, '#ffd84d', 7, 0.72);
    drawStick(ctx, { x: 310, y: 1300, s: 380, cols: PAL.blue, hat: 'sailor', arms: POSE.handsUp.arms, face: { eyes: 'wide', mouth: 'o' } });
    drawStick(ctx, { x: 760, y: 1300, s: 390, flip: -1, cols: PAL.red, hat: 'bandana', arms: POSE.handsUp.arms, face: { eyes: 'wide', mouth: 'grin' } });
    hudTag(ctx, '09', 'STICK FIGURE WORLD', '#ffffff');
  }
});

// WORLD 10/11: ZACH-D-FILMS 3D STUDIO SKY + RED FORCE RIPPLE (Line 9)
SHOTS.push({
  start: LT(9, 44.5), end: LT(10, 49.0), tr: 'whip',
  draw(ctx, lt, t) {
    const sky = ctx.createLinearGradient(0, 0, 0, H);
    sky.addColorStop(0, '#1e5cb3'); sky.addColorStop(0.55, '#599ee6'); sky.addColorStop(1, '#a2cdf2');
    ctx.fillStyle = sky; ctx.fillRect(0, 0, W, H);
    // Shaded volumetric 3D-look bust figure in studio cobalt rim light
    const cx = 540, cy = 880;
    const grd = ctx.createRadialGradient(cx - 50, cy - 120, 20, cx, cy, 280);
    grd.addColorStop(0, '#ffd4b8'); grd.addColorStop(0.6, '#c78360'); grd.addColorStop(1, '#593322');
    circle(ctx, cx, cy - 230, 105); ctx.fillStyle = grd; ctx.fill();
    rrect(ctx, cx - 150, cy - 105, 300, 380, 90);
    ctx.fillStyle = '#334155'; ctx.fill();
    // Signature concentric RED FORCE RIPPLE overlay!
    for (let k = 0; k < 6; k++) {
      const r = ((lt * 220 + k * 60) % 360) + 20;
      ctx.beginPath(); ctx.arc(cx, cy + 40, r, 0, TAU);
      ctx.strokeStyle = `rgba(255, 38, 38, ${Math.max(0, 1 - r / 380)})`;
      ctx.lineWidth = 10; ctx.stroke();
    }
    hudTag(ctx, '10', 'ZACH 3D RIPPLE', '#ff4d4d');
  }
});

// WORLD 11/11: ALL 11 PORTAL MERGE + @HARDTORELATE CTA (Line 10..End)
SHOTS.push({
  start: LT(10, 49.0), end: END_ALL, tr: 'none',
  draw(ctx, lt, t) {
    ctx.fillStyle = '#070914'; ctx.fillRect(0, 0, W, H);
    // 11-world converging orbit portals
    const cols = ['#fff', '#94a3b8', '#38bdf8', '#2f7cf6', '#3cf2a0', '#F08A5D', '#fff21a', '#ffe45c', '#58b4e8', '#ff4d4d', '#ffd84d'];
    cols.forEach((c, i) => {
      const a = (i / 11) * TAU + t * 0.9;
      const rx = 540 + Math.cos(a) * 320, ry = 820 + Math.sin(a) * 320;
      line(ctx, 540, 820, rx, ry, 4, c);
      circle(ctx, rx, ry, 42); fillStroke(ctx, c, 5, '#070914');
      text(ctx, String(i + 1), rx, ry, 28, '#070914', INK, 0, 'Poppins', 700);
    });
    circle(ctx, 540, 820, 130); fillStroke(ctx, '#0f172a', 8, '#ffd84d');
    text(ctx, '11-IN-1', 540, 795, 52, '#ffd84d', INK, 0, 'Poppins', 700);
    text(ctx, 'SIMULATION', 540, 855, 34, '#ffffff', INK, 0, 'Poppins', 700);
    hudTag(ctx, '11', 'ALL 11 SKILLS MERGED · @HARDTORELATE', '#ffd84d');
  }
});
