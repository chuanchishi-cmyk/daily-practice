// 作息觀測第一期：睡前一小時的收工卡、過了預定睡覺時間畫面調暗（可關掉）、早上的睡眠標籤、兩週小實驗與提醒
require('./_keep');
const {chromium,devices}=require('playwright');const fs=require('fs');const SP=require('os').tmpdir()+'/';const SRC=require('path').join(__dirname,'../../src/studydesk.html');
(async()=>{const b=await chromium.launch();const errs=[];let fail=0;
fs.writeFileSync(SP+'tslp.html','<!doctype html><meta charset=utf-8><body>'+fs.readFileSync(SRC,'utf8'));
const ok=(c,m)=>{console.log((c?'ok   ':'FAIL ')+m);if(!c)fail++};
const c=await b.newContext(Object.assign({},devices['iPhone 13'],{timezoneId:'Asia/Taipei'}));
await c.addInitScript(()=>{sessionStorage.setItem('sd-splash-seen','1');localStorage.setItem('sd-welcome','true');
  const D=Date,at=localStorage.getItem('__at');window.__off=at?new D(at)-D.now():0;class FD extends D{constructor(...a){if(a.length)super(...a);else super(D.now()+window.__off)}static now(){return D.now()+window.__off}};window.Date=FD});
const pg=await c.newPage();pg.on('pageerror',e=>errs.push(e.message));
// 等到畫面真的符合條件再檢查（負載下固定等待不夠）；條件一直不成立，就交給後面的檢查報錯
const until=(fn,arg)=>pg.waitForFunction(fn,arg,{timeout:30000}).catch(()=>{});
// 假時鐘也登記成 init script：localStorage 在負載下重新整理時可能還沒寫入，頁面就會回到舊的時間
const at=async(iso,hash)=>{await pg.evaluate(iso=>localStorage.setItem('__at',iso),iso);await c.addInitScript(iso=>{window.__off=new Date(iso)-(Date.now()-window.__off)},iso);await pg.goto('file://'+SP+'tslp.html'+(hash||'#today'));await pg.reload();await until(iso=>Math.abs(Date.now()-new Date(iso))<600000&&document.querySelector('main')?.children.length>0,iso)};
await pg.goto('file://'+SP+'tslp.html#today');await pg.waitForTimeout(500);
// 22:50：收工卡（預設 23:30 睡）
await at('2026-12-01T22:50:00+08:00');await until(()=>/收工時間/.test(document.querySelector('.slpwind')?.textContent||''));
ok(await pg.isVisible('.slpwind')&&/收工時間/.test(await pg.textContent('.slpwind')),'睡前 40 分鐘：今日頁出現「收工時間」');
await pg.click('.slpwind [data-v=ph]');await pg.waitForTimeout(200);
ok(await pg.evaluate(()=>JSON.parse(localStorage.getItem('studydesk-v1')).days['2026-12-01'].wind.ph===true),'點「手機放到房間外充電」：記在這一晚');
ok(!(await pg.evaluate(()=>document.body.classList.contains('sleepmode'))),'還沒到睡覺時間：畫面不調暗');
// 23:45：調暗
await at('2026-12-01T23:45:00+08:00');await until(()=>document.body.classList.contains('sleepmode')&&!!document.querySelector('.slpmode'));
ok(await pg.evaluate(()=>document.body.classList.contains('sleepmode'))&&await pg.isVisible('.slpmode'),'過了預定睡覺時間：畫面調暗，並說明原因');
await at('2026-12-02T01:20:00+08:00','#calendar');await until(()=>/二十分鐘/.test(document.querySelector('.slpmode')?.textContent||''));
ok(/二十分鐘/.test(await pg.textContent('.slpmode')),'半夜打開（其他頁也一樣）：提醒睡不著可以先起來');
await pg.click('[data-act=slpModeOff]');await pg.waitForTimeout(300);
ok(!(await pg.evaluate(()=>document.body.classList.contains('sleepmode')))&&!(await pg.$('.slpmode')),'按「今晚不要調暗」：今晚恢復正常');
// 早上：標籤
await at('2026-12-02T07:40:00+08:00');await until(()=>!!document.querySelector('.slptags'));
ok(await pg.isVisible('.slptags'),'早上的睡眠卡：有「昨晚」的標籤');
await pg.click('.slptags [data-v="入睡困難"]');await pg.click('.slptags [data-v="睡前滑手機"]');await pg.waitForTimeout(200);
ok(await pg.evaluate(()=>JSON.parse(localStorage.getItem('studydesk-v1')).days['2026-12-02'].slpT.join(','))==='入睡困難,睡前滑手機','標籤可複選並記下');
ok(!(await pg.evaluate(()=>document.body.classList.contains('sleepmode'))),'早上：不再調暗');
// 小實驗：在我的節奏選「下午兩點後不喝咖啡」→ 午後提醒
await at('2026-12-02T09:00:00+08:00','#quiz');await until(()=>/兩週的小實驗/.test(document.querySelector('.slpx')?.textContent||''));
ok(await pg.isVisible('.slpx')&&/兩週的小實驗/.test(await pg.textContent('.slpx')),'我的節奏：可以選兩週的小實驗');
await pg.click('.slpx [data-k=caffeine]');await until(()=>/第 1 \/ 14 天/.test(document.querySelector('.slpx')?.textContent||''));
ok(/第 1 \/ 14 天/.test(await pg.textContent('.slpx')),'選好後顯示第幾天');
await at('2026-12-03T13:30:00+08:00');await until(()=>{const t=document.querySelector('main')?.textContent||'';return /小實驗・第 2 天/.test(t)&&/兩點/.test(t)});
ok(/小實驗・第 2 天/.test(await pg.textContent('main'))&&/兩點/.test(await pg.textContent('main')),'隔天下午：今日頁提醒實驗內容');
await at('2026-12-17T10:00:00+08:00','#quiz');await until(()=>/小實驗結束了/.test(document.querySelector('.slpx')?.textContent||''));
ok(/小實驗結束了/.test(await pg.textContent('.slpx')),'十四天後：顯示結果，可以再試或換一個');
console.log('errors',errs);await b.close();process.exit(fail||errs.length?1:0)})();
