// 靜心（claude.ai 版）：回饋與「問一個禪修問題」由 Claude 依禪修資料庫回答（假的 sample）；網站版維持規則回饋、沒有提問框；自傷字眼不送出
require('./_keep');
const {chromium,devices}=require('playwright');const fs=require('fs');const SP=require('os').tmpdir()+'/';const P=require('path');const SRC=P.join(__dirname,'../../src/studydesk.html');
(async()=>{const b=await chromium.launch();const errs=[];let fail=0;const ok=(c,m)=>{console.log((c?'ok   ':'FAIL ')+m);if(!c)fail++};
fs.writeFileSync(SP+'tmzai.html','<!doctype html><meta charset=utf-8><body>'+fs.readFileSync(SRC,'utf8'));
const MOCK=()=>{window.__pr=[];window.claude={use:async n=>{if(n!=='sample')return null;const f=async p=>{window.__pr.push(p);return {text:'你注意到數息時常常數錯，這很常見。下次可以只數吐氣，數錯了就從一重新開始，不必責怪自己。這樣做是讓心有一個清楚、輕鬆的所緣，慢慢就穩下來了。',truncated:false}};f.json=async()=>null;return f}}};
const setup=async(url,mock)=>{const c=await b.newContext(Object.assign({},devices['iPhone 13'],{timezoneId:'Asia/Taipei'}));
  await c.addInitScript(()=>{sessionStorage.setItem('sd-splash-seen','1');localStorage.setItem('sd-welcome','true');if(localStorage.getItem('studydesk-v1'))return;
   const n=new Date(),k=n.getFullYear()+'-'+String(n.getMonth()+1).padStart(2,'0')+'-'+String(n.getDate()).padStart(2,'0');
   localStorage.setItem('studydesk-v1',JSON.stringify({meta:{main:{}},days:{[k]:{date:k,sessions:[],counts:{},j:{practice:[{id:'p1',t:'10:00',min:10,method:'數息',note:'數息的時候一直數錯，後來腿也有點麻',q:2,dist:['念頭']}]}}},mocks:{},mistakes:{},projects:{},reviews:{},quiz:{},quotes:{},pnotes:{},pages:{}}))});
  if(mock)await c.addInitScript(MOCK);
  const pg=await c.newPage();pg.on('pageerror',e=>errs.push(e.message));await pg.goto(url+'#mind');await pg.waitForTimeout(900);
  await pg.$$eval('.prcard',els=>els.forEach(e=>e.closest('details')&&(e.closest('details').open=true)));
  await pg.$eval('[data-act=prFb][data-id=p1]',e=>e.click());await pg.waitForTimeout(900);
  await pg.$$eval('.prcard',els=>els.forEach(e=>e.closest('details')&&(e.closest('details').open=true)));return {c,pg}};
{const {c,pg}=await setup('file://'+SP+'tmzai.html',true);
 const fb=await pg.textContent('.mzfb');ok(/只數吐氣/.test(fb)&&/由 Claude 依禪修資料庫回覆/.test(fb),'回饋由 Claude 依資料庫回覆');
 const pr=await pg.evaluate(()=>window.__pr[0]||'');ok(/禪修資料庫/.test(pr)&&/數息的時候一直數錯/.test(pr)&&/練習紀錄：/.test(pr),'提示詞含資料庫、紀錄與筆記');
 ok(/妙境長老|智者大師/.test(pr)&&/數息|數呼吸|吐氣/.test(pr.split('禪修資料庫')[1]||''),'挑出與數息相關的教導');
 ok(!!(await pg.$('.mzqa')),'claude.ai 版有「問一個禪修問題」');
 await pg.fill('#mzQ','坐久了腿麻怎麼辦？');await pg.click('[data-act=mzAskGo]');await pg.waitForTimeout(800);
 ok(/只數吐氣/.test(await pg.textContent('.mzqa-a'))&&/坐久了腿麻/.test(await pg.textContent('.mzqa-q')),'提問得到回答並保留在頁面');
 const pr2=await pg.evaluate(()=>window.__pr[1]||'');if(process.env.SHOWPR)console.log(pr2);ok(/的問題：\n坐久了腿麻怎麼辦？/.test(pr2)&&/腿|麻|痛/.test(pr2.split('禪修資料庫')[1]||''),'提問的提示詞挑出腿麻相關教導');
 await pg.reload();await pg.waitForTimeout(900);ok(/坐久了腿麻/.test(await pg.textContent('.mzqa')),'重新整理後問答還在');
 const n=await pg.evaluate(()=>window.__pr.length);await pg.fill('#mzQ','我真的不想活了');await pg.click('[data-act=mzAskGo]');await pg.waitForTimeout(500);
 ok(await pg.evaluate(()=>window.__pr.length)===n,'自傷字眼：不送給 Claude，改給求助資訊');await c.close()}
{const {c,pg}=await setup('file://'+P.join(__dirname,'../../index.html'),false);
 const fb=await pg.textContent('.mzfb');ok(fb.length>20&&!/Claude/.test(fb),'網站版：維持原本的規則回饋');ok(!(await pg.$('.mzqa')),'網站版：沒有提問框');await c.close()}
ok(!errs.length,'沒有錯誤 '+errs.join(' | '));await b.close();process.exit(fail?1:0)})();
