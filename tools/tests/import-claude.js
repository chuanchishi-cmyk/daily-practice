// 從 Claude 匯入：貼上 Claude 整理的 JSON → 預覽（可取消勾選）→ 匯入行程、三件事、計畫、目標日、作息、睡眠、筆記 → 整批復原
require('./_keep');
const {chromium}=require('playwright');const fs=require('fs');const SP=require('os').tmpdir()+'/';const SRC=require('path').join(__dirname,'../../src/studydesk.html');
(async()=>{const b=await chromium.launch();const errs=[];let fail=0;
fs.writeFileSync(SP+'timp.html','<!doctype html><meta charset=utf-8><body>'+fs.readFileSync(SRC,'utf8'));
const ok=(c,m)=>{console.log((c?'ok   ':'FAIL ')+m);if(!c)fail++};
const c=await b.newContext({viewport:{width:390,height:844},timezoneId:'Asia/Taipei'});
await c.addInitScript(()=>{sessionStorage.setItem('sd-splash-seen','1');localStorage.setItem('sd-welcome','true');localStorage.setItem('sd-tips',JSON.stringify({done:{'n-qn':'yes','n-work':'yes','n-sleep':'yes'},last:'',cur:null}));
  try{navigator.clipboard.writeText=async t=>{window.__clip=t}}catch{}});
const pg=await c.newPage();pg.on('pageerror',e=>errs.push(e.message));
const S=()=>pg.evaluate(()=>JSON.parse(localStorage.getItem('studydesk-v1')));
const T=new Date(Date.now()+8*3600e3),d=n=>new Date(T.getTime()+n*864e5).toISOString().slice(0,10);
await pg.goto('file://'+SP+'timp.html#prefs');await pg.waitForTimeout(700);
// 已有的計畫（同名合併）與已有的一筆紀錄（復原時不能被影響）
await pg.evaluate(([k])=>{const s=JSON.parse(localStorage.getItem('studydesk-v1'));s.days[k]={date:k,sessions:[{id:'s1',min:25,t:'09:00'}],counts:{},j:{top3:[{t:'原本的事',done:false}]}};
  s.projects.p0={flex:true,name:'論文',type:'other',method:'',deadline:'',created:k,stages:[{id:'st0',name:'文獻回顧',start:'',end:'',status:'',note:'',steps:[{id:'x0',t:'讀第一篇',done:true,due:''}]}],meetings:[],wins:[],prep:[],next:null};
  localStorage.setItem('studydesk-v1',JSON.stringify(s))},[d(1)]);await pg.reload();await pg.waitForTimeout(700);
await pg.$eval('[data-act=impOpen]',e=>e.click());await pg.waitForTimeout(200);
await pg.click('[data-act=impCopy]');ok(/"rike": 1/.test(await pg.evaluate(()=>window.__clip||'')),'複製給 Claude 的說明（含格式）');
await pg.fill('#impIn','隨便寫的文字，沒有格式');await pg.click('[data-act=impGo]');await pg.waitForTimeout(300);
ok(/找不到可以匯入的資料|AI 沒辦法整理/.test(await pg.textContent('#modal')),'貼的文字整理不出來：說明怎麼改，原本的文字還在');ok((await pg.inputValue('#impIn'))==='隨便寫的文字，沒有格式','原本貼的文字保留在框裡');
const J={rike:1,events:[{date:d(2),time:'9:00',end:'10:30',title:'和指導教授會談'},{date:d(3),time:'14:00',title:'讀書會'}],
  top3:[{date:d(1),items:['寫第二章','整理文獻','回信']}],
  projects:[{name:'論文',stages:[{name:'文獻回顧',steps:[{title:'讀第一篇'},{title:'讀第二篇',due:d(5)}]},{name:'寫作',end:d(30),steps:['寫第三章']}]},{name:'新專案',deadline:d(60),stages:[{name:'準備',steps:[{title:'列大綱'}]}]}],
  goals:[{name:'托福',date:d(50)}],rhythm:{sleep:'23:00',wake:'06:45',peak:'09:30'},
  sleep:[{date:d(0),bed:'23:50',wake:'07:00',quality:4}],notes:[{date:d(0),text:'早上精神最好，下午容易累'}],extra:'ignored'};
await pg.fill('#impIn','好的，以下是整理好的內容：\n```json\n'+JSON.stringify(J,null,2)+'\n```\n有問題再告訴我。');await pg.click('[data-act=impGo]');await pg.waitForTimeout(300);
const items=await pg.$$eval('.impit',x=>x.map(y=>y.textContent));
ok(items.length===9,'預覽列出 9 項（'+items.length+'）');
ok(items.some(t=>/已經有同名的計畫/.test(t))&&items.some(t=>/只會補上 2 件/.test(t)),'預覽提醒：同名計畫會合併、三件事只補空格');
await pg.click('.impit:has-text("讀書會") input');await pg.waitForTimeout(100);
ok(/匯入 8 項/.test(await pg.textContent('[data-act=impApply]')),'取消勾選一項：按鈕變成「匯入 8 項」');
await pg.click('[data-act=impApply]');await pg.waitForTimeout(500);
let s=await S();
ok((s.days[d(2)].ev||[]).length===1&&s.days[d(2)].ev[0].t==='09:00'&&!(s.days[d(3)]&&(s.days[d(3)].ev||[]).length),'行程匯入（時間補成 09:00），沒勾的沒匯入');
const t3=s.days[d(1)].j.top3.filter(x=>x&&x.t).map(x=>x.t);ok(t3.length===3&&t3[0]==='原本的事','三件事補在空格，原本的保留（'+t3.join('、')+'）');
const p0=s.projects.p0;ok(p0.stages.length===2&&p0.stages[0].steps.length===2&&p0.stages[1].name==='寫作','同名計畫：新步驟和新階段併進去，重複的步驟略過');
ok(Object.values(s.projects).some(p=>p.name==='新專案'&&p.deadline===d(60)),'新計畫建立');
ok((s.meta.main.exams||[]).some(e=>e.name==='托福'&&e.date===d(50)),'目標日匯入');
ok(s.meta.main.rhAdj&&s.meta.main.rhAdj.sleep===1380&&s.meta.main.rhAdj.wake===405&&s.meta.main.rhAdj.peak==='b2','作息設定匯入（23:00、06:45、高峰上午）');
ok(s.days[d(0)].slp&&s.days[d(0)].slp.bed==='23:50'&&(s.days[d(0)].j.park||[]).some(x=>/精神最好/.test(x.text)),'睡眠紀錄與筆記匯入');
// 匯入後自己又記了一筆
await pg.evaluate(([k])=>{const s=JSON.parse(localStorage.getItem('studydesk-v1'));s.days[k].sessions.push({id:'s2',min:25,t:'15:00'});localStorage.setItem('studydesk-v1',JSON.stringify(s))},[d(1)]);
await pg.goto('file://'+SP+'timp.html#calendar');await pg.reload();await pg.waitForTimeout(600);
await pg.click(`[data-act=calSel][data-k="${d(2)}"]`);await pg.waitForTimeout(200);
ok(/和指導教授會談/.test(await pg.textContent('aside.card')),'月曆：那天的行程看得到');
await pg.goto('file://'+SP+'timp.html#prefs');await pg.waitForTimeout(500);
ok(await pg.isVisible('[data-act=impUndo]'),'設定裡有「復原這次匯入」');
await pg.$eval('[data-act=impUndo]',e=>e.click());await pg.waitForTimeout(500);
s=await S();
ok(!(s.days[d(2)].ev||[]).length&&s.days[d(1)].j.top3.filter(x=>x&&x.t).length===1&&s.days[d(1)].sessions.length===2,'復原：行程、三件事拿掉，匯入後自己記的番茄還在');
ok(s.projects.p0.stages.length===1&&s.projects.p0.stages[0].steps.length===1&&!Object.values(s.projects).some(p=>p.name==='新專案'),'復原：計畫回到匯入前，新計畫移除');
ok(!(s.meta.main.exams||[]).some(e=>e.name==='托福')&&!s.meta.main.rhAdj&&!s.days[d(0)].slp&&!(s.days[d(0)].j.park||[]).length,'復原：目標日、作息設定、睡眠紀錄、筆記都回到匯入前');
console.log('errors',errs);await b.close();process.exit(fail||errs.length?1:0)})();
