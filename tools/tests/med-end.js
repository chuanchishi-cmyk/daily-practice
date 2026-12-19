// 靜心結束：兩聲拍板間隔 1.7 秒，第二聲後 1.7 秒響引磬；鈴聲後一分鐘內不出現任何填寫提示，一分鐘後才出現
require('./_keep');
const {chromium,devices}=require('playwright');const fs=require('fs');const SP=require('os').tmpdir()+'/';const SRC=require('path').join(__dirname,'../../src/studydesk.html');
(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});const errs=[];let fail=0;
fs.writeFileSync(SP+'tmend.html','<!doctype html><meta charset=utf-8><body>'+fs.readFileSync(SRC,'utf8'));
const ok=(cond,msg)=>{console.log((cond?'ok   ':'FAIL ')+msg);if(!cond)fail++};
const c=await b.newContext(devices['iPhone 13']);
await c.addInitScript(()=>{sessionStorage.setItem('sd-splash-seen','1');localStorage.setItem('sd-welcome','true');
  if(!localStorage.getItem('sd-mtimer'))localStorage.setItem('sd-mtimer',JSON.stringify({min:1,method:'感受呼吸',running:false,endAt:0,left:null}));
  window.__dc=0;const dc=AudioNode.prototype.disconnect;AudioNode.prototype.disconnect=function(){window.__dc++;return dc.apply(this,arguments)};window.__vib=0;try{navigator.vibrate=()=>{window.__vib++;return true}}catch{}window.__st=[];const o=OscillatorNode.prototype.start;OscillatorNode.prototype.start=function(t){window.__st.push({d:Math.round(((t||0)-this.context.currentTime)*10)/10,f:this.frequency.value});return o.apply(this,arguments)};
  const D=Date;window.__off=+(sessionStorage.getItem('__off')||0);class FD extends D{constructor(...a){if(a.length)super(...a);else super(D.now()+window.__off)}static now(){return D.now()+window.__off}};window.Date=FD});
const pg=await c.newPage();pg.on('pageerror',e=>errs.push(e.message));
await pg.goto('file://'+SP+'tmend.html#mind');await pg.waitForTimeout(700);
await pg.click('main [data-act=mToggle]');await pg.waitForTimeout(400);
const st=await pg.evaluate(()=>window.__st);
const at=lo=>[...new Set(st.filter(x=>x.d>lo&&x.d<70).map(x=>Math.round(x.d)))].sort((a,b)=>a-b);
const r1=v=>Math.round(v*10)/10,wood=[...new Set(st.filter(x=>x.d>30&&x.d<59.5&&Math.abs(x.f-1180)>=2).map(x=>r1(x.d)))].sort((a,b)=>a-b),bell=[...new Set(st.filter(x=>x.d>30&&x.d<70&&Math.abs(x.f-1180)<2).map(x=>r1(x.d)))];
ok(wood.length===2&&Math.abs(wood[1]-wood[0]-1.7)<.15,'結束前兩聲拍板，間隔 1.7 秒（第 '+wood.join('、')+' 秒）');
ok(bell.length===1&&Math.abs(bell[0]-wood[1]-1.7)<.15&&Math.abs(bell[0]-60.1)<.3,'第二聲拍板後 1.7 秒、時間到時響引磬（第 '+bell.join('、')+' 秒）');
// 走進最後幾秒（拍板之間）：已排好的結束序列不能被重排或取消
const jmp=await pg.evaluate(()=>{const m=JSON.parse(localStorage.getItem('sd-mtimer'));const j=m.endAt-Date.now()-2600;window.__st.length=0;window.__dc=0;window.__off+=j;return j});await pg.waitForTimeout(1500);
const mid=await pg.evaluate(()=>({dc:window.__dc,re:window.__st.length}));
ok(mid.dc===0&&mid.re===0,'最後幾秒：拍板與引磬照原本的排程，不會被取消重排（取消 '+mid.dc+'、重排 '+mid.re+'）');
await pg.evaluate(j=>{window.__off-=j},jmp);
// 跳到結束
// 假時鐘的偏移也登記成 init script：sessionStorage 在負載下重新整理時可能遺失剛寫入的值，頁面就會回到真實時間
const jump=async s=>{const off=await pg.evaluate(s=>{window.__off+=s*1000;sessionStorage.setItem('__off',String(window.__off));return window.__off},s);await c.addInitScript(o=>{window.__off=o},off);await pg.waitForTimeout(1500)};
await jump(61);
const held=await pg.evaluate(()=>({rows:document.querySelectorAll('.prhold').length,inputs:document.querySelectorAll('[data-act=prQ]').length,hint:/點一筆可以展開/.test(document.querySelector('main').textContent)}));
ok(held.rows===1&&held.inputs===0&&!held.hint,'鈴聲後一分鐘內：只列出這次練習，沒有填寫欄位和提示');
ok(await pg.evaluate(()=>window.__vib)===0,'鈴聲時不震動（震動和通知延到一分鐘後）');
await jump(62);await pg.reload();await pg.waitForFunction(()=>document.querySelectorAll('.prhold').length===0&&document.querySelectorAll('[data-act=prQ]').length>0,null,{timeout:30000}).catch(()=>{});
const after=await pg.evaluate(()=>({rows:document.querySelectorAll('.prhold').length,inputs:document.querySelectorAll('[data-act=prQ]').length}));
ok(after.rows===0&&after.inputs>0,'一分鐘後：出現安住程度、觀察筆記等填寫欄位');
console.log('errors',errs);await b.close();process.exit(fail||errs.length?1:0)})();
