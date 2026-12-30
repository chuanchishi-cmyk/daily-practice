// 四季：依節氣切換底色（立春、立夏、立秋、立冬為界），開場畫面附當令節氣插畫；設定可關
require('./_keep');
const {chromium}=require('playwright');const fs=require('fs');const SP=require('os').tmpdir()+'/';const SRC=require('path').join(__dirname,'../../src/studydesk.html');
(async()=>{const b=await chromium.launch();const errs=[];let fail=0;
fs.writeFileSync(SP+'tseason.html','<!doctype html><meta charset=utf-8><body>'+fs.readFileSync(SRC,'utf8'));
const ok=(c,m)=>{console.log((c?'ok   ':'FAIL ')+m);if(!c)fail++};
const at=async(iso,fn,splash)=>{const c=await b.newContext({viewport:{width:390,height:800},timezoneId:'Asia/Taipei'});
  await c.addInitScript(([iso,splash])=>{if(!splash)sessionStorage.setItem('sd-splash-seen','1');localStorage.setItem('sd-welcome','true');const D=Date;window.__off=new D(iso)-D.now();class FD extends D{constructor(...a){if(a.length)super(...a);else super(D.now()+window.__off)}static now(){return D.now()+window.__off}};window.Date=FD},[iso,splash]);
  const pg=await c.newPage();pg.on('pageerror',e=>errs.push(e.message));await pg.goto('file://'+SP+'tseason.html#today');await pg.waitForTimeout(700);await fn(pg);await c.close()};
const se=pg=>pg.evaluate(()=>document.documentElement.getAttribute('data-season'));
for(const [iso,want] of [['2027-02-03T10:00:00+08:00','winter'],['2027-02-05T10:00:00+08:00','spring'],['2027-05-07T10:00:00+08:00','summer'],['2026-08-10T10:00:00+08:00','autumn'],['2026-11-10T10:00:00+08:00','winter']])
  await at(iso,async pg=>ok(await se(pg)===want,`${iso.slice(0,10)}：${want}`));
await at('2026-12-14T10:00:00+08:00',async pg=>{const w=await pg.evaluate(()=>({line:document.getElementById('spLine').textContent,glow:document.getElementById('spGlow').className,fx:document.querySelectorAll('#spFx i').length,jq:!!document.getElementById('spJq'),bg:getComputedStyle(document.getElementById('splash')).backgroundColor}));ok(w.bg==='rgb(243, 238, 231)','冬天開場畫面是帶暖的雪白（'+w.bg+'）');
  ok(/冬|暖|熱茶|早點睡|圍爐|春天的力氣/.test(w.line),'開場畫面：冬天的一句話（'+w.line+'）');ok(/on/.test(w.glow)&&w.fx===0&&!w.jq,'平常日子：暖光，沒有飄落，也沒有節氣小圖示')},true);
await at('2026-12-07T10:00:00+08:00',async pg=>{const w=await pg.evaluate(()=>({cls:document.getElementById('spFx').className,n:document.querySelectorAll('#spFx i').length,glow:document.getElementById('spGlow').className}));
  ok(/fx-snow/.test(w.cls)&&w.n>0&&!/on/.test(w.glow),'節氣前後（大雪）：細雪（'+w.n+' 片）')},true);
await at('2027-03-21T10:00:00+08:00',async pg=>{ok(/fx-petal/.test(await pg.evaluate(()=>document.getElementById('spFx').className)),'春分：花瓣')},true);
await at('2026-12-10T10:00:00+08:00',async pg=>{const bg=await pg.evaluate(()=>getComputedStyle(document.body).backgroundColor);ok(bg==='rgb(246, 243, 239)','初冬的底色是帶暖的雪白（'+bg+'）');const nb=await pg.evaluate(()=>getComputedStyle(document.documentElement).getPropertyValue('--hint').trim());ok(nb==='#a8714b','冬天的提示用暖色（'+nb+'）')});
await at('2027-05-07T10:00:00+08:00',async pg=>{const bg=await pg.evaluate(()=>getComputedStyle(document.body).backgroundColor);ok(bg==='rgb(241, 244, 243)','初夏的底色是淡雅的月白青（'+bg+'）');
  await pg.goto('file://'+SP+'tseason.html#prefs');await pg.waitForTimeout(500);await pg.$eval('[data-act=seasonSet][data-v=off]',e=>e.click());await pg.waitForTimeout(300);
  ok(!(await se(pg)),'設定關掉「隨四季變換」：回到原本的底色');
  await pg.reload();await pg.waitForFunction(()=>document.querySelector('main')&&document.querySelector('main').children.length,null,{timeout:10000}).catch(()=>{});await pg.waitForTimeout(300);ok(!(await se(pg)),'重新打開也維持關閉')});
await at('2027-01-12T10:00:00+08:00',async pg=>{const v=await pg.evaluate(()=>[document.documentElement.dataset.phase,getComputedStyle(document.body).backgroundColor]);ok(v[0]==='late'&&v[1]==='rgb(247, 242, 240)','冬末（小寒）：轉為淡淡的梅紅（'+v.join('、')+'）')});
console.log('errors',errs);await b.close();process.exit(fail||errs.length?1:0)})();
