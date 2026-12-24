// 今日收尾：有專注紀錄且到了收尾時間才出現；隨手記、明天的第一步（寫進明天的三件事）、三個動作；完成後收起；番茄鐘下方可以提早叫出
require('./_keep');
const {chromium,devices}=require('playwright');const fs=require('fs');const SP=require('os').tmpdir()+'/';const SRC=require('path').join(__dirname,'../../src/studydesk.html');
(async()=>{const b=await chromium.launch();const errs=[];let fail=0;
fs.writeFileSync(SP+'tshut.html','<!doctype html><meta charset=utf-8><body>'+fs.readFileSync(SRC,'utf8'));
const ok=(cond,msg)=>{console.log((cond?'ok   ':'FAIL ')+msg);if(!cond)fail++};
const c=await b.newContext(Object.assign({},devices['iPhone 13'],{timezoneId:'Asia/Taipei'}));
await c.addInitScript(()=>{sessionStorage.setItem('sd-splash-seen','1');localStorage.setItem('sd-welcome','true');
  const D=Date;if(!localStorage.getItem('__base'))localStorage.setItem('__base',String(new D('2026-12-21T16:00:00+08:00')-D.now()));window.__off=+localStorage.getItem('__base')+(+localStorage.getItem('__adv')||0);class FD extends D{constructor(...a){if(a.length)super(...a);else super(D.now()+window.__off)}static now(){return D.now()+window.__off}};window.Date=FD});
const pg=await c.newPage();pg.on('pageerror',e=>errs.push(e.message));
const adv=async(min)=>{await pg.evaluate(m=>localStorage.setItem('__adv',String((+localStorage.getItem('__adv')||0)+m*60000)),min);await pg.reload();await pg.waitForTimeout(900)};
const U='file://'+SP+'tshut.html';
await pg.goto(U+'#prefs');await pg.waitForTimeout(800);
await pg.evaluate(()=>{const e=document.querySelector('[data-ch=shutAt]');e.value='18:00';e.dispatchEvent(new Event('change',{bubbles:true}))});await pg.waitForTimeout(200);
await pg.goto(U+'#today');await pg.waitForTimeout(700);
ok(!(await pg.$('.shut')),'16:00、今天還沒有專注：沒有收尾卡');
ok(!(await pg.$('[data-act=shutOpen]')),'沒有專注紀錄時，番茄鐘下方沒有「今天到這裡」');
// 記一筆番茄、一則隨手記
await pg.evaluate(()=>{const L=JSON.parse(localStorage.getItem('studydesk-v1'));const k='2026-12-21';L.days=L.days||{};L.days[k]=L.days[k]||{};L.days[k].sessions=[{id:'s1',t:new Date(Date.now()-30*60000).toISOString(),min:25,sub:document.querySelector('.tagc.on').dataset.id,note:'第二章讀到一半'}];L.days[k].j=Object.assign({},L.days[k].j,{park:[{id:'p1',text:'回老師的信',t:'15:00'}]});localStorage.setItem('studydesk-v1',JSON.stringify(L))});
await pg.reload();await pg.waitForTimeout(900);
ok(!(await pg.$('.shut'))&&!!(await pg.$('[data-act=shutOpen]')),'16:00 有專注紀錄：還沒到收尾時間，番茄鐘下方有「今天到這裡，收尾」');
await pg.click('[data-act=shutOpen]');await pg.waitForTimeout(300);
ok(!!(await pg.$('.shut')),'按「今天到這裡」：叫出收尾卡');
await pg.reload();await pg.waitForTimeout(900);ok(!(await pg.$('.shut')),'重新整理後（未到時間）收起');
await adv(2*60+5);await pg.evaluate(()=>location.hash='#today');await pg.waitForTimeout(400);
const t=await pg.textContent('.shut').catch(()=>'');
ok(/今日收尾/.test(t)&&/還有 1 件記下的事沒處理/.test(t),'18:05：出現今日收尾，提醒隨手記還有 1 件');
ok(/第二章讀到一半/.test(await pg.getAttribute('#shutT3','placeholder')||''),'明天的第一步：用上次停在哪裡當例子');
await pg.fill('#shutT3','打開第二章第 15 頁，核對表 2 的數據');await pg.dispatchEvent('#shutT3','input');await pg.waitForTimeout(500);
await pg.click('[data-act=shutTick][data-v=win]');await pg.waitForTimeout(200);await pg.click('[data-act=shutTick][data-v=desk]');await pg.waitForTimeout(200);
const t2=await pg.textContent('.shut');ok(/明天先做：打開第二章第 15 頁/.test(t2),'寫下後：顯示「明天先做」');
ok(await pg.$$eval('.shutl li.on',e=>e.length)===3,'勾了兩個動作＋明天第一步，共 3 項完成');
const top=await pg.evaluate(()=>JSON.parse(localStorage.getItem('studydesk-v1')).days['2026-12-22'].j.top3[0].t);ok(/第 15 頁/.test(top),'明天的第一步寫進明天的三件事');
await pg.click('[data-act=shutDone]');await pg.waitForTimeout(300);
ok(!(await pg.$('.shut'))&&/18:0\d 收工了/.test(await pg.textContent('.shutdone')),'按「今天完成了」：收起，只留一行「今天 18:0x 收工了」');
ok(!(await pg.$('[data-act=shutOpen]')),'收工後番茄鐘下方不再出現「今天到這裡」');
// 隔天、「今天不用」
await adv(24*60);await pg.evaluate(()=>{const L=JSON.parse(localStorage.getItem('studydesk-v1'));const k='2026-12-22';L.days[k].sessions=[{id:'s2',t:new Date(Date.now()-20*60000).toISOString(),min:25,sub:'x',note:''}];localStorage.setItem('studydesk-v1',JSON.stringify(L))});await pg.reload();await pg.waitForTimeout(900);
ok(!!(await pg.$('.shut')),'隔天 18:05 再出現');await pg.click('[data-act=shutSkip]');await pg.waitForTimeout(300);ok(!(await pg.$('.shut')),'「今天不用」：收起');
// 關掉
await pg.goto(U+'#prefs');await pg.waitForTimeout(600);await pg.evaluate(()=>{const e=document.querySelector('[data-ch=shutOn]');e.checked=false;e.dispatchEvent(new Event('change',{bubbles:true}))});await pg.waitForTimeout(200);
ok(await pg.evaluate(()=>JSON.parse(localStorage.getItem('studydesk-v1')).meta.main.shutOff)===true,'設定可以關掉今日收尾');
ok(!errs.length,'沒有錯誤 '+errs.join(' | '));
await b.close();process.exit(fail?1:0)})();
