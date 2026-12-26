// Renderiza uma cena HTML animada (CSS/Web Animations) quadro a quadro, sem depender do relógio:
// pausa todas as animações e avança currentTime = t para cada quadro. Saída: mp4 (libx264) via ffmpeg.
// Uso: node motion/render.js cena.html duracao_s saida.mp4 [fps=30] [largura=1920] [altura=1080]
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
(async () => {
  const [html, dur, out, fpsArg, wArg, hArg] = process.argv.slice(2);
  const fps = Number(fpsArg || 30), W = Number(wArg || 1920), H = Number(hArg || 1080);
  const n = Math.round(Number(dur) * fps);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: W, height: H } });
  await page.goto('file://' + path.resolve(html));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(150);
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let i = 0; i < n; i++) {
    const t = (i / fps) * 1000;
    await page.evaluate((t) => {
      for (const a of document.getAnimations()) { a.pause(); a.currentTime = t; }
      if (window.quadro) window.quadro(t / 1000);
    }, t);
    const buf = await page.screenshot({ type: 'jpeg', quality: 92 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  }
  ff.stdin.end();
  await new Promise(r => ff.on('close', r));
  await browser.close();
})();
