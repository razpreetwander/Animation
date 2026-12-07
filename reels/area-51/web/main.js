// ---------- Light-Mode 16:9 Compositor with Captions, Pop Motion & Living Micro-Dust ----------
const canvas = document.getElementById('c'); canvas.width = W; canvas.height = H;
const out = canvas.getContext('2d');
const buf = document.createElement('canvas'); buf.width = W; buf.height = H; const bctx = buf.getContext('2d');
const WARP = window.WARP || null;

function warpMap(x, from, to) {
  const A = WARP.anchors;
  if (x <= A[0][from]) return x - A[0][from] + A[0][to];
  for (let i = 0; i < A.length - 1; i++) {
    if (x <= A[i + 1][from]) {
      const k = (x - A[i][from]) / (A[i + 1][from] - A[i][from]);
      return A[i][to] + k * (A[i + 1][to] - A[i][to]);
    }
  }
  const L = A[A.length - 1];
  return x - L[from] + L[to];
}

const toOld = t => WARP ? warpMap(t, 1, 0) : t;
const toNew = t => WARP ? warpMap(t, 0, 1) : t;
const DUR = (typeof TOTAL_VO_DUR !== 'undefined' && TOTAL_VO_DUR > 0)
  ? TOTAL_VO_DUR + 1.2
  : (WARP ? WARP.new_end + 0.6 : SHOTS[SHOTS.length - 1].end);
window.SHOT_SPANS = SHOTS.map((s, i) => [toNew(s.start), i === SHOTS.length - 1 ? DUR : toNew(s.end)]);
const TOTAL_FRAMES = Math.round(DUR * FPS);

const vigCan = document.createElement('canvas');
vigCan.width = W; vigCan.height = H;
(() => {
  const vc = vigCan.getContext('2d');
  const g = vc.createRadialGradient(W / 2, H * 0.48, H * 0.45, W / 2, H / 2, W * 0.68);
  g.addColorStop(0, 'rgba(255,255,255,0)');
  g.addColorStop(1, 'rgba(30,41,59,0.14)');
  vc.fillStyle = g;
  vc.fillRect(0, 0, W, H);
})();

const CHUNKS = (() => {
  const ch = []; let cur = null;
  WORDS.forEach((w, i) => {
    const prev = WORDS[i - 1];
    const brk = !cur || cur.words.length >= 3 || (cur.text + ' ' + w.w).length > 18
      || /[.,?!।—]$/.test(prev ? prev.w : '') || (prev && prev.line !== w.line);
    if (brk) { cur = { words: [w], text: w.w, s: w.s, e: w.e }; ch.push(cur); }
    else { cur.words.push(w); cur.text += ' ' + w.w; cur.e = w.e; }
  });
  ch.forEach((c, i) => { const n = ch[i + 1]; c.e = n && n.s - c.e < 0.45 ? n.s : c.e + 0.22; });
  return ch;
})();

const capText = s => s
  .replace(/[-\u2013\u2014]/g, ' ')
  .replace(/[^\p{L}\p{M}\p{N}% ]/gu, '')
  .replace(/\s+/g, ' ')
  .trim();

const CAP_FONT = "'Poppins', 'NotoSansDevanagari', sans-serif";
const ACCENT_RE = /^(area|51|ufo|uap|cia|roswell|mogul|groom|lake|oxcart|sr71|f117|lazar|element|115|moscovium|stealth|janet|camo|obama|clinton|2013|2019|2020|2024|1947|1955|1960|1962|1989|naruto|blue|book|aaro|top|secret|एलियन|तश्तरी|राज़|सैटेलाइट|गुप्त|अड्डा|नेवाडा)$/i;

function drawCaption(ctx, t) {
  const c = CHUNKS.find(c => t >= c.s && t < c.e);
  if (!c) return;
  const txt = capText(c.text);
  if (!txt) return;
  const k = clamp((t - c.s) / 0.08);
  const sc = 0.86 + 0.14 * backOut(k);
  const hasAccent = txt.split(' ').some(w => ACCENT_RE.test(w));
  const fillCol = hasAccent ? '#ffd84d' : '#ffffff';

  ctx.save();
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.translate(W / 2, 958);
  ctx.scale(sc, sc);
  ctx.font = `700 54px ${CAP_FONT}`;
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';

  const tw = Math.min(1500, ctx.measureText(txt).width + 64);
  ctx.fillStyle = 'rgba(15, 23, 42, 0.88)';
  ctx.beginPath(); ctx.roundRect(-tw / 2, -40, tw, 80, 18); ctx.fill();
  ctx.lineWidth = 2.5; ctx.strokeStyle = 'rgba(255,255,255,0.28)'; ctx.stroke();

  ctx.lineWidth = 8; ctx.strokeStyle = '#0f172a'; ctx.lineJoin = 'round'; ctx.strokeText(txt, 0, 2);
  ctx.fillStyle = fillCol; ctx.fillText(txt, 0, 2);
  ctx.restore();
}

function renderShot(ctx, i, t) {
  const s = SHOTS[i];
  const lt = t - s.start;
  const dur = s.end - s.start;
  window._tNow = t;

  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over'; ctx.filter = 'none';
  ctx.fillStyle = '#eff7ff'; ctx.fillRect(0, 0, W, H);
  ctx.save();
  const breath = 1 + Math.sin(lt * 1.45) * 0.01;
  const style = (i * 5 + 3) % 4;
  ctx.translate(W / 2, H / 2);
  if (lt < 0.34) {
    const u = lt / 0.34;
    if (style === 0) { const sc = 0.90 + 0.10 * backOut(u); ctx.scale(sc * breath, sc * breath); }
    else if (style === 1) { ctx.scale(breath, breath); ctx.translate((1 - easeOut(u)) * 55, 0); }
    else if (style === 2) { const sc = 1.07 - 0.07 * easeOut(u); ctx.scale(sc * breath, sc * breath); }
    else { ctx.scale(breath, breath); ctx.translate(0, (1 - backOut(u)) * 32); }
  } else {
    ctx.scale(breath, breath);
  }
  ctx.translate(-W / 2, -H / 2);
  s.draw(ctx, lt, t, dur);
  ctx.restore();
}

function blit(src, dx, blur) {
  const n = blur > 2 ? 7 : 1;
  out.save(); out.setTransform(1, 0, 0, 1, 0, 0);
  for (let k = 0; k < n; k++) {
    const off = n > 1 ? (k / (n - 1) - 0.5) * blur : 0;
    out.globalAlpha = 1 / (k + 1);
    const x = dx + off;
    out.drawImage(src, x, 0);
    if (x > 0) out.drawImage(src, x - W, 0);
    if (x < 0) out.drawImage(src, x + W, 0);
  }
  out.restore();
}

function renderFrame(f) {
  const tNew = f / FPS;
  const t = Math.min(toOld(tNew), SHOTS[SHOTS.length - 1].end - 1e-3);
  let i = SHOTS.findIndex(s => t >= s.start && t < s.end);
  if (i < 0) i = SHOTS.length - 1;
  const s = SHOTS[i];
  const WT = 0.18;

  let dx = 0, blur = 0;
  if (s.tr === 'whip' && i < SHOTS.length - 1 && t > s.end - WT) {
    const p = easeIn((t - (s.end - WT)) / WT); dx = -p * 520; blur = p * 280;
  }
  const prev = SHOTS[i - 1];
  if (prev && prev.tr === 'whip' && t < s.start + WT) {
    const p = 1 - easeOut((t - s.start) / WT); dx = p * 520; blur = p * 280;
  }

  if (dx === 0 && blur === 0) {
    renderShot(out, i, t);
  } else {
    out.setTransform(1, 0, 0, 1, 0, 0);
    out.fillStyle = '#eff7ff'; out.fillRect(0, 0, W, H);
    renderShot(bctx, i, t);
    blit(buf, dx, blur);
  }

  out.setTransform(1, 0, 0, 1, 0, 0);
  out.drawImage(vigCan, 0, 0);
  drawCaption(out, tNew);
}

window.renderFrame = renderFrame;
window.TOTAL_FRAMES = TOTAL_FRAMES;
window.DUR = DUR;
window.grab = (q = 0.86) => canvas.toDataURL('image/jpeg', q);
