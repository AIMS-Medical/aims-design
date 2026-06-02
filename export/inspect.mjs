import { spawn } from 'node:child_process';
import { existsSync } from 'node:fs';
import { setTimeout as sleep } from 'node:timers/promises';
const CHROME=['C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe','C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe'].find(existsSync);
const URL=process.argv[2];const PORT=9400+Math.floor(performance.now()%150);
const chrome=spawn(CHROME,['--headless=new','--disable-gpu',`--remote-debugging-port=${PORT}`,'--window-size=1280,720','about:blank'],{stdio:'ignore'});
async function ws(){for(let i=0;i<60;i++){try{const l=await(await fetch(`http://127.0.0.1:${PORT}/json`)).json();const p=l.find(t=>t.type==='page');if(p)return p.webSocketDebuggerUrl;}catch{}await sleep(200);}throw 0;}
const sock=new WebSocket(await ws());await new Promise((r,j)=>{sock.onopen=r;sock.onerror=j;});
let id=0;const pend=new Map();sock.onmessage=e=>{const m=JSON.parse(e.data);if(m.id&&pend.has(m.id)){pend.get(m.id)(m);pend.delete(m.id);}};
const cmd=(method,params={})=>{const i=++id;sock.send(JSON.stringify({id:i,method,params}));return new Promise(r=>pend.set(i,r));};
await cmd('Page.enable');await cmd('Emulation.setDeviceMetricsOverride',{width:1280,height:720,deviceScaleFactor:1,mobile:false});
await cmd('Network.enable');await cmd('Network.setCacheDisabled',{cacheDisabled:true});
await cmd('Page.navigate',{url:URL+(URL.includes('?')?'&':'?')+'cb='+id+Math.floor(performance.now())});await cmd('Runtime.evaluate',{expression:'document.fonts.ready.then(()=>1)',awaitPromise:true});await sleep(800);
const expr=`(function(){var s=document.getElementById('slide');var cs=getComputedStyle(s);var out={innerWidth:window.innerWidth,slideOffset:s.offsetWidth,slideComputedWidth:cs.width,slideTransform:cs.transform,boardOffset:document.querySelector('.board').offsetWidth,metaOffset:document.querySelector('.hc-card .meta').offsetWidth};return out;})()`;
const res=await cmd('Runtime.evaluate',{expression:expr,returnByValue:true});
const rr=res.result||{};
console.log(JSON.stringify(rr.exceptionDetails?rr.exceptionDetails:(rr.result&&rr.result.value),null,2));
try{await cmd('Browser.close');}catch{}sock.close();chrome.kill('SIGKILL');process.exit(0);
