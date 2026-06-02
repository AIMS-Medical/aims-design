// Records the running AIMS-OD slide to JPEG frames via Chrome DevTools Protocol.
// No npm dependencies: drives the installed Chrome over CDP using Node's built-in
// WebSocket and fetch. Usage:
//   node export/record.mjs <url> <durationSeconds> <fps>
import { spawn } from 'node:child_process';
import { writeFileSync, mkdirSync, rmSync, existsSync } from 'node:fs';
import { setTimeout as sleep } from 'node:timers/promises';

const CHROME_CANDIDATES = [
  'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
  'C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe',
  'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe',
];
const CHROME = CHROME_CANDIDATES.find(existsSync);
if (!CHROME) { console.error('No Chrome/Edge found'); process.exit(1); }

const URL = process.argv[2] || 'http://127.0.0.1:8099/aims-od-architecture/index.html';
const DURATION = Number(process.argv[3] || 40);
const FPS = Number(process.argv[4] || 20);
const PORT = 9500 + Math.floor(performance.now() % 200), W = 1280, H = 720, OUT = 'export/frames';

rmSync(OUT, { recursive: true, force: true });
mkdirSync(OUT, { recursive: true });

const chrome = spawn(CHROME, [
  '--headless=new', '--disable-gpu', '--hide-scrollbars', '--mute-audio',
  '--no-first-run', '--no-default-browser-check',
  `--remote-debugging-port=${PORT}`, `--window-size=${W},${H}`,
  '--force-device-scale-factor=1', 'about:blank',
], { stdio: 'ignore' });

async function pageWsUrl() {
  for (let i = 0; i < 60; i++) {
    try {
      const list = await (await fetch(`http://127.0.0.1:${PORT}/json`)).json();
      const page = list.find(t => t.type === 'page');
      if (page?.webSocketDebuggerUrl) return page.webSocketDebuggerUrl;
    } catch {}
    await sleep(200);
  }
  throw new Error('DevTools page target not found');
}

const ws = new WebSocket(await pageWsUrl());
await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
let _id = 0; const pending = new Map();
ws.onmessage = ev => { const m = JSON.parse(ev.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } };
const cmd = (method, params = {}) => { const id = ++_id; ws.send(JSON.stringify({ id, method, params })); return new Promise(r => pending.set(id, r)); };

await cmd('Page.enable');
await cmd('Network.enable'); await cmd('Network.setCacheDisabled', { cacheDisabled: true });
// Force an exact WxH layout viewport so the 1920x1080 slide scales to fill the
// frame with no letterboxing (Chrome's window-size alone is not pixel-exact headless).
await cmd('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false });
await cmd('Page.navigate', { url: URL + (URL.includes('?') ? '&' : '?') + 'cb=' + PORT + Math.floor(performance.now()) });
// Wait for web fonts so the first frames are styled, then align with the page's
// own 300ms kickoff so capture begins right as the model-deploy step starts.
await cmd('Runtime.evaluate', { expression: 'document.fonts.ready.then(()=>true)', awaitPromise: true });
await sleep(520);

const total = Math.round(FPS * DURATION), interval = 1000 / FPS;
for (let i = 0; i < total; i++) {
  const t0 = Date.now();
  const r = await cmd('Page.captureScreenshot', { format: 'jpeg', quality: 80, captureBeyondViewport: false });
  if (r.result?.data) writeFileSync(`${OUT}/f${String(i).padStart(5, '0')}.jpg`, Buffer.from(r.result.data, 'base64'));
  const dt = Date.now() - t0;
  if (dt < interval) await sleep(interval - dt);
  if (i % 20 === 0) process.stdout.write(`\rframe ${i + 1}/${total}`);
}
console.log(`\ncaptured ${total} frames @ ${FPS}fps -> ${OUT}`);
try { await cmd('Browser.close'); } catch {}
ws.close(); chrome.kill('SIGKILL');
process.exit(0);
