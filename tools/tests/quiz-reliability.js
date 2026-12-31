// 我的最佳狀態的可靠度：MCTQ 補眠校正（MSFsc）、休假日也用鬧鐘的提醒、價值題的錨點題（重測可比）、第 3／4 名差距太小時照實說
require('./_keep');
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const b=await chromium.launch();const errs=[];let fail=0;const ok=(c,m)=>{console.log((c?'ok   ':'FAIL ')+m);if(!c)fail++};
const HTML=path.join(__dirname,'../../index.html');
const FX=JSON.parse(fs.readFileSync(path.join(__dirname,'fixtures/quiz-v3.json'),'utf8'));
async function open(seed,lang){const c=await b.newContext({viewport:{width:900,height:900}});
  await c.addInitScript(([seed,lang])=>{sessionStorage.setItem('sd-splash-seen','1');localStorage.setItem('sd-welcome','true');if(lang)localStorage.setItem('sd-lang',JSON.stringify(lang));for(const [k,v] of Object.entries(seed))localStorage.setItem(k,JSON.stringify(v))},[seed,lang]);
  const pg=await c.newPage();pg.on('pageerror',e=>errs.push(e.message));await pg.goto('file://'+HTML+'#quiz');await pg.waitForTimeout(1500);return [c,pg]}
const S=q=>({meta:{main:{}},days:{},quiz:{r1:q},projects:{},reviews:{},quotes:{},pnotes:{},pages:{},mistakes:{},mocks:{}});
// 1 補眠校正：平日 00:30–07:00（6.5 h），休假日 01:00–10:00（9 h）→ 原本 05:30（偏夜型），校正後約 04:36（中間型）
let q=JSON.parse(JSON.stringify(FX));Object.assign(q.energy,{wSleep:1470,wWake:420,fSleep:1500,fWake:600});
let [c,pg]=await open({'studydesk-v1':S(q)});let t=await pg.textContent('#main');
ok(/作息類型\s*中間型/.test(t)&&!/作息類型\s*偏夜型/.test(t),'平日睡不夠、休假日補眠：校正後是中間型，不是偏夜型');
ok(!/\d\d:\d\d\.\d/.test(t),'時間都是整分鐘，沒有小數（例如 03:34.28…）');
ok(/往前校正了約 54 分鐘（原本是 05:30）/.test(t),'報告說明校正了多少（'+((t.match(/往前校正了約[^。]*/)||[''])[0])+'）');
await c.close();
[c,pg]=await open({'studydesk-v1':S(FX)});t=await pg.textContent('#main');ok(/睡眠中點是 03:45。/.test(t)&&!/\d\d:\d\d\.\d/.test(t),'校正不到 15 分鐘時，顯示和睡著、起床時間對得上的中點（'+((t.match(/睡眠中點是 [^。]*/)||[''])[0])+'）');await c.close();
// 2 休假日也用鬧鐘
q=JSON.parse(JSON.stringify(FX));q.energy.fAlarm=1;[c,pg]=await open({'studydesk-v1':S(q)});
ok(/休假日也要靠鬧鐘/.test(await pg.textContent('#main')),'休假日也用鬧鐘：提醒作息類型只能當參考');await c.close();
// 3 第 3、4 名幾乎一樣：照實說（中文、英文都不夾雜）
q=JSON.parse(JSON.stringify(FX));q.vals.pct.HE=72;q.vals.pct.ST=70;
[c,pg]=await open({'studydesk-v1':S(q)});ok(/「享樂」和「刺激」的分數幾乎一樣/.test(await pg.textContent('#main')),'核心第 3 名和下一名差距很小：照實說');await c.close();
[c,pg]=await open({'studydesk-v1':S(q)},'en');t=await pg.textContent('#main');
ok(/scored almost the same/.test(t)&&!/[\u4e00-\u9fff]/.test((t.match(/[^.]*scored almost the same[^.]*/)||[''])[0]),'英文版的說明沒有夾雜中文');await c.close();
q=JSON.parse(JSON.stringify(FX));[c,pg]=await open({'studydesk-v1':S(q)});ok(!/分數幾乎一樣/.test(await pg.textContent('#main')),'差距明顯時不顯示');await c.close();
// 4 錨點題：開始新測驗時，每個價值都含第 1 句
[c,pg]=await open({'studydesk-v1':S(FX),'sd-quiz':{v:3,step:3,a:{},pairs:null},'sd-qzit':{}});
let it=await pg.evaluate(()=>JSON.parse(localStorage.getItem('sd-qzit')||'{}'));
ok(Object.keys(it).length===12&&Object.values(it).every(a=>a.includes(0)&&a.length===3&&new Set(a).size===3),'價值題：每個價值 3 句，其中一句是固定的錨點題');
let nq=await pg.evaluate(()=>document.querySelectorAll('#main .likert').length);ok(nq===18,'價值第 1 頁 18 句（'+nq+'）');await c.close();
[c,pg]=await open({'studydesk-v1':S(FX),'sd-quiz':{v:3,step:4,a:{},pairs:null}});nq=await pg.evaluate(()=>document.querySelectorAll('#main .likert').length);ok(nq===18,'價值第 2 頁 18 句（'+nq+'）');await c.close();
// 情境題：15 題，每個價值 5 次
[c,pg]=await open({'studydesk-v1':S(FX),'sd-quiz':{v:3,step:5,a:{},pairs:null}});
nq=await pg.evaluate(()=>document.querySelectorAll('#main [id^=q_sc]').length);ok(nq===15,'生活情境 15 題（'+nq+'）');await c.close();
// 年齡：20 歲左右的偏夜型，說明這個年紀本來就最晚
q=JSON.parse(JSON.stringify(FX));Object.assign(q.energy,{wSleep:1530,wWake:510,fSleep:1560,fWake:600,age:'a18'});[c,pg]=await open({'studydesk-v1':S(q)});
ok(/一生中最晚的時候/.test(await pg.textContent('#main')),'18–25 歲的偏夜型：說明這個年紀本來就偏晚');await c.close();
// 5 作息題多了「休假日需要鬧鐘嗎」
[c,pg]=await open({'studydesk-v1':S(FX),'sd-quiz':{v:3,step:1,a:{reg:'y'},pairs:null}});
t=await pg.textContent('#main');ok(/休假日（不用上班、上課的日子）起床時，需要鬧鐘或被人叫醒嗎/.test(t),'作息題問休假日是否需要鬧鐘');ok(/你的年齡大約在哪個範圍/.test(t),'作息題可選答年齡');await c.close();
console.log('errors',errs);await b.close();process.exit(fail||errs.length?1:0)})();
