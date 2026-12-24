// 雁書回信方向（claude.ai 版，假的 sample）：都可以／先陪陪我／具體做法／換個角度寫進提示詞；換一種方式重讀也由 Claude 寫；網站版只顯示介紹；內容不出現卜卦、吉凶等用語
require('./_keep');
const {chromium,devices}=require('playwright');const fs=require('fs');const SP=require('os').tmpdir()+'/';const SRC=require('path').join(__dirname,'../../src/studydesk.html');
(async()=>{const b=await chromium.launch();const errs=[];let fail=0;const ok=(c,m)=>{console.log((c?'ok   ':'FAIL ')+m);if(!c)fail++};
const html=fs.readFileSync(SRC,'utf8');fs.writeFileSync(SP+'tlm.html','<!doctype html><meta charset=utf-8><body>'+html);
// 顯示給使用者的內容區塊裡沒有玄學用語
const blocks=(html.match(/\/\* @content:[\s\S]*?\/\* @end:[^*]*\*\//g)||[]).join('\n').replace(/\/\/[^\n]*/g,'');
ok(blocks.length>2000,'內容區塊存在');ok(!/卦|卜|易經|易學|玄學|吉凶|算命|運勢/.test(blocks),'沒有卜卦、吉凶等用語');
const run=async(text,want,base,opt)=>{opt=opt||{};const c=await b.newContext(Object.assign({},devices['iPhone 13'],{timezoneId:'Asia/Taipei'}));
  await c.addInitScript((base)=>{sessionStorage.setItem('sd-splash-seen','1');localStorage.setItem('sd-welcome','true');
   window.__prompts=JSON.parse(sessionStorage.getItem('__pr')||'[]');window.claude={use:async n=>{if(n!=='sample')return null;const f=async(p)=>{window.__prompts.push(p);sessionStorage.setItem('__pr',JSON.stringify(window.__prompts));const m=(p.split('使用者的信：\n')[1]||'').slice(0,24);return {text:'收到你的信了。你說「'+m+'」，'+(p.includes('三個清楚')?'\n1. 先寫下一件事\n2. 做五分鐘\n3. 休息\n':'')+'我把信讀了好幾遍，'.repeat(50)+'\n\n雁書',truncated:false}};f.json=async()=>null;return f}};
   const D=Date;if(!localStorage.getItem('__base'))localStorage.setItem('__base',String(new D(base)-D.now()));window.__off=+localStorage.getItem('__base')+(+localStorage.getItem('__adv')||0);class FD extends D{constructor(...a){if(a.length)super(...a);else super(D.now()+window.__off)}static now(){return D.now()+window.__off}};window.Date=FD},base||'2026-11-23T22:10:00+08:00');
  const pg=await c.newPage();pg.on('pageerror',e=>errs.push(e.message));await pg.goto('file://'+SP+'tlm.html#prefs');await pg.waitForTimeout(700);await pg.$eval('[data-act=purOpen]',e=>e.click());await pg.waitForTimeout(200);await pg.click('.purp-o[data-k=mind]');await pg.click('[data-act=purApply]');await pg.waitForTimeout(300);await pg.evaluate(()=>location.hash='#letter');await pg.waitForTimeout(500);
  const folded=await pg.$eval('details.ltwant',e=>!e.open).catch(()=>null);await pg.fill('#ltText',text);if(want!=='auto'){await pg.click('details.ltwant summary');await pg.click(`[data-act=ltWant][data-v=${want}]`)}await pg.waitForTimeout(100);
  const kept=await pg.$eval('#ltText',e=>e.value);await pg.click('[data-act=ltSend]');await pg.waitForTimeout(300);const waitTxt=await pg.textContent('main');
  await pg.evaluate(h=>localStorage.setItem('__adv',String(h*3600e3)),opt.adv||10);await pg.reload();await pg.waitForTimeout(900);await pg.evaluate(()=>location.hash='#letter');await pg.waitForTimeout(500);
  await pg.click('.ltrow').catch(()=>{});await pg.waitForTimeout(500);
  const t=await pg.evaluate(()=>{const r=document.querySelector('.letter.reply .ltbody');return r?r.innerText:''});let t2='';
  if(opt.remode){await pg.click(`[data-act=ltRemode][data-v=${opt.remode}]`);await pg.waitForTimeout(400);t2=await pg.evaluate(()=>{const r=document.querySelector('.letter.reply .ltbody');return r?r.innerText:''})}
  const pr=await pg.evaluate(()=>window.__prompts);await c.close();return {t,kept,folded,waitTxt,t2,pr}};
const T='最近一直不順，投了好多履歷都被拒絕，好像卡在谷底。';
let r=await run(T,'auto');ok(r.folded===true,'回信方式預設收起（都可以）');ok(/明天/.test(r.waitTxt)&&!/今晚收工/.test(r.waitTxt),'晚上寫的信：明天起床後收到');
ok(r.t.length>100&&/投了好多履歷/.test(r.t),'起床後收到 Claude 的回信');ok(/先判斷對方此刻最需要哪一種/.test(r.pr[0]||''),'都可以：提示詞請 Claude 自己判斷');
r=await run(T,'comfort',null,{remode:'act'});ok(/多花篇幅接住情緒/.test(r.pr[0]||''),'先陪陪我：寫進提示詞');ok(/三個清楚/.test(r.pr[1]||'')&&/\n1\. /.test(r.t2)&&r.t2!==r.t,'讀完換成具體做法：再請 Claude 寫一次');
r=await run(T,'auto','2026-11-23T10:00:00+08:00',{adv:13});ok(/今晚收工時間/.test(r.waitTxt),'白天寫的信：說明今晚收工時間收到');ok(r.t.length>100,'白天寫的信：當晚收工時間收到回信');
r=await run(T,'act');ok(r.kept===T,'切換回信方向時，信的內容保留');ok(/三個清楚/.test(r.pr[0]||''),'具體做法：寫進提示詞');
r=await run(T,'view');ok(/留一個可以想想的問題/.test(r.pr[0]||''),'換個角度：寫進提示詞');
// 網站版：只有介紹與連結，沒有寫信框
{const c=await b.newContext(devices['iPhone 13']);await c.addInitScript(()=>{sessionStorage.setItem('sd-splash-seen','1');localStorage.setItem('sd-welcome','true')});const pg=await c.newPage();pg.on('pageerror',e=>errs.push(e.message));
 await pg.goto('file://'+require('path').join(__dirname,'../../index.html')+'#prefs');await pg.waitForTimeout(900);await pg.$eval('[data-act=purOpen]',e=>e.click());await pg.waitForTimeout(200);await pg.click('.purp-o[data-k=mind]');await pg.click('[data-act=purApply]');await pg.waitForTimeout(300);await pg.evaluate(()=>location.hash='#letter');await pg.waitForTimeout(900);
 const m=await pg.textContent('main');ok(/雁書在 claude\.ai 版使用/.test(m)&&!(await pg.$('#ltText'))&&!!(await pg.$('a[href^="https://claude.ai/artifact/"]')),'網站版：雁書顯示介紹與 claude.ai 版連結，沒有寫信框');await c.close()}
// claude.ai 版但連不上 Claude：不讓寫信，顯示再試一次
{const c=await b.newContext(devices['iPhone 13']);await c.addInitScript(()=>{sessionStorage.setItem('sd-splash-seen','1');localStorage.setItem('sd-welcome','true')});const pg=await c.newPage();pg.on('pageerror',e=>errs.push(e.message));
 await pg.goto('file://'+SP+'tlm.html#prefs');await pg.waitForTimeout(900);await pg.$eval('[data-act=purOpen]',e=>e.click());await pg.waitForTimeout(200);await pg.click('.purp-o[data-k=mind]');await pg.click('[data-act=purApply]');await pg.waitForTimeout(300);await pg.evaluate(()=>location.hash='#letter');await pg.waitForTimeout(900);await pg.waitForTimeout(600);const m=await pg.textContent('main');ok(/現在連不上 Claude/.test(m)&&!(await pg.$('#ltText')),'連不上 Claude：顯示說明與再試一次，沒有寫信框');await c.close()}
ok(!errs.length,'沒有錯誤 '+errs.join('; '));
await b.close();console.log(fail?'FAILED '+fail:'ALL PASS');process.exit(fail?1:0)})();
