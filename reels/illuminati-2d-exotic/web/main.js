/* Main 1920x1080 2D Exotic Documentary Frame Renderer (Playwright grab + sharded CI compatible) */
const cv = document.getElementById('c');
const ctx = cv.getContext('2d');
const E = window.EXOTIC2D;

function computeTotalDur() {
  if (SHOTS.length) return SHOTS[SHOTS.length - 1].end;
  if (typeof TOTAL_VO_DUR === 'number' && TOTAL_VO_DUR > 0) return TOTAL_VO_DUR + 1.4;
  return 60.0;
}

const TOTAL_DUR = computeTotalDur();
window.TOTAL_FRAMES = Math.max(1, Math.round(TOTAL_DUR * FPS));
window.SHOT_SPANS = SHOTS.map(s => [s.start, s.end]);

// O(log N) lookup for active shot & word slice by time
function findShotIndex(t) {
  let lo = 0, hi = SHOTS.length - 1;
  while (lo <= hi) {
    const mid = (lo + hi) >> 1;
    const s = SHOTS[mid];
    if (t < s.start) hi = mid - 1;
    else if (t >= s.end && mid < SHOTS.length - 1) lo = mid + 1;
    else return mid;
  }
  return Math.max(0, Math.min(SHOTS.length - 1, lo));
}

const WORDS_BY_LINE = new Map();
if (typeof WORDS !== 'undefined' && Array.isArray(WORDS)) {
  for (let i = 0; i < WORDS.length; i++) {
    const w = WORDS[i];
    const li = w.line || 0;
    if (!WORDS_BY_LINE.has(li)) WORDS_BY_LINE.set(li, []);
    WORDS_BY_LINE.get(li).push(w);
  }
}

function renderFrame(f) {
  const t = Math.max(0, Math.min(TOTAL_DUR, f / FPS));
  const si = findShotIndex(t);
  const shot = SHOTS[si] || SHOTS[0];
  const localT = Math.max(0, t - shot.start);
  const shotDur = Math.max(0.5, shot.end - shot.start);
  const m = E.MOODS[shot.mood] || E.MOODS.midnight_reel;

  ctx.save();
  // Sky / backdrop multi-stop gradient
  const sky = ctx.createLinearGradient(0, 0, 0, H);
  sky.addColorStop(0, m.skyTop);
  sky.addColorStop(1, m.skyBot);
  ctx.fillStyle = sky;
  ctx.fillRect(0, 0, W, H);

  // Subtle Ken Burns camera drift & optional tremor shake on dramatic hooks
  const kbZ = 1.0 + 0.032 * E.clamp(localT / shotDur, 0, 1);
  const driftX = Math.sin(t * 0.42 + si) * 8;
  const driftY = Math.cos(t * 0.36 + si) * 5;
  const shakeEnv = shot.shake && localT < 0.75 ? (1 - localT / 0.75) * 9 : 0;
  const sx = shakeEnv ? Math.sin(t * 68) * shakeEnv : 0;
  const sy = shakeEnv ? Math.cos(t * 59) * shakeEnv : 0;

  ctx.save();
  ctx.translate(W / 2 + driftX + sx, H / 2 + driftY + sy);
  ctx.scale(kbZ, kbZ);
  ctx.translate(-W / 2, -H / 2);

  // Layer 1: Bespoke animated 2D Exotic biome artwork
  E.drawBiome(ctx, shot.bg, m, t, 100 + si * 17);

  // Layer 2: Curated archival photo inside animated 2D frame (never fullscreen)
  E.drawEvidenceProp(ctx, shot, m, t, localT, shotDur);

  // Layer 3: Expressive 7-style animated typography + context note
  E.drawKineticHeadline(ctx, shot, m, t, localT);

  ctx.restore();

  // Layer 4: Smooth wipe transition fade-in on chapter shift (0.28s)
  if (localT < 0.25 && si > 0) {
    const fade = 1 - localT / 0.25;
    ctx.fillStyle = `rgba(10, 8, 16, ${(fade * 0.42).toFixed(3)})`;
    ctx.fillRect(0, 0, W, H);
  }

  // Layer 5: Final End-Card dim & @HARDTORELATE highlight
  const isOutro = si >= SHOTS.length - 1;
  const outroP = isOutro ? E.clamp((localT - 1.2) / Math.max(1.5, shotDur - 1.2), 0, 1) : 0;
  E.applyPostAndGrain(ctx, t, m, isOutro, outroP);

  // Layer 6: Chrome (chapter pill + verified/myth badge + corner-hopping @HARDTORELATE)
  E.drawChrome(ctx, shot, m, t);

  // Layer 7: Synced Hindi/Bilingual Word-Highlighted Captions
  const activeLine = (typeof LINES !== 'undefined' && LINES[shot.lineIdx]) ? LINES[shot.lineIdx] : null;
  const activeWords = WORDS_BY_LINE.get(shot.lineIdx) || [];
  E.drawCaptions(ctx, activeLine, activeWords, m, t);

  ctx.restore();
}

function grab(q = 0.88) {
  return cv.toDataURL('image/jpeg', q);
}

window.renderFrame = renderFrame;
window.grab = grab;
