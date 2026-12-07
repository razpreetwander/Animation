// ---------- 2.5D-3D Depth Stick-Figure & Character Rig + Expressive Roles ----------
const HEAD = '#fffdf8', HEAD_SH = '#dfd7c8';
const PAL = {
  red: ['#e04238', '#f6f1e8'], blue: ['#2f63c9', '#f6f1e8'], yellow: ['#f2b52a', '#f2b52a'],
  green: ['#3fa35b', '#3fa35b'], navy: ['#1e3a5f', '#1e3a5f'], purple: ['#7a4bc4', '#7a4bc4'],
  lab: ['#f8fafc', '#e2e8f0'], camo: ['#65a30d', '#3f6212'], mib: ['#1e293b', '#334155'],
  flight: ['#0284c7', '#0369a1'], gold: ['#d97706', '#fbbf24'],
};

function limbPts(ox, oy, side, a1, a2, l1, l2) {
  const ex = ox + side * Math.sin(a1) * l1, ey = oy + Math.cos(a1) * l1;
  const b = a1 + a2;
  const hx = ex + side * Math.sin(b) * l2, hy = ey + Math.cos(b) * l2;
  return [[ox, oy], [ex, ey], [hx, hy], b];
}

function ik(side, sx, sy, tx, ty, l1, l2, bend = 1) {
  let vx = tx - sx, vy = ty - sy, d = Math.hypot(vx, vy);
  const md = (l1 + l2) * 0.999;
  if (d > md) d = md;
  d = Math.max(d, Math.abs(l1 - l2) + 1e-4);
  const at = Math.atan2(side * vx, vy);
  const al = Math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1));
  const be = Math.acos(clamp((l1 * l1 + l2 * l2 - d * d) / (2 * l1 * l2), -1, 1));
  return [at + bend * al, -bend * (Math.PI - be)];
}

function drawStick(ctx, o) {
  const s = o.s || 400, flip = o.flip || 1;
  const sil = o.sil;
  const lw = 0.017, limbW = 0.028;
  const ink = sil || INK;
  const bounce = o.bob || 0;
  ctx.save();
  ctx.translate(o.x, o.y);
  if (o.alpha != null) ctx.globalAlpha = o.alpha;

  // 2.5D elliptical contact shadow + stretched sun/studio ground shadow
  if (o.shadow !== false && !sil) {
    ctx.save();
    ctx.scale(s, s);
    ellipse(ctx, 0.04, 0.005, 0.25 * (o.shadowScale || 1), 0.042 * (o.shadowScale || 1));
    ctx.fillStyle = 'rgba(15, 23, 42, 0.16)';
    ctx.fill();
    ellipse(ctx, 0, 0, 0.19 * (o.shadowScale || 1), 0.03 * (o.shadowScale || 1));
    ctx.fillStyle = 'rgba(15, 23, 42, 0.24)';
    ctx.fill();
    ctx.restore();
  }

  ctx.scale(s * flip, s * (o.squash || 1));
  ctx.rotate(o.lean || 0);
  ctx.translate(0, bounce);

  const legs = o.legs || { L: [0.12, -0.05], R: [0.12, -0.05] };
  const arms = o.arms || { L: [0.35, -0.15], R: [0.35, -0.15] };
  const hipY = -0.3, shY = -0.535;

  // Legs
  for (const [k, side] of [['L', -1], ['R', 1]]) {
    const [a1, a2] = legs[k];
    const p = limbPts(side * 0.055, hipY, side, a1, a2, 0.155, 0.155);
    ctx.beginPath(); ctx.moveTo(...p[0]); ctx.lineTo(...p[1]); ctx.lineTo(...p[2]);
    ctx.lineWidth = limbW; ctx.strokeStyle = ink; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.stroke();
    ellipse(ctx, p[2][0] + side * 0.022, p[2][1] + 0.004, 0.044, 0.023, 0);
    ctx.fillStyle = ink; ctx.fill();
  }

  // Torso (2.5D volumetric bean)
  const tw = o.slim ? 0.18 : 0.255, tTop = -0.62, tBot = -0.27;
  const torso = () => { ctx.beginPath(); ctx.roundRect(-tw / 2, tTop, tw, tBot - tTop, [0.1, 0.1, 0.12, 0.12]); };
  const cols = o.cols || PAL.blue;
  if (sil) {
    torso(); ctx.fillStyle = sil; ctx.fill();
  } else {
    torso(); ctx.fillStyle = cols[0]; ctx.fill();
    if (cols[1] !== cols[0]) {
      ctx.save(); torso(); ctx.clip();
      ctx.fillStyle = cols[1];
      for (let i = 0; i < 6; i++) ctx.fillRect(-tw, tTop + 0.035 + i * 0.07, tw * 2, 0.035);
      ctx.restore();
    }
    if (o.tie) {
      ctx.save(); torso(); ctx.clip();
      ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.moveTo(-0.04, tTop); ctx.lineTo(0.04, tTop); ctx.lineTo(0, tTop + 0.12); ctx.closePath(); ctx.fill();
      ctx.fillStyle = o.tie; ctx.beginPath(); ctx.moveTo(-0.018, tTop + 0.03); ctx.lineTo(0.018, tTop + 0.03); ctx.lineTo(0.026, tTop + 0.22); ctx.lineTo(0, tTop + 0.26); ctx.lineTo(-0.026, tTop + 0.22); ctx.closePath(); ctx.fill();
      ctx.restore();
    }
    if (o.badge) {
      ctx.save(); torso(); ctx.clip();
      ctx.fillStyle = '#38bdf8'; ctx.fillRect(0.03, tTop + 0.09, 0.055, 0.07);
      ctx.strokeStyle = INK; ctx.lineWidth = 0.008; ctx.strokeRect(0.03, tTop + 0.09, 0.055, 0.07);
      ctx.restore();
    }
    if (o.belt !== false) {
      ctx.save(); torso(); ctx.clip();
      ctx.fillStyle = '#334155'; ctx.fillRect(-tw, -0.34, tw * 2, 0.035);
      ctx.fillStyle = '#fbbf24'; ctx.fillRect(-0.024, -0.344, 0.048, 0.042);
      ctx.restore();
    }
    shadeShape(ctx, torso, 1, 0.22, 0.42, [-tw / 2, tTop, tw, tBot - tTop]);
    torso(); fillStroke(ctx, null, lw);
  }

  // Arms + optional held props
  for (const [k, side] of [['L', -1], ['R', 1]]) {
    const al = o.armLen || 1;
    let a1, a2;
    if (arms[k].ik) [a1, a2] = ik(side, side * 0.1, shY, arms[k].ik[0], arms[k].ik[1], 0.14 * al, 0.13 * al, arms[k].bend || 1);
    else [a1, a2] = arms[k];
    const p = limbPts(side * 0.1, shY, side, a1, a2, 0.14 * al, 0.13 * al);
    if (o.propBehind) o.propBehind(ctx, k, p[2], p[3], side);
    ctx.beginPath(); ctx.moveTo(...p[0]); ctx.lineTo(...p[1]); ctx.lineTo(...p[2]);
    ctx.lineWidth = limbW; ctx.strokeStyle = ink; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.stroke();
    if (o.prop) o.prop(ctx, k, p[2], p[3], side);
    circle(ctx, p[2][0], p[2][1], 0.03); ctx.fillStyle = sil ? sil : (o.gloves || ink); ctx.fill();
  }

  // Head (with 2.5D specular highlight + bottom sphere shadow!)
  const hr = o.alienHead ? 0.22 : 0.19, hx = 0, hy = -0.765;
  ctx.save(); ctx.translate(hx, hy); ctx.rotate(o.headTilt || 0); ctx.translate(-hx, -hy);
  if (o.alienHead) {
    // Stylized grey alien head (teardrop cranium!)
    ctx.beginPath();
    ctx.moveTo(0, hy + hr * 0.85);
    ctx.bezierCurveTo(-hr * 1.1, hy + hr * 0.1, -hr * 1.18, hy - hr * 0.95, 0, hy - hr * 1.05);
    ctx.bezierCurveTo(hr * 1.18, hy - hr * 0.95, hr * 1.1, hy + hr * 0.1, 0, hy + hr * 0.85);
    ctx.closePath();
    fillStroke(ctx, sil || '#9ec5b8', lw);
    if (!sil) {
      for (const sd of [-1, 1]) {
        ellipse(ctx, sd * 0.078, hy - 0.01, 0.068, 0.044, sd * 0.35);
        ctx.fillStyle = '#0f172a'; ctx.fill();
        ellipse(ctx, sd * 0.066, hy - 0.025, 0.02, 0.01, sd * 0.2);
        ctx.fillStyle = 'rgba(255,255,255,0.75)'; ctx.fill();
      }
      line(ctx, -0.025, hy + 0.09, 0.025, hy + 0.09, 0.012, INK);
    }
    ctx.restore(); ctx.restore();
    return;
  }

  if (sil) {
    circle(ctx, hx, hy, hr); ctx.fillStyle = sil; ctx.fill();
  } else {
    circle(ctx, hx, hy, hr); ctx.fillStyle = o.skin || HEAD; ctx.fill();
    ctx.save(); circle(ctx, hx, hy, hr); ctx.clip();
    ctx.beginPath(); ctx.arc(hx, hy, hr + 0.01, 0, TAU); ctx.arc(hx - 0.048, hy - 0.042, hr, 0, TAU, true);
    ctx.fillStyle = HEAD_SH; ctx.fill();
    ellipse(ctx, hx - 0.075, hy - 0.09, 0.055, 0.028, -0.5);
    ctx.fillStyle = 'rgba(255,255,255,0.7)'; ctx.fill();
    ctx.restore();
  }

  // Headgear roles
  const hat = o.hat || 'none';
  if (!sil) {
    if (hat === 'helmet') {
      // Air Force Jet Pilot Helmet + Gold Visor!
      ctx.beginPath(); ctx.arc(hx, hy - 0.02, hr * 1.08, Math.PI * 0.88, Math.PI * 2.12);
      ctx.closePath(); fillStroke(ctx, '#e2e8f0', lw);
      ctx.beginPath(); ctx.roundRect(hx - hr * 0.84, hy - 0.085, hr * 1.68, 0.085, 0.025);
      fillStroke(ctx, '#f59e0b', lw);
      ellipse(ctx, hx - 0.06, hy - 0.06, 0.04, 0.014, -0.2); ctx.fillStyle = 'rgba(255,255,255,0.75)'; ctx.fill();
    } else if (hat === 'cap') {
      ctx.beginPath(); ctx.arc(hx, hy - 0.03, hr * 1.03, Math.PI, 0);
      ctx.lineTo(hx + hr * 1.38, hy - 0.025); ctx.lineTo(hx - hr * 1.03, hy - 0.025); ctx.closePath();
      fillStroke(ctx, o.hatCol || '#3f6212', lw);
    } else if (hat === 'fedora') {
      ctx.beginPath(); ctx.roundRect(hx - hr * 0.72, hy - hr * 1.28, hr * 1.44, hr * 0.56, 0.03);
      fillStroke(ctx, '#334155', lw);
      ellipse(ctx, hx, hy - hr * 0.74, hr * 1.28, 0.035, 0); fillStroke(ctx, '#1e293b', lw);
    } else if (hat === 'farmer') {
      ellipse(ctx, hx, hy - hr * 0.72, hr * 1.45, 0.04, 0); fillStroke(ctx, '#d97706', lw);
      ctx.beginPath(); ctx.arc(hx, hy - hr * 0.72, hr * 0.75, Math.PI, 0); fillStroke(ctx, '#f59e0b', lw);
    } else if (hat === 'headband') {
      ctx.beginPath(); ctx.roundRect(hx - hr * 1.02, hy - hr * 0.65, hr * 2.04, 0.055, 0.018);
      fillStroke(ctx, '#1d4ed8', lw);
      ctx.beginPath(); ctx.moveTo(hx - hr, hy - hr * 0.58); ctx.lineTo(hx - hr * 1.55, hy - hr * 0.74);
      ctx.lineTo(hx - hr * 1.42, hy - hr * 0.42); ctx.closePath(); fillStroke(ctx, '#1d4ed8', lw);
    } else if (hat === 'crown') {
      ctx.beginPath(); ctx.moveTo(hx - 0.12, hy - hr * 0.75); ctx.lineTo(hx - 0.14, hy - hr * 1.25);
      ctx.lineTo(hx - 0.05, hy - hr * 0.96); ctx.lineTo(0, hy - hr * 1.35);
      ctx.lineTo(hx + 0.05, hy - hr * 0.96); ctx.lineTo(hx + 0.14, hy - hr * 1.25);
      ctx.lineTo(hx + 0.12, hy - hr * 0.75); ctx.closePath(); fillStroke(ctx, '#fbbf24', lw);
    }
  }
  if (!sil) { circle(ctx, hx, hy, hr); fillStroke(ctx, null, lw); }
  drawFace(ctx, hx, hy, hr, o.face || {}, o, sil);

  // Glasses / MIB Sunglasses
  if (!sil && (o.shades || o.glasses)) {
    for (const sd of [-1, 1]) {
      ctx.beginPath(); ctx.roundRect(hx + sd * 0.072 - 0.056, hy - 0.048, 0.112, 0.082, 0.02);
      if (o.shades) {
        fillStroke(ctx, '#0f172a', 0.012);
        line(ctx, hx + sd * 0.072 - 0.032, hy - 0.025, hx + sd * 0.072 + 0.01, hy + 0.015, 0.012, 'rgba(255,255,255,0.55)');
      } else {
        ctx.lineWidth = 0.013; ctx.strokeStyle = '#334155'; ctx.stroke();
      }
    }
    line(ctx, hx - 0.016, hy - 0.012, hx + 0.016, hy - 0.012, 0.012, INK);
  }
  ctx.restore();
  ctx.restore();
}

function drawFace(ctx, hx, hy, hr, f, o, sil) {
  if (o.hat === 'helmet') return;
  const turn = f.turn || 0, ex = 0.072, ey = hy - 0.005, er = f.eyeR || 0.042;
  const look = f.look || [0, 0];
  const kind = f.eyes || 'normal';
  if (sil) return;
  for (const side of [-1, 1]) {
    const x = hx + side * ex + turn * 0.06, y = ey;
    const blink = f.blink || 0;
    const k = (f.eyesL && side < 0) ? f.eyesL : (f.eyesR && side > 0) ? f.eyesR : kind;
    ctx.lineWidth = 0.015; ctx.strokeStyle = INK; ctx.lineCap = 'round';
    if (k === 'squint') {
      ctx.beginPath(); ctx.moveTo(x - side * 0.035, y - 0.03); ctx.lineTo(x + side * 0.03, y); ctx.lineTo(x - side * 0.035, y + 0.03); ctx.stroke(); continue;
    }
    if (k === 'happy') { ctx.beginPath(); ctx.arc(x, y + 0.015, 0.032, Math.PI * 1.1, Math.PI * 1.9); ctx.stroke(); continue; }
    let r = k === 'wide' ? er * 1.28 : er;
    const pr = k === 'wide' ? r * 0.34 : (f.pupil || 0.45) * r;
    ctx.save();
    ellipse(ctx, x, y, r, r * (1 - blink * 0.92)); ctx.fillStyle = '#fff'; ctx.fill();
    ctx.lineWidth = 0.013; ctx.strokeStyle = INK; ctx.stroke();
    ellipse(ctx, x, y, r, r * (1 - blink * 0.92)); ctx.clip();
    const px = x + look[0] * r * 0.45, py = y + look[1] * r * 0.45;
    circle(ctx, px, py, pr); ctx.fillStyle = INK; ctx.fill();
    if (pr > 0.012) { circle(ctx, px - pr * 0.35, py - pr * 0.35, pr * 0.3); ctx.fillStyle = '#fff'; ctx.fill(); }
    ctx.restore();
  }
  const by = ey - 0.068 - (f.browUp || 0) * 0.03;
  const ba = f.browAng || 0;
  for (const side of [-1, 1]) {
    const x = hx + side * ex + turn * 0.06;
    ctx.save(); ctx.translate(x, by); ctx.rotate(side * ba);
    ctx.beginPath(); ctx.moveTo(-0.03, 0.006); ctx.quadraticCurveTo(0, -0.01, 0.03, 0.006);
    ctx.lineWidth = 0.014; ctx.strokeStyle = INK; ctx.lineCap = 'round'; ctx.stroke();
    ctx.restore();
  }
  const mx = hx + turn * 0.06, my = hy + 0.085, m = f.mouth || 'smile';
  ctx.lineWidth = 0.014; ctx.strokeStyle = INK; ctx.lineCap = 'round';
  if (m === 'smile') { ctx.beginPath(); ctx.arc(mx, my - 0.04, 0.045, 0.5, Math.PI - 0.5); ctx.stroke(); }
  else if (m === 'flat') { line(ctx, mx - 0.03, my, mx + 0.03, my, 0.014); }
  else if (m === 'frown') { ctx.beginPath(); ctx.arc(mx, my + 0.04, 0.04, Math.PI + 0.6, -0.6); ctx.stroke(); }
  else if (m === 'smirk') { ctx.beginPath(); ctx.moveTo(mx - 0.035, my + 0.005); ctx.quadraticCurveTo(mx + 0.01, my + 0.02, mx + 0.045, my - 0.02); ctx.stroke(); }
  else if (m === 'o') { ellipse(ctx, mx, my + 0.005, 0.022, 0.028); fillStroke(ctx, '#7f1d1d', 0.012); }
  else if (m === 'talk') {
    const open = 0.016 + Math.abs(Math.sin((o.t || 0) * 14)) * 0.02;
    ellipse(ctx, mx, my + 0.004, 0.032, open); fillStroke(ctx, '#7f1d1d', 0.011);
  }
}

function sparkle(ctx, x, y, r, a = 1) {
  if (a <= 0) return;
  ctx.save(); ctx.globalAlpha = a; ctx.beginPath();
  ctx.moveTo(x, y - r); ctx.quadraticCurveTo(x, y, x + r, y);
  ctx.quadraticCurveTo(x, y, x, y + r); ctx.quadraticCurveTo(x, y, x - r, y);
  ctx.quadraticCurveTo(x, y, x, y - r);
  ctx.fillStyle = '#fff'; ctx.fill();
  ctx.lineWidth = r * 0.08; ctx.strokeStyle = 'rgba(255,230,120,0.9)'; ctx.stroke();
  ctx.restore();
}

// High-level Expressive Animated Actor Wrapper
function drawActor(ctx, spec = {}) {
  const t = spec.t != null ? spec.t : (window._tNow || 0);
  const s = spec.s || 370;
  const pose = spec.pose || 'idle';
  const talk = spec.talk ? 1 : 0;
  const blink = (Math.sin(t * 2.1 + (spec.x || 0) * 0.01) > 0.96) ? 1 : 0;

  let bob = Math.sin(t * 3.1) * 0.008;
  let lean = 0;
  let legs = { L: [0.1, -0.04], R: [0.1, -0.04] };
  let arms = { L: [0.28, -0.14], R: [0.28, -0.14] };

  if (pose === 'walk') {
    const ph = t * 6.8 + (spec.x || 0) * 0.01;
    bob = Math.abs(Math.sin(ph)) * -0.025;
    legs = { L: [Math.sin(ph) * 0.45, -0.22], R: [-Math.sin(ph) * 0.45, -0.22] };
    arms = { L: [-Math.sin(ph) * 0.35, -0.35], R: [Math.sin(ph) * 0.35, -0.35] };
  } else if (pose === 'naruto') {
    const ph = t * 13.0;
    bob = Math.abs(Math.sin(ph)) * -0.04;
    lean = 0.44 * (spec.flip || 1);
    legs = { L: [Math.sin(ph) * 0.72, -0.35], R: [-Math.sin(ph) * 0.72, -0.35] };
    arms = { L: [-0.92, -0.2], R: [-1.05, -0.25] };
  } else if (pose === 'point') {
    arms = { L: [0.25, -0.15], R: [1.38 + Math.sin(t * 4) * 0.06, -0.1] };
  } else if (pose === 'shock') {
    bob = Math.sin(t * 9) * 0.012;
    arms = { L: [2.25, 0.35], R: [2.25, 0.35] };
  } else if (pose === 'clipboard' || pose === 'radar' || pose === 'binocs') {
    arms = { L: [0.55, -0.95], R: [0.78, -0.82] };
  }

  let cols = spec.cols, hat = spec.hat || 'none', shades = spec.shades || false,
    glasses = spec.glasses || false, tie = spec.tie || null, badge = spec.badge || false,
    alienHead = false;
  switch (spec.role) {
    case 'agent': cols = cols || PAL.mib; shades = true; tie = '#dc2626'; badge = true; break;
    case 'scientist': cols = cols || PAL.lab; glasses = true; badge = true; break;
    case 'camo': cols = cols || PAL.camo; hat = 'cap'; shades = true; break;
    case 'pilot': cols = cols || PAL.flight; hat = 'helmet'; badge = true; break;
    case 'president': cols = cols || PAL.navy; hat = 'none'; tie = '#dc2626'; badge = true; break;
    case 'farmer': cols = cols || PAL.yellow; hat = 'farmer'; break;
    case 'naruto': cols = cols || PAL.blue; hat = 'headband'; break;
    case 'reporter': cols = cols || PAL.purple; hat = 'fedora'; break;
    case 'alien': cols = ['#cbd5e1', '#94a3b8']; alienHead = true; break;
    default: cols = cols || PAL.blue;
  }

  drawStick(ctx, {
    ...spec,
    s, t, cols, hat, shades, glasses, tie, badge, alienHead, bob, lean, legs, arms,
    face: {
      eyes: pose === 'shock' ? 'wide' : (spec.eyes || 'normal'),
      mouth: talk ? 'talk' : (pose === 'shock' ? 'o' : (spec.mouth || 'smile')),
      blink,
      look: spec.look || [0, 0],
      browAng: spec.browAng || 0,
      ...(spec.face || {}),
    },
  });
}
