// Capture 1920x1080 PNG snapshots of the click-driven workflow slide by
// programmatically clicking the Next button between captures.
//   node export/snapshot_workflow.mjs <url>
// Outputs export/wf-snap-{1..N}.png — one per step, until Next is disabled
// or no further progress is observed.
import { spawn } from 'node:child_process';
import { writeFileSync, mkdirSync, existsSync, rmSync } from 'node:fs';
import { setTimeout as sleep } from 'node:timers/promises';

const CHROME = ['C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
                'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe'].find(existsSync);
const URL = process.argv[2] || 'http://127.0.0.1:8099/aims-od-workflow/index.html';
const PORT = 9700 + Math.floor(performance.now() % 200);
const W = 1920, H = 1080;

mkdirSync('export', { recursive: true });
// Clear any previous workflow snaps
for (const f of [...Array(30).keys()].map(i => `export/wf-snap-${i + 1}.png`)) { try { rmSync(f); } catch {} }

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
await sleep(800);

const MAX_STEPS = 20;
let captured = 0;
let lastHash = '';

for (let i = 1; i <= MAX_STEPS; i++) {
  // Wait briefly for any per-step animation to settle
  await sleep(650);
  // Capture
  const shot = await cmd('Page.captureScreenshot', { format: 'png', captureBeyondViewport: false });
  if (!shot.result?.data) break;
  // Skip a duplicate-of-previous capture (means Next did not advance)
  const hashRes = await cmd('Runtime.evaluate', { expression: `(document.getElementById('nextBtn')||{}).disabled === true ? 'END' : (document.body.innerText.slice(0,300))`, returnByValue: true });
  const sig = hashRes.result?.result?.value || '';
  if (sig === lastHash || sig === 'END') {
    if (i > 1) { console.log(`  (step ${i} duplicates previous or Next disabled — stopping)`); break; }
  }
  lastHash = sig;
  writeFileSync(`export/wf-snap-${i}.png`, Buffer.from(shot.result.data, 'base64'));
  console.log(`  ✓ wf-snap-${i}.png`);
  captured = i;
  // Click Next
  const click = await cmd('Runtime.evaluate', { expression: `(function(){var b=document.getElementById('nextBtn');if(!b||b.disabled)return 'NONE';b.click();return 'OK';})()`, returnByValue: true });
  if (click.result?.result?.value !== 'OK') { console.log('  (no more Next — done)'); break; }
}

console.log(`captured ${captured} workflow phase(s).`);
try { await cmd('Browser.close'); } catch {}
sock.close(); chrome.kill('SIGKILL');
process.exit(0);
