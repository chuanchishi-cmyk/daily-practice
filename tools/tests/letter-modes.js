// 雁書回信方向：都可以／先陪陪我／具體做法／換個角度；新煩惱類型；內容不出現卜卦、吉凶等用語
require('./_keep');
const {chromium,devices}=require('playwright');const fs=require('fs');const SP=require('os').tmpdir()+'/';const SRC=require('path').join(__dirname,'../../src/studydesk.html');
(async()=>{const b=await chromium.launch();const errs=[];let fail=0;const ok=(c,m)=>{console.log((c?'ok   ':'FAIL ')+m);if(!c)fail++};
const html=fs.readFileSync(SRC,'utf8');fs.writeFileSync(SP+'tlm.html','<!doctype html><meta charset=utf-8><body>'+html);
// 顯示給使用者的內容區塊裡沒有玄學用語
const blocks=(html.match(/\/\* @content:[\s\S]*?\/\* @end:[^*]*\*\//g)||[]).join('\n').replace(/\/\/[^\n]*/g,'');
ok(blocks.length>2000,'內容區塊存在');ok(!/卦|卜|易經|易學|玄學|吉凶|算命|運勢/.test(blocks),'沒有卜卦、吉凶等用語');
const run=async(text,want,base,opt)=>{opt=opt||{};const c=await b.newContext(Object.assign({},devices['iPhone 13'],{timezoneId:'Asia/Taipei'}));
  await c.addInitScript((base)=>{sessionStorage.setItem('sd-splash-seen','1');localStorage.setItem('sd-welcome','true');
   const D=Date;if(!localStorage.getItem('__base'))localStorage.setItem('__base',String(new D(base)-D.now()));window.__off=+localStorage.getItem('__base')+(+localStorage.getItem('__adv')||0);class FD extends D{constructor(...a){if(a.length)super(...a);else super(D.now()+window.__off)}static now(){return D.now()+window.__off}};window.Date=FD},base||'2026-11-23T22:10:00+08:00');
  const pg=await c.newPage();pg.on('pageerror',e=>errs.push(e.message));await pg.goto('file://'+SP+'tlm.html#prefs');await pg.waitForTimeout(700);await pg.$eval('[data-act=purOpen]',e=>e.click());await pg.waitForTimeout(200);await pg.click('.purp-o[data-k=mind]');await pg.click('[data-act=purApply]');await pg.waitForTimeout(300);await pg.evaluate(()=>location.hash='#letter');await pg.waitForTimeout(500);
  const folded=await pg.$eval('details.ltwant',e=>!e.open).catch(()=>null);await pg.fill('#ltText',text);if(want!=='auto'){await pg.click('details.ltwant summary');await pg.click(`[data-act=ltWant][data-v=${want}]`)}await pg.waitForTimeout(100);
  const kept=await pg.$eval('#ltText',e=>e.value);await pg.click('[data-act=ltSend]');await pg.waitForTimeout(300);const waitTxt=await pg.textContent('main');
  await pg.evaluate(h=>localStorage.setItem('__adv',String(h*3600e3)),opt.adv||10);await pg.reload();await pg.waitForTimeout(900);await pg.evaluate(()=>location.hash='#letter');await pg.waitForTimeout(500);
  await pg.click('.ltrow').catch(()=>{});await pg.waitForTimeout(500);
  const t=await pg.evaluate(()=>{const r=document.querySelector('.letter.reply .ltbody');return r?r.innerText:''});let t2='';
  if(opt.remode){await pg.click(`[data-act=ltRemode][data-v=${opt.remode}]`);await pg.waitForTimeout(400);t2=await pg.evaluate(()=>{const r=document.querySelector('.letter.reply .ltbody');return r?r.innerText:''})}
  await c.close();return {t,kept,folded,waitTxt,t2}};
const T='最近一直不順，投了好多履歷都被拒絕，好像卡在谷底。';
let r=await run(T,'auto');ok(r.folded===true,'回信方式預設收起（都可以）');ok(/明天/.test(r.waitTxt)&&!/今晚收工/.test(r.waitTxt),'晚上寫的信：明天起床後收到');
r=await run(T,'comfort',null,{remode:'act'});ok(r.t.length>100&&/\n1\. /.test(r.t2)&&r.t2!==r.t,'讀完可以換一種方式：改成具體做法');
r=await run(T,'auto','2026-11-23T10:00:00+08:00',{adv:13});ok(/今晚收工時間/.test(r.waitTxt),'白天寫的信：說明今晚收工時間收到');ok(r.t.length>100,'白天寫的信：當晚收工時間收到回信');
r=await run(T,'act');ok(r.kept===T,'切換回信方向時，信的內容保留');ok(/\n1\. .+\n2\. .+\n3\. /.test(r.t),'具體做法：有三個步驟');
r=await run(T,'view');ok(/問題/.test(r.t)&&/？/.test(r.t),'換個角度：留一個問題');
r=await run(T,'comfort');ok(!/\n1\. /.test(r.t)&&r.t.length>200,'先陪陪我：沒有條列步驟');
r=await run('好累，每天加班，身心俱疲。','auto');ok(/累/.test(r.t),'新類型「疲憊」有回應');
ok(!errs.length,'沒有錯誤 '+errs.join('; '));
await b.close();console.log(fail?'FAILED '+fail:'ALL PASS');process.exit(fail?1:0)})();
