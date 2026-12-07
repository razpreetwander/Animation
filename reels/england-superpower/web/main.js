// ---------- Fast 16:9 Compositor: shots, whip transitions, Devanagari/English captions, cached grade ----------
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

// Precompute static widescreen radial vignette ONCE (avoids 2M-pixel gradient & overlay cost per frame)
const vigCan = document.createElement('canvas');
vigCan.width = W; vigCan.height = H;
(() => {
  const vc = vigCan.getContext('2d');
  const g = vc.createRadialGradient(W / 2, H * 0.48, H * 0.42, W / 2, H / 2, W * 0.62);
  g.addColorStop(0, 'rgba(0,0,0,0)');
  g.addColorStop(1, 'rgba(8,6,18,0.34)');
  vc.fillStyle = g;
  vc.fillRect(0, 0, W, H);
})();

// Captions: 1-3 word brisk documentary chunks
const CHUNKS = (() => {
  const ch = []; let cur = null;
  WORDS.forEach((w, i) => {
    const prev = WORDS[i - 1];
    const brk = !cur || cur.words.length >= 3 || (cur.text + ' ' + w.w).length > 18
      || /[.,?!।—]$/.test(prev ? prev.w : '') || (prev && prev.line !== w.line);
    if (brk) { cur = { words: [w], text: w.w, s: w.s, e: w.e }; ch.push(cur); }
    else { cur.words.push(w); cur.text += ' ' + w.w; cur.e = w.e; }
  });
  ch.forEach((c, i) => { const n = ch[i + 1]; c.e = n && n.s - c.e < .45 ? n.s : c.e + .22; });
  return ch;
})();

const capText = s => s
  .replace(/[-\u2013\u2014]/g, ' ')
  .replace(/[^\p{L}\p{M}\p{N}% ]/gu, '')
  .replace(/\s+/g, ' ')
  .trim();

const CAP_FONT = "'Poppins', 'NotoSansDevanagari', sans-serif";
const ACCENT_RE = /^(england|superpower|1066|1215|1348|1485|1534|1588|1600|1607|1649|1688|1689|1694|1707|1757|1776|1805|1815|1851|1857|1943|1947|1997|30|50|45|4%|25%|14|magna|armada|plassey|waterloo|trafalgar|napoleon|elizabeth|bank|law|trust|ब्रिटेन|इंग्लैंड|समंदर|नौसेना|कानून|भरोसा|आजाद|साम्राज्य)$/i;

function drawCaption(ctx, t) {
  const c = CHUNKS.find(c => t >= c.s && t < c.e); if (!c) return;
  const txt = capText(c.text); if (!txt) return;
  const k = clamp((t - c.s) / .08); const sc = .88 + .12 * backOut(k);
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
  ctx.fillStyle = 'rgba(10, 12, 22, 0.72)';
  ctx.beginPath(); ctx.roundRect(-tw / 2, -40, tw, 80, 16); ctx.fill();
  ctx.lineWidth = 2; ctx.strokeStyle = 'rgba(255,255,255,0.16)'; ctx.stroke();

  ctx.lineWidth = 10; ctx.strokeStyle = '#0e0c14'; ctx.lineJoin = 'round'; ctx.strokeText(txt, 0, 2);
  ctx.fillStyle = fillCol; ctx.fillText(txt, 0, 2);
  ctx.restore();
}

function renderShot(ctx, i, t) {
  const s = SHOTS[i];
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over'; ctx.filter = 'none';
  ctx.fillStyle = '#0b0e18'; ctx.fillRect(0, 0, W, H);
  ctx.save(); s.draw(ctx, t - s.start, t, s.end - s.start); ctx.restore();
}

function blit(src, dx, blur) {
  const n = blur > 2 ? 7 : 1;
  out.save(); out.setTransform(1, 0, 0, 1, 0, 0);
  for (let k = 0; k < n; k++) {
    const off = n > 1 ? (k / (n - 1) - .5) * blur : 0;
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
  const WT = .18;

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
    out.fillStyle = '#0b0e18'; out.fillRect(0, 0, W, H);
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
window.grab = (q = .85) => canvas.toDataURL('image/jpeg', q);
