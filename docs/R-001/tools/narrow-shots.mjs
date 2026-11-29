// 390 px narrow-viewport screenshots, offline, same launch/network settings as browser-check.ts.
// usage: node tools/narrow-shots.mjs <file.html> <outDir>
import { spawn } from "node:child_process";
import { mkdtempSync, writeFileSync, mkdirSync, rmSync } from "node:fs";
import { tmpdir } from "node:os"; import { join, resolve } from "node:path"; import { pathToFileURL } from "node:url";
const [file, outDir] = process.argv.slice(2); mkdirSync(outDir, { recursive: true });
const chrome = process.env.CHROME || "google-chrome";
const profile = mkdtempSync(join(tmpdir(), "narrow-"));
const proc = spawn(chrome, ["--headless=new", "--remote-debugging-port=0", `--user-data-dir=${profile}`, "--no-first-run",
  "--no-default-browser-check", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
  "--proxy-server=http://127.0.0.1:9", "--proxy-bypass-list=<-loopback>", "about:blank"], { stdio: ["ignore", "ignore", "pipe"] });
const wsUrl = await new Promise((res, rej) => { let b = ""; const t = setTimeout(() => rej(new Error("no chrome")), 20000);
  proc.stderr.on("data", d => { b += d; const m = b.match(/DevTools listening on (ws:\/\/\S+)/); if (m) { clearTimeout(t); res(m[1]); } }); });
const ws = new WebSocket(wsUrl); await new Promise(r => ws.addEventListener("open", r, { once: true }));
let seq = 0; const pend = new Map(); const lis = [];
ws.addEventListener("message", ev => { const m = JSON.parse(ev.data);
  if (m.id && pend.has(m.id)) { const { res, rej } = pend.get(m.id); pend.delete(m.id); m.error ? rej(new Error(m.error.message)) : res(m.result); }
  else if (m.method) lis.forEach(f => f(m)); });
const send = (method, params = {}, sessionId) => new Promise((res, rej) => { const id = ++seq; pend.set(id, { res, rej }); ws.send(JSON.stringify({ id, method, params, sessionId })); });
const sleep = ms => new Promise(r => setTimeout(r, ms));
const { targetId } = await send("Target.createTarget", { url: "about:blank" });
const { sessionId } = await send("Target.attachToTarget", { targetId, flatten: true });
const s = (m, p) => send(m, p, sessionId); const blocked = []; let loaded = false;
lis.push(m => { if (m.sessionId !== sessionId) return;
  if (m.method === "Fetch.requestPaused") { const u = m.params.request.url;
    if (/^(file|data|blob|about):/.test(u)) s("Fetch.continueRequest", { requestId: m.params.requestId }).catch(() => {});
    else { blocked.push(u); s("Fetch.failRequest", { requestId: m.params.requestId, errorReason: "InternetDisconnected" }).catch(() => {}); } }
  else if (m.method === "Page.loadEventFired") loaded = true; });
await s("Page.enable"); await s("Runtime.enable"); await s("Network.enable");
await s("Network.emulateNetworkConditions", { offline: true, latency: 0, downloadThroughput: -1, uploadThroughput: -1 });
await s("Fetch.enable", { patterns: [{ urlPattern: "*" }] });
await s("Emulation.setDeviceMetricsOverride", { width: 390, height: 844, deviceScaleFactor: 2, mobile: true });
await s("Page.navigate", { url: pathToFileURL(resolve(file)).href });
for (let i = 0; i < 200 && !loaded; i++) await sleep(100); await sleep(3500);
const ev = async e => (await s("Runtime.evaluate", { expression: e, returnByValue: true, awaitPromise: true })).result.value;
const targets = [["top", null], ["tbl-sat-cases", "#tbl-sat-cases"], ["tbl-ex-union", "#tbl-ex-union"], ["tbl-sources", "#tbl-sources"],
  ["lst-pipeline", "#lst-pipeline"], ["eq-resample", "#eq-resample"], ["math-first", ".katex-display"], ["eq-nfa", "#eq-nfa"], ["eq-power", "#eq-power"], ["eq-headroom", "#eq-headroom"], ["eq-union", "#eq-union"], ["fig-pipeline-mermaid", "pre.mermaid, div.mermaid, svg[aria-roledescription]"]];
const report = { viewport: "390x844 dpr2 mobile", pageOverflowX: await ev("document.documentElement.scrollWidth - window.innerWidth"), shots: [] };
for (const [name, sel] of targets) {
  const info = await ev(`(() => { ${sel ? `const e = document.querySelector(${JSON.stringify(sel)}); if (!e) return null; e.scrollIntoView({block:'start'}); window.scrollBy(0,-20);
    const sc = e.querySelector('table') ? e.querySelector('table').parentElement : e; return { found: true, elemScrollW: sc.scrollWidth, elemClientW: sc.clientWidth };` : `window.scrollTo(0,0); return { found: true };`} })()`);
  if (!info) { report.shots.push({ name, found: false }); continue; }
  await sleep(600);
  const { data } = await s("Page.captureScreenshot", { format: "png" });
  const p = join(outDir, `narrow390-${name}.png`); writeFileSync(p, Buffer.from(data, "base64")); report.shots.push({ name, path: p, ...info });
}
report.displayMathOverflow = await ev(`Array.from(document.querySelectorAll('.katex-display')).map((e,i)=>({i, id:(e.closest('[id^="eq-"]')||{}).id||null, sw:e.scrollWidth, cw:e.clientWidth})).filter(o=>o.sw>o.cw+1)`);
report.blockedRequests = blocked;
console.log(JSON.stringify(report, null, 2)); ws.close(); proc.kill(); try { rmSync(profile, { recursive: true, force: true }); } catch {}
