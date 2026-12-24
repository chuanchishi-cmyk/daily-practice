// 專注力（大量閱讀）：20＋5 常用設定、專注分兩段（前半純讀、後半查證，中間輕響一聲）、休息提示、上次停在、耐力校準建議
require('./_keep');
const {chromium,devices}=require('playwright');const fs=require('fs');const SP=require('os').tmpdir()+'/';const SRC=require('path').join(__dirname,'../../src/studydesk.html');
(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});const errs=[];let fail=0;
fs.writeFileSync(SP+'tfoc.html','<!doctype html><meta charset=utf-8><body>'+fs.readFileSync(SRC,'utf8'));
const ok=(cond,msg)=>{console.log((cond?'ok   ':'FAIL ')+msg);if(!cond)fail++};
const c=await b.newContext(devices['iPhone 13']);
await c.addInitScript(()=>{sessionStorage.setItem('sd-splash-seen','1');localStorage.setItem('sd-welcome','true');
  window.__st=[];const o=OscillatorNode.prototype.start;OscillatorNode.prototype.start=function(t){window.__st.push({d:Math.round(((t||0)-this.context.currentTime)),f:this.frequency.value});return o.apply(this,arguments)};
  const D=Date;if(!sessionStorage.getItem('__off'))sessionStorage.setItem('__off',String(new D('2026-12-21T10:00:00')-D.now()));window.__off=+sessionStorage.getItem('__off');class FD extends D{constructor(...a){if(a.length)super(...a);else super(D.now()+window.__off)}static now(){return D.now()+window.__off}};window.Date=FD});
const pg=await c.newPage();pg.on('pageerror',e=>errs.push(e.message));
const U='file://'+SP+'tfoc.html';
await pg.goto(U+'#prefs');await pg.waitForTimeout(800);
await pg.click('details[data-fold=pomo] summary');await pg.waitForTimeout(200);
await pg.click('[data-act=pomoPre][data-v="20,5,15,3"]');await pg.waitForTimeout(200);
await pg.check('[data-ch=pomoSplit]');await pg.waitForTimeout(200);
const m=await pg.evaluate(()=>JSON.parse(localStorage.getItem('studydesk-v1')).meta.main);
ok(JSON.stringify(m.pomo)==='{"work":20,"short":5,"long":15,"every":3}'&&m.pomoSplit===true,'常用 20＋5・每 3 個長休，打開專注分兩段');
ok(await pg.locator('[data-act=pomoPre][data-v="20,5,15,3"]').getAttribute('aria-pressed')==='true','目前的常用設定標示為選取');
await pg.goto(U+'#today');await pg.waitForTimeout(700);
ok(/前半/.test(await pg.textContent('#pomoPh')),'開始前顯示「前半・只往下讀」');
await pg.click('[data-act=ptoggle]');await pg.waitForTimeout(400);
const mid=await pg.evaluate(()=>window.__st.filter(x=>Math.abs(x.f-1175)<1).map(x=>x.d));
ok(mid.some(d=>Math.abs(d-600)<=2),'中間（第 10 分鐘）排好一聲輕響（'+mid.join('、')+' 秒）');
await pg.evaluate(()=>{window.__off+=11*60000;sessionStorage.setItem('__off',window.__off)});await pg.waitForTimeout(1300);
ok(/後半/.test(await pg.textContent('#pomoPh')),'過了一半顯示「後半・集中查剛才標記的地方」');
// 結束 → 記錄時寫下停在哪裡
await pg.evaluate(()=>{window.__off+=10*60000;sessionStorage.setItem('__off',window.__off)});await pg.waitForTimeout(1500);
const rec=await pg.locator('#rNote').count();ok(rec===1,'時間到，出現記錄表');
if(rec){await pg.fill('#rNote','第三章第二節，下次先查兩個名詞');await pg.click('[data-act=recSave]');await pg.waitForTimeout(400)}
const brk=await pg.locator('section.pomo .brktip').textContent().catch(()=>'');
ok(/休息時/.test(brk)&&/(遠方|喝一杯水|深蹲)/.test(brk),'沒開工作上班也有休息提示：'+brk.replace(/\s+/g,' ').slice(0,60));
await pg.click('[data-act=pskip]');await pg.waitForTimeout(300);
const rs=await pg.locator('section.pomo .resume').textContent().catch(()=>'');
ok(/上次停在：第三章第二節/.test(rs),'下一顆同標籤顯示「上次停在」：'+rs);
// 耐力校準：兩週 7 天、12 顆 20 分鐘
await pg.evaluate(()=>{const L=JSON.parse(localStorage.getItem('studydesk-v1'));const sub=document.querySelector('.tagc.on').dataset.id;const now=new Date();
  for(let i=1;i<=7;i++){const d=new Date(now-i*864e5),k=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');L.days[k]={sessions:[0,1].map(j=>({id:'x'+i+j,t:new Date(d.getTime()-j*36e5).toISOString(),min:20,sub,note:''}))}}
  localStorage.setItem('studydesk-v1',JSON.stringify(L));localStorage.setItem('sd-tips',JSON.stringify({done:{},last:'',cur:{id:'span-25',d:(()=>{const d=new Date();return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')})()}}))});
await pg.reload();await pg.waitForTimeout(900);
const tip=await pg.locator('.tipcard').textContent().catch(()=>'');
ok(/20 分鐘的番茄已經很穩了/.test(tip)&&/改成 25 分鐘/.test(tip),'耐力校準建議出現：'+tip.slice(0,40));
await pg.click('.tipcard [data-act=tipGo]').catch(()=>{});await pg.waitForTimeout(300);
ok(await pg.evaluate(()=>JSON.parse(localStorage.getItem('studydesk-v1')).meta.main.pomo.work)===25,'按下後番茄鐘改成 25 分鐘');
ok(!errs.length,'沒有錯誤 '+errs.join(' | '));
await b.close();process.exit(fail?1:0)})();
