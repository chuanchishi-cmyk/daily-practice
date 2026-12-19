// 網站版語言：中文 / English / Tiếng Việt 三種切換；越南語沒翻到的長內容以英文顯示，不出現中文
require('./_keep');
const {chromium,devices}=require('playwright');const path=require('path');
const IDX='file://'+path.join(__dirname,'../../index.html');
(async()=>{const b=await chromium.launch();const errs=[];let fail=0;
const ok=(c,m)=>{console.log((c?'ok   ':'FAIL ')+m);if(!c)fail++};
const open=async(lang,hash,desk)=>{const c=await b.newContext(desk?{viewport:{width:1200,height:900},timezoneId:'Asia/Taipei'}:{...devices['iPhone 13'],timezoneId:'Asia/Taipei'});
  await c.addInitScript(l=>{if(l&&!sessionStorage.getItem('x')){sessionStorage.setItem('x','1');localStorage.setItem('sd-lang',JSON.stringify(l))}sessionStorage.setItem('sd-splash-seen','1');localStorage.setItem('sd-welcome','true')},lang);
  const pg=await c.newPage();pg.on('pageerror',e=>errs.push(e.message));await pg.goto(IDX+'#'+hash);await pg.waitForTimeout(1000);return pg};
const cjk=pg=>pg.evaluate(()=>{const o=[];const w=document.createTreeWalker(document.querySelector('main'),NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const t=n.nodeValue.trim();const e=n.parentElement;if(t&&/[一-鿿]/.test(t)&&!e.closest('[data-nt],textarea')&&e.getBoundingClientRect().width)o.push(t)}return o});
let pg=await open('vi','today');
ok(await pg.evaluate(()=>document.documentElement.lang)==='vi'&&/Hôm nay/.test(await pg.textContent('nav')),'越南語：選單翻成越南文');
ok(/phút/.test(await pg.textContent('main')),'越南語：時間單位用 phút');
for(const r of ['today','mind','journal','prefs']){await pg.evaluate(r=>location.hash='#'+r,r);await pg.waitForTimeout(600);const c=await cjk(pg);ok(c.length===0,`越南語 ${r}：畫面沒有中文${c.length?'（'+c.slice(0,3).join('／')+'）':''}`)}
ok(await pg.$('[data-act=lang][data-v=vi][aria-pressed=true]')!==null,'設定裡有 Tiếng Việt，且目前選中');
for(let i=0;i<4;i++){if(await pg.evaluate(()=>window.APPLANG).catch(()=>null)==='zh')break;await pg.$eval('[data-act=lang][data-v=zh]',e=>e.click()).catch(()=>{});await pg.waitForTimeout(1500)}
ok(await pg.evaluate(()=>window.APPLANG)==='zh'&&/今日/.test(await pg.textContent('nav')),'切回中文');
pg=await open('en','today',true);
ok(/Today/.test(await pg.textContent('nav'))&&!(await pg.evaluate(()=>/[一-鿿]/.test(document.querySelector('main .jqh')?.textContent||''))),'英文：節氣卡標題沒有中文');
let loc;for(let i=0;i<20&&loc!=='vi';i++){if(i%5===0)await pg.$eval('#langBtn',e=>e.click()).catch(()=>{});await pg.waitForTimeout(400);loc=await pg.evaluate(()=>window.APPLOC).catch(()=>null)}ok(loc==='vi','頂端語言按鈕：English → Tiếng Việt'+(loc==='vi'?'':' '+loc+' '+await pg.evaluate(()=>localStorage.getItem('sd-lang')+document.getElementById('langBtn').textContent).catch(e=>e.message)));
console.log('errors',errs);await b.close();process.exit(fail||errs.length?1:0)})();
