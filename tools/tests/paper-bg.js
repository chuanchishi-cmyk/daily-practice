// 宣紙紋背景：手機、桌面、深色模式都在 body 背景上（不要被手機專用的規則蓋掉）；四季紋路各不相同，深色是夜紙（不畫纖維色）
require('./_keep');
const {chromium,devices}=require('playwright');const fs=require('fs');const SP=require('os').tmpdir()+'/';const SRC=require('path').join(__dirname,'../../src/studydesk.html');
(async()=>{const b=await chromium.launch();let fail=0;const ok=(c,m)=>{console.log((c?'ok   ':'FAIL ')+m);if(!c)fail++};
fs.writeFileSync(SP+'tpaper.html','<!doctype html><meta charset=utf-8><body>'+fs.readFileSync(SRC,'utf8'));
for(const [n,o] of [['手機',devices['iPhone 13']],['桌面',{viewport:{width:1280,height:800}}],['深色',{viewport:{width:1280,height:800},colorScheme:'dark'}]]){
 const c=await b.newContext(o);await c.addInitScript(()=>{sessionStorage.setItem('sd-splash-seen','1');localStorage.setItem('sd-welcome','true')});const pg=await c.newPage();
 await pg.goto('file://'+SP+'tpaper.html#today');await pg.waitForTimeout(700);
 const bg=await pg.evaluate(()=>getComputedStyle(document.body).backgroundImage);ok(/svg\+xml/.test(bg)&&/feTurbulence/.test(bg),n+'：body 有紙紋');await c.close()}
{const c=await b.newContext({viewport:{width:1000,height:700}});await c.addInitScript(()=>{sessionStorage.setItem('sd-splash-seen','1');localStorage.setItem('sd-welcome','true')});const pg=await c.newPage();await pg.goto('file://'+SP+'tpaper.html#today');await pg.waitForTimeout(600);
 const got={};for(const s of ['spring','summer','autumn','winter']){got[s]=await pg.evaluate(s=>{document.documentElement.dataset.season=s;return getComputedStyle(document.body).backgroundImage},s)}
 ok(new Set(Object.values(got)).size===4,'四季各有不同的紙紋');
 const dk=await pg.evaluate(()=>{document.documentElement.dataset.theme='dark';return getComputedStyle(document.body).backgroundImage});ok(/\.94/.test(dk)&&!Object.values(got).includes(dk),'深色模式用夜紙');await c.close()}
await b.close();process.exit(fail?1:0)})();
