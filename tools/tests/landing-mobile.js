// 介紹頁手機排版：導覽列一列、功能兩欄、捲過開頭的按鈕後底部出現開始按鈕（畫面上已有開始按鈕時不重複）；電腦版不顯示；英越頁尾版本號不是中文
require('./_keep');
const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const errs=[];let fail=0;const ok=(c,m)=>{console.log((c?'ok   ':'FAIL ')+m);if(!c)fail++};
const F=f=>'file://'+path.join(__dirname,'../../',f);
let p=await b.newPage({viewport:{width:390,height:844}});p.on('pageerror',e=>errs.push(e.message));
await p.goto(F('habit-tracker.html'));await p.waitForTimeout(400);
const nav=await p.evaluate(()=>{const l=document.querySelector('nav.top .links'),as=[...l.querySelectorAll('a')];return {rows:new Set(as.map(a=>Math.round(a.getBoundingClientRect().top))).size,scroll:l.scrollWidth>l.clientWidth}});
ok(nav.rows===1&&nav.scroll,'手機：導覽列只有一列，可以左右滑');
const cols=await p.evaluate(()=>getComputedStyle(document.querySelector('.grid')).gridTemplateColumns.split(' ').length);ok(cols===2,'手機：功能兩欄（'+cols+'）');
const st=()=>p.evaluate(()=>document.querySelector('.mcta').classList.contains('on'));
ok(!(await st()),'開頭：不顯示底部按鈕');
await p.evaluate(()=>{const g=document.querySelector('details');scrollTo(0,g.getBoundingClientRect().top+scrollY-200)});await p.waitForTimeout(500);ok(await st(),'捲過開頭的按鈕後：底部出現開始按鈕');
await p.evaluate(()=>document.querySelector('.duo .cta').scrollIntoView({block:'center'}));await p.waitForTimeout(500);ok(!(await st()),'畫面上已有開始按鈕：底部按鈕先隱藏');
await p.close();
p=await b.newPage({viewport:{width:1200,height:900}});await p.goto(F('habit-tracker.html'));await p.evaluate(()=>scrollTo(0,1500));await p.waitForTimeout(400);
ok(await p.evaluate(()=>getComputedStyle(document.querySelector('.mcta')).display==='none'),'電腦版：不顯示底部按鈕');await p.close();
for(const f of ['en.html','vi.html','seasons-en.html','best-state-vi.html']){p=await b.newPage();await p.goto(F(f));const t=await p.textContent('footer');ok(!/版本/.test(t)&&/(Version|Phiên bản) \d/.test(t),f+' 頁尾版本號是該語言（'+t.match(/(Version|Phiên bản|版本)[^・]*/)[0]+'）');await p.close()}
console.log('errors',errs);await b.close();process.exit(fail||errs.length?1:0)})();
