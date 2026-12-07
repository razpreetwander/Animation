const SHOTS = [];
const LT = (i, fb) => (typeof LINES !== 'undefined' && LINES[i]) ? LINES[i].start : fb;
const END_ALL = (typeof LINES !== 'undefined' && LINES.length) ? LINES[LINES.length - 1].end + 0.8 : 52.0;

function drawMapScroll(ctx, x, y, sc, flipRed = 0, t = 0) {
  ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc);
  rrect(ctx, -170, -120, 340, 240, 18);
  fillStroke(ctx, flipRed > 0.5 ? '#ffe7d4' : '#f5e2ba', 7);
  if (flipRed <= 0.5) {
    ctx.beginPath(); ctx.moveTo(-110, -50); ctx.bezierCurveTo(-40, 40, 30, -70, 95, 20);
    ctx.strokeStyle = '#9a6432'; ctx.lineWidth = 6; ctx.setLineDash([12, 10]); ctx.stroke(); ctx.setLineDash([]);
    ctx.lineWidth = 10; ctx.strokeStyle = '#d9312b';
    line(ctx, 78, 2, 112, 36, 10, '#d9312b');
    line(ctx, 112, 2, 78, 36, 10, '#d9312b');
    text(ctx, 'NO MAP MATCH', 0, -82, 24, '#7a451c', INK, 0, 'Poppins', 700);
  } else {
    text(ctx, 'FAMILY SECRET', 0, -40, 30, '#b91c1c', INK, 0, 'Poppins', 700);
    text(ctx, 'FIND THE GATE', 0, 25, 24, '#222', INK, 0, 'Poppins', 700);
  }
  ctx.restore();
}

// SHOT 0 (Lines 0..3): Grandpa attic wardrobe + map discovery & secret note
SHOTS.push({
  start: 0.0,
  end: LT(4, 18.0),
  tr: 'whip',
  draw(ctx, lt, t) {
    const grad = ctx.createLinearGradient(0, 0, 0, H);
    grad.addColorStop(0, '#4f3a2a'); grad.addColorStop(1, '#261a14');
    ctx.fillStyle = grad; ctx.fillRect(0, 0, W, H);
    // Warm sunlit attic planks
    ctx.fillStyle = '#38251a'; ctx.fillRect(0, 1340, W, 580);
    line(ctx, 0, 1340, W, 1340, 7, INK);
    // Wardrobe open cabinet on left
    rrect(ctx, 90, 560, 380, 780, 16); fillStroke(ctx, '#6b4228', 8);
    rrect(ctx, 135, 620, 290, 660, 10); fillStroke(ctx, '#331d12', 6);
    // Hero examining grandpa map
    const flipNote = clamp((t - LT(2, 9.0)) * 2.5);
    drawStick(ctx, {
      x: 680, y: 1340, s: 470, flip: -1, cols: PAL.red, vest: '#5b3921', hat: 'bandana',
      face: { eyes: flipNote > 0.5 ? 'wide' : 'normal', mouth: flipNote > 0.5 ? 'o' : 'flat', browUp: flipNote, pupil: 0.36 },
      arms: { L: [0.95, -1.2], R: [1.1, -1.35] },
    });
    drawMapScroll(ctx, 510, 820 + Math.sin(t * 2.5) * 10, 1.15, flipNote, t);
    if (flipNote > 0.4) sparkle(ctx, 355, 710, 42 * Math.abs(Math.sin(t * 4)), 0.9);
  }
});

// SHOT 1 (Lines 4..5): 3 friends trekking up jagged mountain canyon
SHOTS.push({
  start: LT(4, 18.0),
  end: LT(6, 27.5),
  tr: 'whip',
  draw(ctx, lt, t) {
    const sky = ctx.createLinearGradient(0, 0, 0, 1400);
    sky.addColorStop(0, '#58b4e8'); sky.addColorStop(1, '#cdebf8');
    ctx.fillStyle = sky; ctx.fillRect(0, 0, W, H);
    drawCloud(ctx, 220 + lt * 16, 260, 120, 1);
    drawCloud(ctx, 820 - lt * 12, 390, 95, 2);
    // Layered mountain ridges
    path(ctx, [[0, 1200], [260, 620], [540, 950], [820, 540], [1080, 1100], [1080, 1920], [0, 1920]]);
    fillStroke(ctx, '#4f6d8a', 6);
    path(ctx, [[0, 1340], [340, 980], [720, 1180], [1080, 860], [1080, 1920], [0, 1920]]);
    fillStroke(ctx, '#6c8754', 6);
    // Secret mountain stone door looms on right as Shot progresses
    const doorX = lerp(1240, 835, easeOut(clamp(lt / 4.5)));
    rrect(ctx, doorX - 150, 740, 320, 620, 26); fillStroke(ctx, '#585c68', 8);
    line(ctx, doorX + 10, 740, doorX + 10, 1360, 6, INK);
    circle(ctx, doorX - 30, 1060, 24); fillStroke(ctx, '#ffd24a', 5);
    // Ground road
    ctx.fillStyle = '#5c4b3c'; ctx.fillRect(0, 1350, W, 570);
    line(ctx, 0, 1350, W, 1350, 7, INK);
    const walk = Math.sin(t * 9);
    const gangX = lerp(-80, 340, easeOut(clamp(lt / 3.5)));
    drawStick(ctx, { x: gangX - 130, y: 1350, s: 330, cols: PAL.yellow, hat: 'sailor', legs: { L: [walk * 0.4, 0.2], R: [-walk * 0.4, 0.2] }, face: { mouth: 'grin' } });
    drawStick(ctx, { x: gangX + 20, y: 1350, s: 345, cols: PAL.blue, hat: 'bandana', hatCol: '#2458b8', legs: { L: [-walk * 0.45, 0.2], R: [walk * 0.45, 0.2] }, face: { mouth: 'o' } });
    drawStick(ctx, { x: gangX + 170, y: 1350, s: 375, cols: PAL.red, hat: 'bandana', legs: { L: [walk * 0.5, 0.2], R: [-walk * 0.5, 0.2] }, face: { mouth: 'smile', look: [0.6, -0.2] } });
  }
});

// SHOT 2 (Line 6..7): Vault opens -> Gold coins & chest cavern!
SHOTS.push({
  start: LT(6, 27.5),
  end: LT(8, 36.5),
  tr: 'whip',
  draw(ctx, lt, t) {
    const cave = ctx.createRadialGradient(540, 920, 90, 540, 920, 960);
    cave.addColorStop(0, '#5c3c18'); cave.addColorStop(1, '#18101c');
    ctx.fillStyle = cave; ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = '#2d2028'; ctx.fillRect(0, 1340, W, 580);
    line(ctx, 0, 1340, W, 1340, 7, INK);
    // Gold mounds
    for (let i = 0; i < 16; i++) {
      const gx = 150 + i * 52, gy = 1320 - Math.sin((i / 15) * Math.PI) * 95;
      circle(ctx, gx, gy, 28); fillStroke(ctx, '#f2c230', 4);
    }
    const open = clamp(lt * 1.4);
    drawChest(ctx, 540, 1340, 1.35, open);
    for (let k = 0; k < 7; k++) {
      const sx = 240 + k * 105, sy = 900 + Math.sin(t * 3 + k) * 35;
      sparkle(ctx, sx, sy, 26 + Math.sin(t * 5 + k) * 8, 0.9);
    }
    drawStick(ctx, { x: 205, y: 1340, s: 360, cols: PAL.yellow, hat: 'sailor', arms: POSE.handsUp.arms, face: { eyes: 'happy', mouth: 'grin' }, bob: Math.abs(Math.sin(t * 8)) * -0.05 });
    drawStick(ctx, { x: 875, y: 1340, s: 360, flip: -1, cols: PAL.blue, hat: 'bandana', hatCol: '#2458b8', arms: POSE.handsUp.arms, face: { eyes: 'happy', mouth: 'grin' }, bob: Math.abs(Math.cos(t * 8)) * -0.05 });
  }
});

// SHOT 3 (Line 8..9): Iron Box & 1940s Photo Reveal!
SHOTS.push({
  start: LT(8, 36.5),
  end: LT(10, 46.0),
  tr: 'whip',
  draw(ctx, lt, t) {
    ctx.fillStyle = '#120f1c'; ctx.fillRect(0, 0, W, H);
    const glow = ctx.createRadialGradient(540, 780, 40, 540, 780, 560);
    glow.addColorStop(0, 'rgba(230, 185, 110, 0.34)'); glow.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = glow; ctx.fillRect(0, 0, W, H);
    // Pedestal + iron box bottom
    rrect(ctx, 370, 1190, 340, 210, 16); fillStroke(ctx, '#4b5563', 8);
    text(ctx, 'IRON BOX', 540, 1295, 34, '#e5e7eb', INK, 0, 'Poppins', 700);
    // Giant 1940s photo card zooming in
    const zoom = lerp(0.75, 1.08, easeOut(clamp((lt - 1.2) / 2.2)));
    ctx.save(); ctx.translate(540, 760); ctx.scale(zoom, zoom);
    rrect(ctx, -310, -230, 620, 460, 20); fillStroke(ctx, '#e2c99d', 8);
    rrect(ctx, -280, -195, 560, 350, 10); fillStroke(ctx, '#382a1e', 4);
    // 4 historical people silhouettes — figure #3 highlights YOUR EXACT FACE!
    for (let i = 0; i < 4; i++) {
      const px = -195 + i * 130;
      circle(ctx, px, -35, 36); fillStroke(ctx, i === 2 ? '#fff4da' : '#b89f74', 4);
      rrect(ctx, px - 28, 8, 56, 95, 16); fillStroke(ctx, i === 2 ? '#e0392f' : '#6c5339', 4);
    }
    // Red target circle around #3 (YOU)
    ctx.beginPath(); ctx.arc(65, -35, 58, 0, TAU);
    ctx.lineWidth = 7; ctx.strokeStyle = '#ff3b3b'; ctx.stroke();
    text(ctx, 'GRANDPA + 3 OTHERS (1940)', 0, 202, 26, '#432d18', INK, 0, 'Poppins', 700);
    ctx.restore();
    // Hero stunned face in foreground bottom-right
    drawStick(ctx, { x: 875, y: 1460, s: 330, flip: -1, cols: PAL.red, hat: 'bandana', face: { eyes: 'wide', mouth: 'o', pupil: 0.22, browUp: 1 } });
    sweat(ctx, 975, 1140 + (t * 80) % 40, 26, 0.9);
  }
});

// SHOT 4 (Line 10..End): "1 OF 4 STILL ALIVE" Crimson Note & CTA
SHOTS.push({
  start: LT(10, 46.0),
  end: END_ALL,
  tr: 'none',
  draw(ctx, lt, t) {
    ctx.fillStyle = '#0e0b16'; ctx.fillRect(0, 0, W, H);
    const pulse = 0.25 + 0.15 * Math.sin(t * 7);
    const g = ctx.createRadialGradient(540, 760, 60, 540, 760, 650);
    g.addColorStop(0, `rgba(220, 38, 38, ${pulse})`); g.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    burst(ctx, 540, 660, 320, 14, '#ff4040', 9, 0.72);
    rrect(ctx, 130, 470, 820, 380, 28); fillStroke(ctx, '#181822', 8);
    text(ctx, '"1 OF THEM IS', 540, 595, 58, '#ffffff', INK, 0, 'Poppins', 700);
    text(ctx, 'STILL ALIVE!"', 540, 685, 68, '#ff4d4d', INK, 0, 'Poppins', 700);
    text(ctx, 'WHO WAS IT? PART 2 -> HARDTORELATE', 540, 785, 29, '#ffd84d', INK, 0, 'Poppins', 700);
    drawStick(ctx, { x: 540, y: 1320, s: 340, sil: '#16111e', eyesGlow: true, face: { eyes: 'half' } });
  }
});
