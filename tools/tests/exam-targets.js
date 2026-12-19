// 錯題本第三批：目標分數與差距（1–6 總分 4.75→5.0、4.25→4.5）、0–30 只在有舊成績時顯示、計時記錯題數與題型目標、一週回顧卡、日期「預定」與報名提醒
require('./_keep');
const {chromium}=require('playwright');const fs=require('fs');const SP=require('os').tmpdir()+'/';const SRC=require('path').join(__dirname,'../../src/studydesk.html');
(async()=>{const b=await chromium.launch();const errs=[];let fail=0;
fs.writeFileSync(SP+'texT.html','<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><body>'+fs.readFileSync(SRC,'utf8'));
const ok=(c,m)=>{console.log((c?'ok   ':'FAIL ')+m);if(!c)fail++};
const c=await b.newContext({viewport:{width:390,height:844},timezoneId:'Asia/Taipei'});
await c.addInitScript(()=>{sessionStorage.setItem('sd-splash-seen','1');localStorage.setItem('sd-welcome','true');
  // 2026-12-06 是週日（預設回顧日）
  const D=Date;window.__off=new D('2026-12-06T10:00:00+08:00')-D.now();class FD extends D{constructor(...a){if(a.length)super(...a);else super(D.now()+window.__off)}static now(){return D.now()+window.__off}};window.Date=FD;
  try{navigator.clipboard.writeText=async t=>{window.__clip=t}}catch{}
  if(localStorage.getItem('studydesk-v1'))return;
  localStorage.setItem('sd-tips',JSON.stringify({done:{'n-qn':'yes','n-work':'yes','n-sleep':'yes'},last:'',cur:null}));
  const tests=(k,arr)=>arr.map((w,i)=>({id:k+i,t:k+'T09:0'+i+':00',pid:'tFill',name:'填字',min:3,segs:1,of:1,full:true,wrong:w,qn:10}));
  localStorage.setItem('studydesk-v1',JSON.stringify({meta:{main:{hidden:[],optIn:{},scale:'band',mkSubjects:[{id:'mkA',n:'閱讀',c:1}],
      timers:[{id:'tFill',name:'填字',segs:[{n:'填字',s:180}],maxWrong:1}],exams:[{id:'e1',name:'托福',date:'2027-01-20',tentative:true,regBy:'2026-12-10'}]}},
    days:{'2026-11-24':{date:'2026-11-24',tests:tests('2026-11-24',[1,0])},'2026-12-02':{date:'2026-12-02',tests:tests('2026-12-02',[1,1,0])}},
    mocks:{m1:{date:'2026-11-01',scale:'band',r:4,l:4.5,s:4.5,w:4},m2:{date:'2026-12-01',scale:'band',r:5,l:5,s:4.5,w:4.5}},projects:{},reviews:{},quiz:{},quotes:{},pnotes:{},pages:{},
    mistakes:{a:{sub:'mkA',q:'題 1',causes:['單字'],created:'2026-12-03',stage:0,due:'2026-12-07',hist:[{d:'2026-12-04',ok:true}]},b:{sub:'mkA',q:'題 2',causes:['單字'],created:'2026-12-05',stage:0,due:'2026-12-06',hist:[]}}}))});
const pg=await c.newPage();pg.on('pageerror',e=>errs.push(e.message));
await pg.goto('file://'+SP+'texT.html#exam');await pg.waitForTimeout(800);
const segs=await pg.$$eval('[data-act=scale]',x=>x.map(y=>y.textContent));
ok(!segs.includes('托福 0–30')&&segs.includes('托福 1–6'),'沒有 0–30 的舊成績：計分方式不出現「托福 0–30」');
const tot=await pg.$$eval('table:not(.scgap) tbody tr td b',x=>x.map(y=>y.textContent));
ok(tot.includes('5.0')&&tot.includes('4.5'),'1–6 總分：4.75→5.0、4.25→4.5（'+tot.join('、')+'）');
await pg.click('[data-act=scTgtT]');await pg.waitForTimeout(200);
for(const [k,v] of [['r','5.5'],['l','5.5'],['s','5'],['w','5']]){await pg.fill(`[data-ch=scTgt][data-k=${k}]`,v);await pg.dispatchEvent(`[data-ch=scTgt][data-k=${k}]`,'change');await pg.waitForTimeout(150)}
const gap=await pg.textContent('.scgap');
ok(/最新/.test(gap)&&/目標/.test(gap)&&/還差 0.5/.test(gap),'成績卡上方：最新／目標／還差（'+gap.replace(/\s+/g,' ').slice(0,80)+'…）');
ok((await pg.$$('svg.chart line[stroke-dasharray]')).length===4,'折線圖畫出四條目標虛線');
ok(/近 5 次平均錯 0.6 題，在目標（1 題）內/.test(await pg.textContent('.xcount')),'計時：近 5 次平均錯幾題、和題型目標比較');
ok(await pg.isVisible('.exweek'),'週日：目標衝刺頁上方出現一週回顧');
await pg.click('[data-act=exWeekCopy]');await pg.waitForTimeout(200);const clip=await pg.evaluate(()=>window.__clip||'');
ok(/練習 3 組/.test(clip)&&/新增 2 題，複習 1 次/.test(clip)&&/單字 2 題/.test(clip)&&/還差/.test(clip),'回顧可複製成文字：練習、新增與複習、最常錯、離目標（'+clip.split('\n').length+' 行）');
ok(/可以減量：填字/.test(clip),'連續兩週在題型目標內：建議可以減量');
ok(/預定/.test(await pg.textContent('.exlist')),'還沒報名：日期旁標「預定」');
await pg.goto('file://'+SP+'texT.html#today');await pg.waitForTimeout(600);
ok(/記得報名/.test(await pg.textContent('main'))&&/還有 4 天/.test(await pg.textContent('main')),'今日頁：報名截止前提醒「記得報名」');
await pg.goto('file://'+SP+'texT.html#exam');await pg.waitForTimeout(500);
await pg.click('[data-ch=exTent]');await pg.waitForTimeout(300);
ok(!/預定/.test(await pg.textContent('.exlist')),'取消「還沒報名」：不再標預定');
console.log('errors',errs);await b.close();process.exit(fail||errs.length?1:0)})();
