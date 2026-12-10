// 雁書回信方向：都可以／先陪陪我／具體做法／換個角度；新煩惱類型；內容不出現卜卦、吉凶等用語
const {chromium,devices}=require('playwright');const fs=require('fs');const SP=require('os').tmpdir()+'/';const SRC=require('path').join(__dirname,'../../src/studydesk.html');
(async()=>{const b=await chromium.launch();const errs=[];let fail=0;const ok=(c,m)=>{console.log((c?'ok   ':'FAIL ')+m);if(!c)fail++};
const html=fs.readFileSync(SRC,'utf8');fs.writeFileSync(SP+'tlm.html','<!doctype html><meta charset=utf-8><body>'+html);
// 顯示給使用者的內容區塊裡沒有玄學用語
const blocks=(html.match(/\/\* @content:[\s\S]*?\/\* @end:[^*]*\*\//g)||[]).join('\n').replace(/\/\/[^\n]*/g,'');
ok(blocks.length>2000,'內容區塊存在');ok(!/卦|卜|易經|易學|玄學|吉凶|算命|運勢/.test(blocks),'沒有卜卦、吉凶等用語');
const run=async(text,want)=>{const c=await b.newContext(Object.assign({},devices['iPhone 13'],{timezoneId:'Asia/Taipei'}));
  await c.addInitScript(()=>{sessionStorage.setItem('sd-splash-seen','1');localStorage.setItem('sd-welcome','true');
   const D=Date;if(!localStorage.getItem('__base'))localStorage.setItem('__base',String(new D('2026-11-23T22:10:00+08:00')-D.now()));window.__off=+localStorage.getItem('__base')+(+localStorage.getItem('__adv')||0);class FD extends D{constructor(...a){if(a.length)super(...a);else super(D.now()+window.__off)}static now(){return D.now()+window.__off}};window.Date=FD});
  const pg=await c.newPage();pg.on('pageerror',e=>errs.push(e.message));await pg.goto('file://'+SP+'tlm.html#prefs');await pg.waitForTimeout(700);await pg.$eval('[data-act=purOpen]',e=>e.click());await pg.waitForTimeout(200);await pg.click('.purp-o[data-k=mind]');await pg.click('[data-act=purApply]');await pg.waitForTimeout(300);await pg.evaluate(()=>location.hash='#letter');await pg.waitForTimeout(500);
  await pg.fill('#ltText',text);await pg.click(`[data-act=ltWant][data-v=${want}]`);await pg.waitForTimeout(100);
  const kept=await pg.$eval('#ltText',e=>e.value);await pg.click('[data-act=ltSend]');await pg.waitForTimeout(300);
  await pg.evaluate(()=>localStorage.setItem('__adv',String(10*3600e3)));await pg.reload();await pg.waitForTimeout(900);await pg.evaluate(()=>location.hash='#letter');await pg.waitForTimeout(500);
  await pg.click('.ltrow').catch(()=>{});await pg.waitForTimeout(500);
  const t=await pg.evaluate(()=>{const r=document.querySelector('.letter.reply .ltbody');return r?r.innerText:''});await c.close();return {t,kept}};
const T='最近一直不順，投了好多履歷都被拒絕，好像卡在谷底。';
let r=await run(T,'act');ok(r.kept===T,'切換回信方向時，信的內容保留');ok(/\n1\. .+\n2\. .+\n3\. /.test(r.t),'具體做法：有三個步驟');
r=await run(T,'view');ok(/問題/.test(r.t)&&/？/.test(r.t),'換個角度：留一個問題');
r=await run(T,'comfort');ok(!/\n1\. /.test(r.t)&&r.t.length>200,'先陪陪我：沒有條列步驟');
r=await run('好累，每天加班，身心俱疲。','auto');ok(/累/.test(r.t),'新類型「疲憊」有回應');
ok(!errs.length,'沒有錯誤 '+errs.join('; '));
await b.close();console.log(fail?'FAILED '+fail:'ALL PASS');process.exit(fail?1:0)})();
