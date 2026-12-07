// ---------- compositor: shots, transitions, multilingual captions, grade ----------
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
  ? TOTAL_VO_DUR + 0.75
  : (WARP ? WARP.new_end + 0.6 : SHOTS[SHOTS.length - 1].end);
window.SHOT_SPANS = SHOTS.map((s, i) => [toNew(s.start), i === SHOTS.length - 1 ? DUR : toNew(s.end)]);
const TOTAL_FRAMES = Math.round(DUR * FPS);

// grain tiles
const grains = [];
for (let k = 0; k < 4; k++) {
  const g = document.createElement('canvas'); g.width = g.height = 256;
  const gc = g.getContext('2d'); const id = gc.createImageData(256, 256); const R = rng(k + 11);
  for (let i = 0; i < id.data.length; i += 4) {
    const v = 128 + (R() - .5) * 120;
    id.data[i] = id.data[i + 1] = id.data[i + 2] = v; id.data[i + 3] = 255;
  }
  gc.putImageData(id, 0, 0); grains.push(g);
}

// captions: 1-3 word chunks
const CHUNKS = (() => {
  const ch = []; let cur = null;
  WORDS.forEach((w, i) => {
    const prev = WORDS[i - 1];
    const brk = !cur || cur.words.length >= 2 || (cur.text + ' ' + w.w).length > 15
      || /[.,?!।]$/.test(prev ? prev.w : '') || (prev && prev.line !== w.line);
    if (brk) { cur = { words: [w], text: w.w, s: w.s, e: w.e }; ch.push(cur); }
    else { cur.words.push(w); cur.text += ' ' + w.w; cur.e = w.e; }
  });
  ch.forEach((c, i) => { const n = ch[i + 1]; c.e = n && n.s - c.e < .5 ? n.s : c.e + .25; });
  return ch;
})();

// Preserve Devanagari matras/combining marks (\p{M}) alongside letters (\p{L}) and digits (\p{N})
const capText = s => s
  .replace(/[-\u2013\u2014]/g, ' ')
  .replace(/[^\p{L}\p{M}\p{N}% ]/gu, '')
  .replace(/\s+/g, ' ')
  .trim();

const CAP_FONT = "'Poppins', 'NotoSansDevanagari', sans-serif";
const HIGHLIGHT_RE = /^(mysterious|private|permission|invitation|luxury|black|wristband|privacy|security|strange|announcement|12|7|anonymous)$/i;

function drawCaption(ctx, t) {
  const c = CHUNKS.find(c => t >= c.s && t < c.e); if (!c) return;
  const txt = capText(c.text); if (!txt) return;
  const k = clamp((t - c.s) / .1); const sc = .84 + .16 * backOut(k);
  const isAccent = txt.split(' ').some(w => HIGHLIGHT_RE.test(w));
  const fillCol = isAccent ? '#ffd84d' : '#ffffff';
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.translate(540, 1345); ctx.scale(sc, sc);
  ctx.font = `700 66px ${CAP_FONT}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.shadowColor = 'rgba(0,0,0,.68)'; ctx.shadowBlur = 20; ctx.shadowOffsetY = 6;
  ctx.lineWidth = 14; ctx.strokeStyle = '#14111a'; ctx.lineJoin = 'round'; ctx.strokeText(txt, 0, 0);
  ctx.shadowColor = 'transparent';
  ctx.fillStyle = fillCol; ctx.fillText(txt, 0, 0);
  ctx.restore();
}

function renderShot(ctx, i, t) {
  const s = SHOTS[i];
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over'; ctx.filter = 'none';
  ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  ctx.save(); s.draw(ctx, t - s.start, t, s.end - s.start); ctx.restore();
}

function blit(src, dx, blur) {
  const n = blur > 2 ? 9 : 1;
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
  const tNew = f / FPS; const t = Math.min(toOld(tNew), SHOTS[SHOTS.length - 1].end - 1e-3);
  let i = SHOTS.findIndex(s => t >= s.start && t < s.end); if (i < 0) i = SHOTS.length - 1;
  const s = SHOTS[i];
  const WT = .18;
  out.setTransform(1, 0, 0, 1, 0, 0); out.fillStyle = '#000'; out.fillRect(0, 0, W, H);
  let dx = 0, blur = 0;
  if (s.tr === 'whip' && i < SHOTS.length - 1 && t > s.end - WT) {
    const p = easeIn((t - (s.end - WT)) / WT); dx = -p * 420; blur = p * 260;
  }
  const prev = SHOTS[i - 1];
  if (prev && prev.tr === 'whip' && t < s.start + WT) {
    const p = 1 - easeOut((t - s.start) / WT); dx = p * 420; blur = p * 260;
  }
  renderShot(bctx, i, t);
  blit(buf, dx, blur);
  out.save(); out.setTransform(1, 0, 0, 1, 0, 0);
  const g = out.createRadialGradient(540, 900, 480, 540, 960, 1250);
  g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(6,5,16,.38)');
  out.fillStyle = g; out.fillRect(0, 0, W, H);
  out.globalCompositeOperation = 'overlay'; out.globalAlpha = .065;
  const gr = grains[f % 4]; const pat = out.createPattern(gr, 'repeat');
  out.fillStyle = pat; out.translate((f * 37) % 256, (f * 91) % 256); out.fillRect(-256, -256, W + 512, H + 512);
  out.restore();
  drawCaption(out, tNew);
}
window.renderFrame = renderFrame; window.TOTAL_FRAMES = TOTAL_FRAMES; window.DUR = DUR;
window.grab = (q = .93) => canvas.toDataURL('image/jpeg', q);
