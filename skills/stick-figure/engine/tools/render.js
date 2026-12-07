// run from a reel folder: node <engine>/tools/render.js stills 1.5,3.2 | segments 0,4,8 | video out.mp4
// (Playwright comes from kit/node_modules: make.sh sets NODE_PATH, or set it yourself)
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs');
(async () => {
  const mode = process.argv[2];
  const args = ['--allow-file-access-from-files'];
  if (process.env.CI) args.push('--no-sandbox', '--disable-setuid-sandbox');
  const browser = await chromium.launch({ ...(process.env.CHROME ? { executablePath: process.env.CHROME } : {}), args });
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  page.on('console', m => console.log('[page]', m.text()));
  page.on('pageerror', e => console.log('[err]', e.message));
  await page.goto('file://' + process.cwd() + '/web/index.html');
  const dims = await page.evaluate(() => ({
    width: typeof W === 'number' ? W : 1080,
    height: typeof H === 'number' ? H : 1920,
    fps: typeof FPS === 'number' ? FPS : 30,
  }));
  const fps = dims.fps;
  await page.setViewportSize({ width: dims.width, height: dims.height });
  await page.evaluate(async () => {
    if (window.ASSETS_READY) await window.ASSETS_READY;
    await document.fonts.load('700 40px Poppins');
    await document.fonts.load('700 40px Lora');
    await document.fonts.load('600 40px Lora');
    await document.fonts.load('700 40px NotoSansDevanagari').catch(() => {});
  });
  const total = await page.evaluate(() => window.TOTAL_FRAMES);
  const grabQ = parseFloat(process.env.GRAB_Q || '0.88');
  const preset = process.env.FFMPEG_PRESET || 'fast';
  const crf = process.env.FFMPEG_CRF || '18';
  const threads = process.env.FFMPEG_THREADS || '1';
  const tuneArgs = process.env.FFMPEG_TUNE ? ['-tune', process.env.FFMPEG_TUNE] : [];

  async function pipeRange(ff, f0, f1, logEvery = 0) {
    if (f1 <= f0) { ff.stdin.end(); return new Promise(r => ff.on('close', r)); }
    const t0 = Date.now();
    let pending = page.evaluate(({ f, q }) => { renderFrame(f); return grab(q); }, { f: f0, q: grabQ });
    for (let f = f0; f < f1; f++) {
      const d = await pending;
      if (f + 1 < f1) pending = page.evaluate(({ f: nf, q }) => { renderFrame(nf); return grab(q); }, { f: f + 1, q: grabQ });
      const idx = d.indexOf(',');
      const buf = Buffer.from(d.slice(idx + 1), 'base64');
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
      if (logEvery && f % logEvery === 0) console.log(`frame ${f}/${total} ${((Date.now() - t0) / 1000).toFixed(0)}s`);
    }
    ff.stdin.end();
    return new Promise(r => ff.on('close', r));
  }

  if (mode === 'stills') {
    const times = process.argv[3].split(',').map(Number);
    fs.mkdirSync('stills', { recursive: true });
    for (const t of times) {
      const d = await page.evaluate(f => { renderFrame(f); return grab(.9); }, Math.min(total - 1, Math.max(0, Math.round(t * fps))));
      fs.writeFileSync(`stills/s_${t.toFixed(2)}.jpg`, Buffer.from(d.split(',')[1], 'base64'));
    }
  } else if (mode === 'segments') {
    // node render.js segments i,j,k  -> renders those shot indices to seg/shot_XXXX.mp4
    const ids = process.argv[3].split(',').map(Number);
    const shots = await page.evaluate(() => window.SHOT_SPANS || SHOTS.map(s => [s.start, s.end]));
    fs.mkdirSync('seg', { recursive: true });
    for (const id of ids) {
      const f0 = Math.round(shots[id][0] * fps), f1 = id === shots.length - 1 ? total : Math.round(shots[id][1] * fps);
      const tmp = `seg/shot_${String(id).padStart(4, '0')}.part.mp4`, fin = tmp.replace('.part', '');
      const ff = spawn('ffmpeg', [
        '-y', '-v', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
        '-c:v', 'libx264', '-preset', preset, ...tuneArgs, '-crf', crf, '-threads', threads, '-pix_fmt', 'yuv420p', '-r', String(fps), tmp,
      ], { stdio: ['pipe', 'inherit', 'inherit'] });
      const code = await pipeRange(ff, f0, f1);
      if (code === 0) fs.renameSync(tmp, fin); else console.log('ffmpeg failed', id);
      console.log('done shot', id, f1 - f0, 'frames');
    }
  } else {
    const outF = process.argv[3] || 'out_silent.mp4';
    const ff = spawn('ffmpeg', [
      '-y', '-v', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-preset', preset, ...tuneArgs, '-crf', crf, '-threads', threads, '-pix_fmt', 'yuv420p', outF,
    ], { stdio: ['pipe', 'inherit', 'inherit'] });
    await pipeRange(ff, 0, total, 100);
  }
  await browser.close();
})();
