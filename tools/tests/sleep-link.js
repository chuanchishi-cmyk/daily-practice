// 作息觀測第二期：睡眠和白天的對照（睡滿 7 小時 vs 沒睡滿的隔天專注、心境；運動的晚上睡得如何）；紀錄不夠時說明還差幾晚
require('./_keep');
const {chromium}=require('playwright');const fs=require('fs');const SP=require('os').tmpdir()+'/';const SRC=require('path').join(__dirname,'../../src/studydesk.html');
(async()=>{const b=await chromium.launch();const errs=[];let fail=0;
fs.writeFileSync(SP+'tslk.html','<!doctype html><meta charset=utf-8><body>'+fs.readFileSync(SRC,'utf8'));
const ok=(c,m)=>{console.log((c?'ok   ':'FAIL ')+m);if(!c)fail++};
const T=new Date(Date.now()+8*3600e3),d=n=>new Date(T.getTime()-n*864e5).toISOString().slice(0,10);
const mk=n=>{const days={};for(let i=1;i<=n;i++){const k=d(i),full=i%2===0;days[k]={date:k,slp:full?{bed:'23:00',wake:'07:00',q:4}:{bed:'01:00',wake:'06:30',q:2},
  sessions:Array.from({length:full?6:2},(_,j)=>({id:k+j,min:25})),counts:{},j:{mood:full?4:2}};if(i%2===1)days[d(i+1)]=Object.assign(days[d(i+1)]||{date:d(i+1)},{sport:[{id:'sp'+i,type:'run'}]})}return days};
const run=async(days,fn)=>{const c=await b.newContext({viewport:{width:390,height:844},timezoneId:'Asia/Taipei'});
  await c.addInitScript(days=>{sessionStorage.setItem('sd-splash-seen','1');localStorage.setItem('sd-welcome','true');localStorage.setItem('sd-tips',JSON.stringify({done:{'n-qn':'yes','n-work':'yes','n-sleep':'yes'},last:'',cur:null}));
    if(!localStorage.getItem('studydesk-v1'))localStorage.setItem('studydesk-v1',JSON.stringify({meta:{main:{}},days,mocks:{},mistakes:{},projects:{},reviews:{},quiz:{},quotes:{},pnotes:{},pages:{}}))},days);
  const pg=await c.newPage();pg.on('pageerror',e=>errs.push(e.message));await pg.goto('file://'+SP+'tslk.html#quiz');await pg.waitForTimeout(900);await fn(pg);await c.close()};
await run(mk(5),async pg=>{ok(/再記 3 晚/.test(await pg.textContent('.slplink')),'紀錄不到 8 晚：說明再記幾晚就能看');});
await run(mk(16),async pg=>{const t=await pg.textContent('.slplink');
  ok(/睡滿 7 小時的隔天，專注平均 2 時 30 分，比沒睡滿的日子多 1 時 40 分/.test(t),'睡滿 7 小時 vs 沒睡滿：隔天專注的差別');
  ok(/心境平均 4 分，比沒睡滿的日子高 2 分/.test(t),'隔天心境的差別');
  ok(/不一定是因果/.test(t),'說明只是傾向、不一定是因果');
  ok((await pg.$$('.slpins li')).length<=5,'最多列 5 則');});
console.log('errors',errs);await b.close();process.exit(fail||errs.length?1:0)})();
