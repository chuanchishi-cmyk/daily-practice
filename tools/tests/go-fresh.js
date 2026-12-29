// 捷徑（#go=）打開的是沒有紀錄的日課：不跳新手教學，今日頁上方說明「這裡沒有你的紀錄」與解法；有紀錄時不出現；可以關掉
require('./_keep');
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const b=await chromium.launch();const errs=[];let fail=0;const ok=(c,m)=>{console.log((c?'ok   ':'FAIL ')+m);if(!c)fail++};
const HTML=fs.readFileSync(path.join(__dirname,'../../index.html'),'utf8');
async function open(seed,hash){const c=await b.newContext({viewport:{width:390,height:844}});
  await c.route('https://rike.test/**',r=>r.fulfill({contentType:'text/html',body:HTML}));
  await c.addInitScript(seed);const pg=await c.newPage();pg.on('pageerror',e=>errs.push(e.message));
  await pg.goto('https://rike.test/index.html'+hash);await pg.waitForTimeout(4200);return [c,pg]}
// 全新、從捷徑打開
let [c,pg]=await open(()=>sessionStorage.setItem('sd-splash-seen','1'),'#go=pomo');
let t=await pg.textContent('#main');
ok(/這裡沒有你的紀錄/.test(t),'沒有紀錄：今日頁上方說明原因');
ok(!(await pg.$('[data-act=wNext]')),'不跳新手教學');
ok(!!(await pg.$('a[href*="iphone.html#faq"]'))&&!!(await pg.$('[data-act=gdOn]')),'附「怎麼解決」連結與「連上 Google 同步」');
await pg.click('[data-act=goFreshX]');await pg.waitForTimeout(300);ok(!/這裡沒有你的紀錄/.test(await pg.textContent('#main')),'可以關掉');
await c.close();
// 有紀錄、從捷徑打開
[c,pg]=await open(()=>{sessionStorage.setItem('sd-splash-seen','1');localStorage.setItem('sd-welcome','true')},'#go=pomo');
ok(!/這裡沒有你的紀錄/.test(await pg.textContent('#main')),'看過教學的日課：不出現');await c.close();
// 全新、一般打開：照常有新手教學
[c,pg]=await open(()=>sessionStorage.setItem('sd-splash-seen','1'),'#today');
ok(!/這裡沒有你的紀錄/.test(await pg.textContent('#main'))&&!!(await pg.$('[data-act=wNext]')),'一般打開的新日課：照常顯示新手教學');await c.close();
console.log('errors',errs);await b.close();process.exit(fail||errs.length?1:0)})();
