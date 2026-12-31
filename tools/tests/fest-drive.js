// 春節卡：小年夜、除夕、初一到初五；今日小語最多三句；驅動力題庫每個價值抽兩句、重新測驗換題；作息比對顯示下一次時間
require('./_keep');
const {chromium,devices}=require('playwright');const fs=require('fs');const SP=require('os').tmpdir()+'/';const SRC=require('path').join(__dirname,'../../src/studydesk.html');
(async()=>{const b=await chromium.launch();const errs=[];let fail=0;
fs.writeFileSync(SP+'tfd.html','<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><body>'+fs.readFileSync(SRC,'utf8'));
const ok=(c,m)=>{console.log((c?'ok   ':'FAIL ')+m);if(!c)fail++};
const open=async(at,seed,hash)=>{const c=await b.newContext({viewport:{width:390,height:844},timezoneId:'Asia/Taipei'});
  await c.addInitScript(([at,seed])=>{sessionStorage.setItem('sd-splash-seen','1');localStorage.setItem('sd-welcome','true');localStorage.setItem('sd-tips',JSON.stringify({done:{'n-qn':'yes','n-work':'yes','n-sleep':'yes'},last:'',cur:null}));
    const D=Date,off=new D(at).getTime()-D.now();class FD extends D{constructor(...a){if(a.length)super(...a);else super(D.now()+off)}static now(){return D.now()+off}};window.Date=FD;
    if(seed&&!localStorage.getItem('studydesk-v1'))localStorage.setItem('studydesk-v1',JSON.stringify(seed))},[at,seed]);
  const pg=await c.newPage();pg.on('pageerror',e=>errs.push(e.message));await pg.goto('file://'+SP+'tfd.html'+(hash||'#today'));await pg.waitForTimeout(700);return [c,pg]};
const card=pg=>pg.evaluate(()=>{const e=document.querySelector('.jq');return e?e.innerText.replace(/\s+/g,' '):''});
// 2027 春節 2/6
for(const [d,want] of [['2027-02-03',''],['2027-02-04','小年夜'],['2027-02-05','除夕'],['2027-02-06','春節'],['2027-02-08','春節・初三'],['2027-02-10','春節・初五'],['2027-02-11','']]){
  const [c,pg]=await open(d+'T10:00:00+08:00');const t=await card(pg);ok(want?t.startsWith(want)&&!/明天是|後天是/.test(t):!/春節|除夕|小年夜/.test(t),`${d}：${want||'不顯示春節卡'}（${t.slice(0,16)}）`);await c.close()}
// 今日小語 ≤ 3 句
{const S={meta:{main:{rhAdj:null}},days:{},mocks:{},mistakes:{},projects:{},reviews:{},quiz:{},quotes:{},pnotes:{},pages:{}};
 // reuse a finished quiz result from fixture if available
 const fx=JSON.parse(fs.readFileSync(require('path').join(__dirname,'fixtures/quiz-v3.json'),'utf8'));S.quiz={q1:fx};
 for(const h of ['09','11','14','16','19','23']){const [c,pg]=await open('2026-11-27T'+h+':10:00+08:00',S);const t=await pg.evaluate(()=>{const e=[...document.querySelectorAll('.todaynotes .tn')].find(x=>/今日小語/.test(x.textContent));return e?e.querySelector('.tnt').textContent:''});
   const n=(t.match(/[。！？!?]/g)||[]).length;ok(n<=3&&n>=1,`${h}:10 今日小語 ${n} 句：${t}`);await c.close()}}
// 驅動力：每個價值兩句、重新測驗換題
{const [c,pg]=await open('2026-11-27T10:00:00+08:00',null,'#quiz');
 const get=async()=>{await pg.evaluate(()=>{const q=JSON.parse(localStorage.getItem('sd-quiz')||'null')||{};q.v=3;q.step=3;q.a=Object.assign({reg:'n'},q.a);localStorage.setItem('sd-quiz',JSON.stringify(q))});await pg.reload();await pg.waitForTimeout(500);
   return pg.evaluate(()=>[...document.querySelectorAll('.qq .qt')].map(e=>e.textContent.replace(/^\s*\d+\s*/,'').trim()).filter(t=>t.length>8))};
 const key=await pg.evaluate(()=>Object.keys(localStorage).filter(k=>/quiz|qz/i.test(k)));
 const a1=await get();const it1=await pg.evaluate(()=>JSON.parse(localStorage.getItem('sd-qzit')||'null'));
 ok(it1&&Object.keys(it1).length===12&&Object.values(it1).every(v=>v.length===3&&new Set(v).size===3),'12 個價值各抽 3 句（'+key.join(',')+'）');
 await pg.evaluate(()=>{localStorage.removeItem('sd-quiz')});
 const a2=await get();const it2=await pg.evaluate(()=>JSON.parse(localStorage.getItem('sd-qzit')||'null'));
 const anchor=Object.keys(it2).every(k=>it1[k].includes(0)&&it2[k].includes(0)),rot=Object.keys(it1).every(k=>{const o1=it1[k].filter(i=>i!==0),o2=it2[k].filter(i=>i!==0);return !o1.some(i=>o2.includes(i))});ok(anchor&&rot,'重新測驗：每個價值保留同一句錨點題，另外兩句換成沒用過的');
 await c.close()}

// 語氣：平常書寫內斂的人，不出現情感濃的說法
{const W=/謝謝願意坐下來|比自己以為的還要努力|辛苦了，今天的你|身體會謝謝你|對自己溫柔一點/;const seen=[];
 const days={};for(let i=0;i<10;i++){const d=new Date(Date.UTC(2026,10,18+i)).toISOString().slice(0,10);days[d]={date:d,j:{good:'完成第二章初稿',adjust:'早上可以早點開始',practice:[{id:'p'+i,t:d+'T07:00:00+08:00',min:10,note:'念頭多，後半段比較安定'}]}}}
 for(const d of ['2026-11-27','2026-11-28','2026-11-29','2026-11-30'])for(const h of ['08','11','14','17','20']){const [c,pg]=await open(d+'T'+h+':20:00+08:00',{meta:{main:{hidden:[]}},days,mocks:{},mistakes:{},projects:{},reviews:{},quiz:{},quotes:{},pnotes:{},pages:{}});
   seen.push(await pg.evaluate(()=>{const e=[...document.querySelectorAll('.todaynotes .tn')].find(x=>/今日小語/.test(x.textContent));return e?e.querySelector('.tnt').textContent:''}));await c.close()}
 ok(seen.filter(Boolean).length>=10&&!seen.some(t=>W.test(t)),'內斂的書寫者：20 個時段都沒有情感濃的說法（出現 '+seen.filter(Boolean).length+' 則）')}
console.log('errors',errs);await b.close();process.exit(fail||errs.length?1:0)})();
