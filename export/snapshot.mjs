// Capture full-resolution (1920x1080) PNG snapshots of the slide at key
// animation moments, by pausing the page after each phase has happened.
//   node export/snapshot.mjs <url>
// Outputs export/snap-{1..5}.png — one per phase.
import { spawn } from 'node:child_process';
import { writeFileSync, mkdirSync } from 'node:fs';
import { existsSync } from 'node:fs';
import { setTimeout as sleep } from 'node:timers/promises';

const CHROME = ['C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
                'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe'].find(existsSync);
const URL = process.argv[2] || 'http://127.0.0.1:8099/aims-od-architecture/index.html';
const PORT = 9600 + Math.floor(performance.now() % 200);
const W = 1920, H = 1080;

mkdirSync('export', { recursive: true });

const chrome = spawn(CHROME, ['--headless=new', '--disable-gpu', '--hide-scrollbars',
  '--no-first-run', '--no-default-browser-check',
  `--remote-debugging-port=${PORT}`, `--window-size=${W},${H}`,
  '--force-device-scale-factor=1', 'about:blank'], { stdio: 'ignore' });

async function wsUrl() {
  for (let i = 0; i < 60; i++) {
    try { const l = await (await fetch(`http://127.0.0.1:${PORT}/json`)).json();
          const p = l.find(t => t.type === 'page'); if (p) return p.webSocketDebuggerUrl; } catch {}
    await sleep(200);
  } throw new Error('no devtools target');
}
const sock = new WebSocket(await wsUrl());
await new Promise((r, j) => { sock.onopen = r; sock.onerror = j; });
let id = 0; const pend = new Map();
sock.onmessage = e => { const m = JSON.parse(e.data); if (m.id && pend.has(m.id)) { pend.get(m.id)(m); pend.delete(m.id); } };
const cmd = (method, params = {}) => { const i = ++id; sock.send(JSON.stringify({ id: i, method, params })); return new Promise(r => pend.set(i, r)); };

await cmd('Page.enable');
await cmd('Network.enable'); await cmd('Network.setCacheDisabled', { cacheDisabled: true });
await cmd('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false });
await cmd('Page.navigate', { url: URL + (URL.includes('?') ? '&' : '?') + 'cb=' + PORT + Math.floor(performance.now()) });
await cmd('Runtime.evaluate', { expression: 'document.fonts.ready.then(()=>1)', awaitPromise: true });
await sleep(600);

// Phases to capture, in animation order. Times are cumulative from the loop start
// in the page's own animation; we pause AFTER each one has clearly happened.
const phases = [
  { name: 'deploy',   waitMs: 2400, label: 'Phase 1 · Model deploy' },
  { name: 'request',  waitMs: 4400, label: 'Phase 2 · Prediction request' },
  { name: 'predict',  waitMs: 7400, label: 'Phase 3 · Risk prediction' },
  { name: 'response', waitMs: 9600, label: 'Phase 4 · Response' },
  { name: 'result',   waitMs: 12200, label: 'Phase 5 · Result' },
];

const start = performance.now();
for (let i = 0; i < phases.length; i++) {
  const p = phases[i];
  while (performance.now() - start < p.waitMs) await sleep(40);
  const r = await cmd('Page.captureScreenshot', { format: 'png', captureBeyondViewport: false });
  if (r.result?.data) writeFileSync(`export/snap-${i + 1}-${p.name}.png`, Buffer.from(r.result.data, 'base64'));
  console.log(`  ✓ snap-${i + 1}-${p.name}.png  (${p.label})`);
}

try { await cmd('Browser.close'); } catch {}
sock.close(); chrome.kill('SIGKILL');
process.exit(0);
