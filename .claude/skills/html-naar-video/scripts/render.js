#!/usr/bin/env node
// Rendert een HTML-pagina met CSS-animaties (of een window.seek(ms)-functie) frame per frame naar MP4.
// Gebruik: node render.js <pagina.html> <uit.mp4> [--seconden 6] [--fps 30] [--breedte 1080] [--hoogte 1920]
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
const fs = require('fs');

function arg(naam, standaard) {
  const i = process.argv.indexOf('--' + naam);
  return i > -1 ? Number(process.argv[i + 1]) : standaard;
}

(async () => {
  const [invoer, uitvoer] = process.argv.slice(2).filter((a, i, all) => !a.startsWith('--') && !(all[i - 1] || '').startsWith('--'));
  if (!invoer || !uitvoer) {
    console.error('Gebruik: node render.js <pagina.html> <uit.mp4> [--seconden 6] [--fps 30] [--breedte 1080] [--hoogte 1920]');
    process.exit(1);
  }
  if (!fs.existsSync(invoer)) { console.error('Bestand niet gevonden: ' + invoer); process.exit(1); }
  const seconden = arg('seconden', 6), fps = arg('fps', 30);
  const breedte = arg('breedte', 1080), hoogte = arg('hoogte', 1920);
  const frames = Math.round(seconden * fps);

  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: breedte, height: hoogte } });
  await page.goto('file://' + path.resolve(invoer), { waitUntil: 'load' });
  await page.evaluate(() => document.fonts && document.fonts.ready);
  await page.evaluate(() => document.getAnimations().forEach(a => a.pause()));

  const ffmpeg = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-',
    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', uitvoer], { stdio: ['pipe', 'inherit', 'inherit'] });

  for (let f = 0; f < frames; f++) {
    const ms = (f / fps) * 1000;
    await page.evaluate(t => {
      if (typeof window.seek === 'function') window.seek(t);
      document.getAnimations().forEach(a => { a.pause(); a.currentTime = t; });
    }, ms);
    const png = await page.screenshot({ type: 'png' });
    if (!ffmpeg.stdin.write(png)) await new Promise(r => ffmpeg.stdin.once('drain', r));
  }
  ffmpeg.stdin.end();
  const code = await new Promise(r => ffmpeg.on('close', r));
  await browser.close();
  if (code !== 0) { console.error('ffmpeg faalde (code ' + code + ')'); process.exit(code); }
  console.log(`Klaar: ${uitvoer} (${frames} frames, ${seconden}s, ${breedte}x${hoogte})`);
})().catch(e => { console.error(e); process.exit(1); });
