// ---------- @luffy.explainer style 2D cartoon characters & island props ----------
const CARTOON_FONT = "'Poppins', 'NotoSansDevanagari', sans-serif";

function cText(ctx, str, x, y, size, fill = '#fff', stroke = INK, sw = 0, weight = 700, align = 'center') {
  ctx.font = `${weight} ${size}px ${CARTOON_FONT}`;
  ctx.textAlign = align;
  ctx.textBaseline = 'middle';
  if (sw > 0) {
    ctx.lineWidth = sw;
    ctx.strokeStyle = stroke;
    ctx.lineJoin = 'round';
    ctx.strokeText(str, x, y);
  }
  ctx.fillStyle = fill;
  ctx.fillText(str, x, y);
}

function drawSunburst(ctx, cx, cy, t, colA = '#1a2748', colB = '#111a33', n = 16, rotSpeed = 0.04) {
  ctx.save();
  ctx.fillStyle = colB;
  ctx.fillRect(-1500, -1500, 4200, 5000);
  ctx.translate(cx, cy);
  ctx.rotate(t * rotSpeed);
  ctx.fillStyle = colA;
  const R = 2800;
  for (let i = 0; i < n; i++) {
    const a0 = (i / n) * TAU;
    const a1 = a0 + (TAU / n) * 0.45;
    ctx.beginPath();
    ctx.moveTo(0, 0);
    ctx.lineTo(Math.cos(a0) * R, Math.sin(a0) * R);
    ctx.lineTo(Math.cos(a1) * R, Math.sin(a1) * R);
    ctx.closePath();
    ctx.fill();
  }
  ctx.restore();
}

function drawNightStars(ctx, t, seed = 17, count = 45) {
  const R = rng(seed);
  ctx.save();
  for (let i = 0; i < count; i++) {
    const x = -200 + R() * 1480;
    const y = -100 + R() * 1150;
    const r = 1.8 + R() * 3.2;
    const tw = 0.35 + 0.65 * Math.abs(Math.sin(t * (1.2 + R() * 2) + i));
    ctx.globalAlpha = tw;
    circle(ctx, x, y, r);
    ctx.fillStyle = i % 5 === 0 ? '#ffe794' : '#ffffff';
    ctx.fill();
  }
  ctx.restore();
}

function drawPalmTree(ctx, x, y, h = 180, lean = 0.2, t = 0, dark = false) {
  ctx.save();
  ctx.translate(x, y);
  const sw = Math.sin(t * 1.4 + x * 0.01) * 0.04;
  const tx = lean * h * 0.45;
  const ty = -h;
  ctx.beginPath();
  ctx.moveTo(-10, 0);
  ctx.quadraticCurveTo(tx * 0.3 - 8, ty * 0.5, tx - 5, ty);
  ctx.lineTo(tx + 5, ty);
  ctx.quadraticCurveTo(tx * 0.3 + 8, ty * 0.5, 10, 0);
  ctx.closePath();
  fillStroke(ctx, dark ? '#1a1b2a' : '#7b4f2e', 3.5);
  ctx.translate(tx, ty);
  ctx.rotate(sw);
  const leafCol = dark ? '#132732' : '#2d8f4e';
  const leafAngles = [-2.4, -1.7, -0.9, -0.2, 0.5, 1.3];
  for (const a of leafAngles) {
    ctx.save();
    ctx.rotate(a);
    ctx.beginPath();
    ctx.moveTo(0, 0);
    ctx.quadraticCurveTo(h * 0.25, -h * 0.14, h * 0.48, h * 0.08);
    ctx.quadraticCurveTo(h * 0.22, h * 0.04, 0, 0);
    ctx.closePath();
    fillStroke(ctx, leafCol, 3);
    ctx.restore();
  }
  ctx.restore();
}

function drawPerson(ctx, o) {
  const s = o.s || 420;
  const flip = o.flip || 1;
  const sil = o.sil || null;
  const lw = 0.016;
  const ink = sil || INK;
  const skin = o.skin || '#f4c7a1';
  const skinSh = o.skinSh || '#e0ab82';
  const outfit = o.outfit || 'hoodie';
  const shirtCol = o.shirtCol || (outfit === 'suit' ? '#252b3b' : outfit === 'staff' ? '#f5f7fa' : '#d9382e');
  const pantsCol = o.pantsCol || '#222b3e';

  ctx.save();
  ctx.translate(o.x, o.y);
  if (o.alpha != null) ctx.globalAlpha = o.alpha;
  if (o.shadow !== false && !sil) {
    ctx.save();
    ctx.scale(s, s);
    ellipse(ctx, 0, 0, 0.22 * (o.shadowScale || 1), 0.036 * (o.shadowScale || 1));
    ctx.fillStyle = 'rgba(12,10,25,0.25)';
    ctx.fill();
    ctx.restore();
  }

  ctx.scale(s * flip, s * (o.squash || 1));
  ctx.rotate(o.lean || 0);
  ctx.translate(0, o.bob || 0);

  const legs = o.legs || { L: [0.08, -0.02], R: [0.08, -0.02] };
  const arms = o.arms || { L: [0.3, -0.15], R: [0.3, -0.15] };
  const hipY = -0.29;
  const shY = -0.53;

  // legs with crisp trousers & shoes
  for (const [k, side] of [['L', -1], ['R', 1]]) {
    const [a1, a2] = legs[k];
    const p = limbPts(side * 0.058, hipY, side, a1, a2, 0.15, 0.14);
    ctx.beginPath();
    ctx.moveTo(p[0][0], p[0][1]);
    ctx.lineTo(p[1][0], p[1][1]);
    ctx.lineTo(p[2][0], p[2][1]);
    ctx.lineWidth = 0.062;
    ctx.strokeStyle = ink;
    ctx.lineCap = 'round';
    ctx.lineJoin = 'round';
    ctx.stroke();
    ctx.lineWidth = 0.038;
    ctx.strokeStyle = sil || pantsCol;
    ctx.stroke();
    // shoe
    ellipse(ctx, p[2][0] + side * 0.026, p[2][1] + 0.006, 0.048, 0.025, 0);
    fillStroke(ctx, sil || '#1e1f29', lw);
  }

  // torso
  const tw = 0.26, tTop = -0.61, tBot = -0.26;
  const torsoPath = () => {
    ctx.beginPath();
    ctx.roundRect(-tw / 2, tTop, tw, tBot - tTop, [0.09, 0.09, 0.07, 0.07]);
  };
  if (sil) {
    torsoPath();
    ctx.fillStyle = sil;
    ctx.fill();
  } else {
    torsoPath();
    ctx.fillStyle = shirtCol;
    ctx.fill();
    ctx.save();
    torsoPath();
    ctx.clip();
    if (outfit === 'hoodie') {
      // hoodie pocket + collar + white drawstrings (@luffy.explainer look)
      ctx.fillStyle = 'rgba(0,0,0,0.14)';
      ctx.beginPath();
      ctx.roundRect(-0.08, -0.4, 0.16, 0.1, 0.02);
      ctx.fill();
      ctx.fillStyle = 'rgba(255,255,255,0.88)';
      ctx.fillRect(-0.035, tTop + 0.02, 0.012, 0.12);
      ctx.fillRect(0.023, tTop + 0.02, 0.012, 0.12);
    } else if (outfit === 'suit' || outfit === 'staff') {
      // white shirt V + red/black tie
      ctx.fillStyle = '#f8f9fc';
      ctx.beginPath();
      ctx.moveTo(-0.055, tTop);
      ctx.lineTo(0.055, tTop);
      ctx.lineTo(0, tTop + 0.14);
      ctx.closePath();
      ctx.fill();
      ctx.fillStyle = o.tieCol || (outfit === 'suit' ? '#c92e2e' : '#1b7a8c');
      ctx.beginPath();
      ctx.moveTo(-0.018, tTop + 0.01);
      ctx.lineTo(0.018, tTop + 0.01);
      ctx.lineTo(0.024, tTop + 0.15);
      ctx.lineTo(0, tTop + 0.19);
      ctx.lineTo(-0.024, tTop + 0.15);
      ctx.closePath();
      ctx.fill();
    }
    shadeShape(ctx, torsoPath, 1, 0.18, 0.32, [-tw / 2, tTop, tw, tBot - tTop]);
    ctx.restore();
    torsoPath();
    fillStroke(ctx, null, lw);
  }

  // arms with sleeves, hands & optional black wristband
  const sleeveCol = sil || (outfit === 'staff' ? skin : shirtCol);
  for (const [k, side] of [['L', -1], ['R', 1]]) {
    const al = o.armLen || 1;
    let a1, a2;
    if (arms[k].ik) {
      [a1, a2] = ik(side, side * 0.11, shY, arms[k].ik[0], arms[k].ik[1], 0.135 * al, 0.125 * al, arms[k].bend || 1);
    } else {
      [a1, a2] = arms[k];
    }
    const p = limbPts(side * 0.11, shY, side, a1, a2, 0.135 * al, 0.125 * al);
    if (o.propBehind) o.propBehind(ctx, k, p[2], p[3], side);
    ctx.beginPath();
    ctx.moveTo(p[0][0], p[0][1]);
    ctx.lineTo(p[1][0], p[1][1]);
    ctx.lineTo(p[2][0], p[2][1]);
    ctx.lineWidth = 0.056;
    ctx.strokeStyle = ink;
    ctx.lineCap = 'round';
    ctx.lineJoin = 'round';
    ctx.stroke();
    ctx.lineWidth = 0.033;
    ctx.strokeStyle = sleeveCol;
    ctx.stroke();
    if (o.wristband && !sil && (o.wristSide || 'L') === k) {
      const wx = lerp(p[1][0], p[2][0], 0.78);
      const wy = lerp(p[1][1], p[2][1], 0.78);
      circle(ctx, wx, wy, 0.024);
      fillStroke(ctx, '#111318', lw * 0.65);
      circle(ctx, wx, wy, 0.006);
      ctx.fillStyle = '#ff3848';
      ctx.fill();
    }
    if (o.prop) o.prop(ctx, k, p[2], p[3], side);
    circle(ctx, p[2][0], p[2][1], 0.032);
    fillStroke(ctx, sil || skin, lw * 0.85);
  }

  // head
  const hr = 0.185, hx = 0, hy = -0.775;
  ctx.save();
  ctx.translate(hx, hy);
  ctx.rotate(o.headTilt || 0);
  ctx.translate(-hx, -hy);

  if (sil) {
    circle(ctx, hx, hy, hr);
    ctx.fillStyle = sil;
    ctx.fill();
  } else {
    circle(ctx, hx, hy, hr);
    ctx.fillStyle = skin;
    ctx.fill();
    ctx.save();
    circle(ctx, hx, hy, hr);
    ctx.clip();
    ctx.beginPath();
    ctx.arc(hx, hy, hr + 0.01, 0, TAU);
    ctx.arc(hx - 0.045, hy - 0.035, hr, 0, TAU, true);
    ctx.fillStyle = skinSh;
    ctx.fill();
    ctx.restore();
    circle(ctx, hx, hy, hr);
    fillStroke(ctx, null, lw);
  }

  // hair / cap
  const hair = o.hair || 'messy';
  const hairCol = sil || o.hairCol || '#231d24';
  if (!sil) {
    if (hair === 'messy') {
      ctx.beginPath();
      ctx.arc(hx, hy - 0.01, hr + 0.01, Math.PI * 1.02, Math.PI * 1.98);
      ctx.quadraticCurveTo(hx + 0.1, hy - 0.09, hx + 0.03, hy - 0.12);
      ctx.quadraticCurveTo(hx - 0.04, hy - 0.07, hx - 0.08, hy - 0.13);
      ctx.quadraticCurveTo(hx - 0.14, hy - 0.08, hx - hr - 0.01, hy - 0.01);
      ctx.closePath();
      fillStroke(ctx, hairCol, lw);
    } else if (hair === 'slick' || hair === 'boss') {
      ctx.beginPath();
      ctx.arc(hx, hy - 0.015, hr + 0.008, Math.PI * 1.08, Math.PI * 1.92);
      ctx.quadraticCurveTo(hx + 0.06, hy - 0.14, hx - 0.04, hy - 0.13);
      ctx.quadraticCurveTo(hx - 0.13, hy - 0.11, hx - hr, hy - 0.02);
      ctx.closePath();
      fillStroke(ctx, hairCol, lw);
    } else if (hair === 'bob') {
      ctx.beginPath();
      ctx.arc(hx, hy, hr + 0.014, Math.PI * 0.85, Math.PI * 2.15);
      ctx.quadraticCurveTo(hx + 0.13, hy - 0.12, hx, hy - 0.11);
      ctx.quadraticCurveTo(hx - 0.13, hy - 0.12, hx - hr, hy + 0.08);
      ctx.closePath();
      fillStroke(ctx, hairCol, lw);
    }
  }

  // face (big expressive @luffy.explainer style eyes!)
  const f = o.face || {};
  const turn = f.turn || 0;
  const ex = 0.068, ey = hy + 0.005;
  const look = f.look || [0, 0];
  const ek = f.eyes || 'normal';
  const blink = f.blink || 0;
  if (!sil || o.eyesGlow) {
    for (const side of [-1, 1]) {
      const x = hx + side * ex + turn * 0.05;
      const y = ey;
      if (o.glasses && !sil) {
        rrect(ctx, x - 0.052, y - 0.032, 0.104, 0.064, 0.016);
        fillStroke(ctx, '#171922', lw * 0.75);
        continue;
      }
      if (blink > 0.5 || ek === 'closed') {
        line(ctx, x - 0.035, y, x + 0.035, y, 0.016, ink);
        continue;
      }
      if (ek === 'squint') {
        ctx.beginPath();
        ctx.moveTo(x - side * 0.03, y - 0.026);
        ctx.lineTo(x + side * 0.028, y);
        ctx.lineTo(x - side * 0.03, y + 0.026);
        ctx.lineWidth = 0.015;
        ctx.strokeStyle = ink;
        ctx.stroke();
        continue;
      }
      const er = ek === 'wide' ? 0.048 : 0.039;
      circle(ctx, x, y, er);
      fillStroke(ctx, o.eyesGlow ? '#ffffff' : '#ffffff', lw * 0.75);
      if (!o.eyesGlow) {
        circle(ctx, x + look[0] * 0.016, y + look[1] * 0.014, er * 0.45);
        ctx.fillStyle = '#14121b';
        ctx.fill();
        circle(ctx, x + look[0] * 0.016 - er * 0.16, y + look[1] * 0.014 - er * 0.18, er * 0.16);
        ctx.fillStyle = '#ffffff';
        ctx.fill();
      }
      // eyebrows
      const ba = (f.browAng || 0) * side;
      line(ctx, x - 0.036, y - er - 0.025 + ba * 0.018, x + 0.036, y - er - 0.025 - ba * 0.018, 0.013, ink);
    }
    if (o.glasses && !sil) {
      line(ctx, hx - 0.02, ey, hx + 0.02, ey, 0.014, '#171922');
    }
    if (o.mustache && !sil) {
      ctx.beginPath();
      ctx.moveTo(hx, hy + 0.068);
      ctx.quadraticCurveTo(hx - 0.045, hy + 0.055, hx - 0.065, hy + 0.088);
      ctx.quadraticCurveTo(hx - 0.02, hy + 0.092, hx, hy + 0.08);
      ctx.quadraticCurveTo(hx + 0.02, hy + 0.092, hx + 0.065, hy + 0.088);
      ctx.quadraticCurveTo(hx + 0.045, hy + 0.055, hx, hy + 0.068);
      fillStroke(ctx, hairCol, lw * 0.65);
    }
    // mouth
    if (!sil) {
      const mx = hx + turn * 0.04, my = hy + 0.105;
      const mk = f.mouth || 'smile';
      if (mk === 'talk') {
        const open = 0.014 + 0.022 * Math.abs(Math.sin((f.t || 0) * 14));
        ellipse(ctx, mx, my, 0.032, open, 0);
        fillStroke(ctx, '#4f1822', lw * 0.7);
      } else if (mk === 'o') {
        ellipse(ctx, mx, my, 0.024, 0.032, 0);
        fillStroke(ctx, '#4f1822', lw * 0.7);
      } else if (mk === 'frown') {
        ctx.beginPath();
        ctx.arc(mx, my + 0.028, 0.034, Math.PI * 1.18, Math.PI * 1.82);
        ctx.lineWidth = 0.014;
        ctx.strokeStyle = ink;
        ctx.stroke();
      } else if (mk === 'serious') {
        line(ctx, mx - 0.03, my, mx + 0.03, my, 0.014, ink);
      } else if (mk === 'smirk') {
        ctx.beginPath();
        ctx.moveTo(mx - 0.028, my + 0.005);
        ctx.quadraticCurveTo(mx + 0.01, my + 0.015, mx + 0.036, my - 0.01);
        ctx.lineWidth = 0.014;
        ctx.strokeStyle = ink;
        ctx.stroke();
      } else if (mk === 'grin') {
        ctx.beginPath();
        ctx.arc(mx, my - 0.008, 0.042, 0.1, Math.PI - 0.1);
        ctx.closePath();
        fillStroke(ctx, '#ffffff', lw * 0.65);
      } else {
        ctx.beginPath();
        ctx.arc(mx, my - 0.012, 0.035, 0.25, Math.PI - 0.25);
        ctx.lineWidth = 0.014;
        ctx.strokeStyle = ink;
        ctx.stroke();
      }
    }
  }

  ctx.restore();
  ctx.restore();
}

function drawIslandSilhouette(ctx, cx, cy, sc, t, dark = true) {
  ctx.save();
  ctx.translate(cx, cy);
  ctx.scale(sc, sc);
  // mystical glow halo
  const gg = ctx.createRadialGradient(0, -110, 40, 0, -110, 430);
  gg.addColorStop(0, dark ? 'rgba(65,215,245,0.34)' : 'rgba(255,220,120,0.45)');
  gg.addColorStop(1, 'rgba(0,0,0,0)');
  ctx.fillStyle = gg;
  ctx.fillRect(-500, -560, 1000, 700);
  // island terrain
  ctx.beginPath();
  ctx.moveTo(-360, 0);
  ctx.quadraticCurveTo(-240, -70, -140, -150);
  ctx.quadraticCurveTo(-50, -250, 20, -205);
  ctx.quadraticCurveTo(95, -155, 160, -180);
  ctx.quadraticCurveTo(260, -100, 360, 0);
  ctx.closePath();
  fillStroke(ctx, dark ? '#121b2d' : '#d5b26c', 5);
  if (!dark) {
    ctx.beginPath();
    ctx.moveTo(-240, -40);
    ctx.quadraticCurveTo(-40, -170, 220, -60);
    ctx.lineTo(180, -30);
    ctx.closePath();
    fillStroke(ctx, '#3ea357', 4);
  }
  drawPalmTree(ctx, -170, -50, 130, -0.35, t, dark);
  drawPalmTree(ctx, 140, -60, 145, 0.35, t, dark);
  ctx.restore();
}

function drawSearchCard(ctx, cx, cy, lt, t) {
  ctx.save();
  ctx.translate(cx, cy);
  const pop = kf(lt, [[0, 0.7], [0.28, 1, backOut]]);
  ctx.scale(pop, pop);
  // window frame
  rrect(ctx, -370, -270, 740, 520, 28);
  fillStroke(ctx, '#161b2e', 6, '#394668');
  // top bar
  ctx.save();
  rrect(ctx, -370, -270, 740, 520, 28);
  ctx.clip();
  ctx.fillStyle = '#222b45';
  ctx.fillRect(-370, -270, 740, 74);
  circle(ctx, -320, -233, 12); ctx.fillStyle = '#ff5f57'; ctx.fill();
  circle(ctx, -284, -233, 12); ctx.fillStyle = '#febc2e'; ctx.fill();
  circle(ctx, -248, -233, 12); ctx.fillStyle = '#28c840'; ctx.fill();
  ctx.restore();
  // search box
  rrect(ctx, -310, -155, 620, 84, 42);
  fillStroke(ctx, '#0d111e', 4, '#4c6196');
  const query = 'ANONYMOUS ISLAND';
  const chars = Math.min(query.length, Math.floor(clamp(lt / 1.1) * (query.length + 2)));
  cText(ctx, query.slice(0, chars) + (Math.floor(t * 3) % 2 ? '|' : ''), -270, -112, 34, '#e6eeff', INK, 0, 700, 'left');
  // result cards (redacted/empty)
  for (let i = 0; i < 3; i++) {
    const yy = -30 + i * 82;
    rrect(ctx, -310, yy, 620, 62, 14);
    fillStroke(ctx, '#1e2640', 3, '#313d60');
    ctx.fillStyle = '#334066';
    ctx.fillRect(-280, yy + 18, 280 - i * 40, 12);
    ctx.fillStyle = '#273252';
    ctx.fillRect(-280, yy + 38, 420, 10);
  }
  // classified red stamp
  if (lt > 1.35) {
    const st = kf(lt, [[1.35, 2.2], [1.62, 1, backOut]]);
    ctx.save();
    ctx.translate(40, 65);
    ctx.rotate(-0.18);
    ctx.scale(st, st);
    rrect(ctx, -230, -56, 460, 112, 16);
    fillStroke(ctx, 'rgba(220,38,58,0.18)', 7, '#ff3b4e');
    cText(ctx, 'NO PUBLIC DATA', 0, 0, 44, '#ff4d5e', '#160910', 6);
    ctx.restore();
  }
  ctx.restore();
}

function drawVIPPass(ctx, cx, cy, lt, t) {
  ctx.save();
  ctx.translate(cx, cy + Math.sin(t * 2.2) * 8);
  const sc = kf(lt, [[0, 0.6], [0.35, 1, backOut]]);
  ctx.scale(sc, sc);
  // lanyard strap
  ctx.beginPath();
  ctx.moveTo(-45, -380);
  ctx.lineTo(-14, -180);
  ctx.moveTo(45, -380);
  ctx.lineTo(14, -180);
  ctx.lineWidth = 22;
  ctx.strokeStyle = '#1b1e2b';
  ctx.stroke();
  // gold card
  const grad = ctx.createLinearGradient(-220, -180, 220, 240);
  grad.addColorStop(0, '#ffe078');
  grad.addColorStop(0.5, '#f2b134');
  grad.addColorStop(1, '#c98218');
  rrect(ctx, -220, -180, 440, 430, 28);
  fillStroke(ctx, grad, 7, '#2a1c08');
  rrect(ctx, -28, -162, 56, 16, 8);
  fillStroke(ctx, '#1b1e2b', 3);
  cText(ctx, 'PRIVATE ISLAND', 0, -90, 34, '#1f1606', '#fff', 0);
  circle(ctx, 0, 30, 84);
  fillStroke(ctx, '#1e2130', 5);
  cText(ctx, 'VIP', 0, 32, 54, '#ffd84d', '#000', 0);
  rrect(ctx, -165, 145, 330, 62, 14);
  fillStroke(ctx, '#1a2030', 4);
  cText(ctx, 'INVITE ONLY', 0, 177, 32, '#53f29a', '#000', 0);
  ctx.restore();
}

function drawPhoneRegister(ctx, cx, cy, lt, t) {
  ctx.save();
  ctx.translate(cx, cy);
  rrect(ctx, -180, -320, 360, 640, 38);
  fillStroke(ctx, '#171a26', 8, '#3f4b6e');
  rrect(ctx, -158, -282, 316, 564, 24);
  fillStroke(ctx, '#f6f8fc', 4);
  rrect(ctx, -50, -270, 100, 16, 8);
  ctx.fillStyle = '#171a26';
  ctx.fill();
  cText(ctx, 'ISLAND TRIP', 0, -210, 30, '#1e2538', '#fff', 0);
  rrect(ctx, -125, -145, 250, 56, 12);
  fillStroke(ctx, '#e2e8f5', 3);
  cText(ctx, 'NAME: YOU', -105, -116, 22, '#28324d', '#fff', 0, 700, 'left');
  rrect(ctx, -125, -65, 250, 56, 12);
  fillStroke(ctx, '#e2e8f5', 3);
  cText(ctx, 'ACCESS: VIP', -105, -36, 22, '#28324d', '#fff', 0, 700, 'left');
  const clicked = lt > 0.95;
  const btnSc = (lt > 0.85 && lt < 1.15) ? 0.92 : 1.0;
  ctx.save();
  ctx.translate(0, 65);
  ctx.scale(btnSc, btnSc);
  rrect(ctx, -125, -34, 250, 68, 18);
  fillStroke(ctx, clicked ? '#20b567' : '#2d72f7', 4);
  cText(ctx, clicked ? 'REGISTERED ✓' : 'REGISTER', 0, 1, 26, '#fff', '#000', 0);
  ctx.restore();
  if (lt > 0.7 && lt < 1.35) {
    const r = ((lt - 0.7) / 0.65) * 65;
    circle(ctx, 20, 65, r);
    ctx.strokeStyle = `rgba(45,114,247,${1 - (lt - 0.7) / 0.65})`;
    ctx.lineWidth = 5;
    ctx.stroke();
  }
  ctx.restore();
}

function drawGoldenEnvelope(ctx, cx, cy, lt, t) {
  ctx.save();
  ctx.translate(cx, cy + Math.sin(t * 2.5) * 6);
  const pop = kf(lt, [[0, 0.5], [0.35, 1, backOut]]);
  ctx.scale(pop, pop);
  // card peeking up
  const rise = kf(lt, [[0.3, 0], [0.85, 1, easeOut]]);
  if (rise > 0.01) {
    ctx.save();
    ctx.translate(0, -140 * rise);
    rrect(ctx, -175, -135, 350, 230, 16);
    fillStroke(ctx, '#fffbf0', 5, '#c99322');
    cText(ctx, 'INVITATION', 0, -65, 36, '#1e1910', '#fff', 0);
    cText(ctx, 'YOU ARE SELECTED', 0, -15, 22, '#c48617', '#fff', 0);
    ctx.restore();
  }
  // envelope body
  rrect(ctx, -200, -100, 400, 240, 18);
  fillStroke(ctx, '#f5c247', 6, '#5c3c0a');
  ctx.beginPath();
  ctx.moveTo(-200, -100);
  ctx.lineTo(0, 35);
  ctx.lineTo(200, -100);
  ctx.lineWidth = 5;
  ctx.strokeStyle = '#5c3c0a';
  ctx.stroke();
  // wax seal
  circle(ctx, 0, 35, 34);
  fillStroke(ctx, '#d42e3b', 4);
  star5(ctx, 0, 35, 16, 0, '#ffd84d');
  ctx.restore();
}

function drawLuxuryYacht(ctx, x, y, sc, t) {
  ctx.save();
  ctx.translate(x, y + Math.sin(t * 2.6) * 10);
  ctx.rotate(Math.sin(t * 1.9) * 0.025);
  ctx.scale(sc, sc);
  // foam wake
  for (let i = 0; i < 6; i++) {
    ellipse(ctx, -240 - i * 42 - ((t * 140) % 40), 42 + (i % 2) * 8, 46 - i * 4, 12, 0);
    ctx.fillStyle = `rgba(255,255,255,${0.7 - i * 0.1})`;
    ctx.fill();
  }
  // upper cabin
  ctx.beginPath();
  ctx.moveTo(-140, -30);
  ctx.lineTo(-90, -115);
  ctx.lineTo(95, -115);
  ctx.lineTo(175, -30);
  ctx.closePath();
  fillStroke(ctx, '#eef4fa', 6);
  // tinted glass
  ctx.beginPath();
  ctx.moveTo(-65, -40);
  ctx.lineTo(-35, -96);
  ctx.lineTo(82, -96);
  ctx.lineTo(140, -40);
  ctx.closePath();
  fillStroke(ctx, '#1e3a5f', 4);
  // sleek hull
  ctx.beginPath();
  ctx.moveTo(-250, -30);
  ctx.lineTo(255, -30);
  ctx.quadraticCurveTo(320, -10, 260, 48);
  ctx.lineTo(-230, 48);
  ctx.closePath();
  fillStroke(ctx, '#ffffff', 6);
  // gold/navy stripe
  ctx.fillStyle = '#183766';
  ctx.fillRect(-235, 4, 500, 16);
  ctx.fillStyle = '#eab338';
  ctx.fillRect(-235, 22, 485, 6);
  ctx.restore();
}

function drawVillaResort(ctx, x, y, sc, t) {
  ctx.save();
  ctx.translate(x, y);
  ctx.scale(sc, sc);
  // lower main block
  rrect(ctx, -280, -210, 560, 210, 10);
  fillStroke(ctx, '#f9f7f2', 6);
  // glass facade
  rrect(ctx, -230, -175, 220, 145, 8);
  fillStroke(ctx, '#58b8e6', 4);
  rrect(ctx, 20, -175, 210, 145, 8);
  fillStroke(ctx, '#58b8e6', 4);
  // upper cantilevered suite
  rrect(ctx, -180, -365, 420, 155, 10);
  fillStroke(ctx, '#ffffff', 6);
  rrect(ctx, -145, -335, 345, 100, 8);
  fillStroke(ctx, '#7fd6f5', 4);
  // warm wood overhang
  ctx.fillStyle = '#c47b46';
  ctx.fillRect(-200, -372, 460, 18);
  ctx.strokeStyle = INK;
  ctx.lineWidth = 4;
  ctx.strokeRect(-200, -372, 460, 18);
  // pool
  ctx.beginPath();
  ctx.moveTo(-360, 10);
  ctx.lineTo(360, 10);
  ctx.lineTo(440, 130);
  ctx.lineTo(-440, 130);
  ctx.closePath();
  fillStroke(ctx, '#29c7e6', 5);
  ctx.restore();
}

function drawWristbandCloseUp(ctx, cx, cy, lt, t) {
  ctx.save();
  ctx.translate(cx, cy);
  const zoom = kf(lt, [[0, 0.85], [0.5, 1.08, easeOut], [3.5, 1.18]]);
  ctx.scale(zoom, zoom);
  // diagonal forearm
  ctx.rotate(-0.28);
  rrect(ctx, -480, -95, 760, 190, 90);
  fillStroke(ctx, '#f4c7a1', 8);
  // fingers silhouette on right
  for (let i = 0; i < 4; i++) {
    rrect(ctx, 205, -82 + i * 42, 130 - (i === 3 ? 35 : 0), 34, 17);
    fillStroke(ctx, '#f4c7a1', 6);
  }
  // sleek matte black wristband
  rrect(ctx, -55, -104, 118, 208, 22);
  fillStroke(ctx, '#14161f', 8);
  rrect(ctx, -38, -58, 84, 116, 14);
  fillStroke(ctx, '#222636', 4);
  // pulsing red LED + ripple
  const pulse = 0.5 + 0.5 * Math.sin(t * 7);
  const rp = (t * 1.4) % 1;
  circle(ctx, 4, 0, 22 + rp * 110);
  ctx.strokeStyle = `rgba(255,48,68,${(1 - rp) * 0.7})`;
  ctx.lineWidth = 5;
  ctx.stroke();
  circle(ctx, 4, 0, 16 + pulse * 4);
  ctx.fillStyle = `rgba(255,55,75,${0.35 + pulse * 0.45})`;
  ctx.fill();
  circle(ctx, 4, 0, 10);
  fillStroke(ctx, '#ff2e44', 3);
  ctx.restore();
}

function drawPASpeaker(ctx, cx, cy, lt, t) {
  ctx.save();
  ctx.translate(cx, cy);
  const jiggle = Math.sin(t * 28) * (lt > 0.3 ? 0.04 : 0);
  ctx.rotate(jiggle);
  // mount bracket
  rrect(ctx, -20, -180, 40, 130, 8);
  fillStroke(ctx, '#2a3040', 6);
  // speaker cone
  ctx.beginPath();
  ctx.moveTo(-90, -55);
  ctx.lineTo(80, -135);
  ctx.lineTo(80, 135);
  ctx.lineTo(-90, 55);
  ctx.closePath();
  fillStroke(ctx, '#d4dbe6', 7);
  ellipse(ctx, 80, 0, 28, 135, 0);
  fillStroke(ctx, '#475066', 6);
  // sound wave arcs
  for (let i = 0; i < 3; i++) {
    const phase = ((t * 1.8 + i * 0.33) % 1);
    ctx.beginPath();
    ctx.arc(110, 0, 60 + phase * 180, -0.55, 0.55);
    ctx.strokeStyle = `rgba(255,70,85,${(1 - phase) * 0.9})`;
    ctx.lineWidth = 10;
    ctx.lineCap = 'round';
    ctx.stroke();
  }
  ctx.restore();
}
