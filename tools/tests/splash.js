// 開場畫面：插圖先淡入；App 載入完成、字型就緒才開始圓環與文字（.play），之後約 3 秒自動收起；慢速裝置（CPU 6 倍慢）也一樣；點一下可略過；關閉開場時不出現
const {chromium,devices}=require('playwright');const P=require('path');const URL='file://'+P.join(__dirname,'../../index.html');
(async()=>{const b=await chromium.launch();let fail=0;const ok=(c,m)=>{console.log((c?'ok   ':'FAIL ')+m);if(!c)fail++};
for(const slow of [false,true]){const c=await b.newContext(devices['iPhone 13']);await c.addInitScript(()=>{localStorage.setItem('sd-welcome','true')});const pg=await c.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 if(slow){const s=await c.newCDPSession(pg);await s.send('Emulation.setCPUThrottlingRate',{rate:6})}
 const t0=Date.now();await pg.goto(URL,{waitUntil:'commit'});
 await pg.waitForSelector('#splash',{timeout:5000});const pre=await pg.$eval('#splash',e=>e.classList.contains('play'));
 await pg.waitForSelector('#splash.play',{timeout:6000});const tp=Date.now()-t0;
 const ready=await pg.evaluate(()=>!!document.querySelector('main'));
 await pg.waitForSelector('#splash',{state:'detached',timeout:9000});const te=Date.now()-t0;
 const tag=slow?'慢速裝置':'一般裝置';ok(ready,tag+'：開始播放時 App 已經畫好（'+tp+' ms）');ok(te-tp>2400&&te-tp<4600,tag+'：播放後約 3 秒收起（'+(te-tp)+' ms）');ok(!errs.length,tag+'：沒有錯誤 '+errs.join('|'));await c.close()}
{const c=await b.newContext(devices['iPhone 13']);await c.addInitScript(()=>{localStorage.setItem('sd-welcome','true')});const pg=await c.newPage();await pg.goto(URL);await pg.waitForSelector('#splash.play',{timeout:6000});await pg.click('#splash');await pg.waitForSelector('#splash',{state:'detached',timeout:2000}).then(()=>ok(true,'點一下就略過')).catch(()=>ok(false,'點一下就略過'));await c.close()}
{const c=await b.newContext(devices['iPhone 13']);await c.addInitScript(()=>{localStorage.setItem('sd-welcome','true');localStorage.setItem('sd-splash','"off"')});const pg=await c.newPage();await pg.goto(URL);await pg.waitForTimeout(500);ok(!(await pg.$('#splash')),'關閉開場畫面時不出現');await c.close()}
await b.close();process.exit(fail?1:0)})();
