// 從 iPhone 捷徑（#go=）打開、Google 同步通行證已過期：第一次點畫面時順便續上（帶記住的帳號，不要求同意）；
// 沒開同步、或通行證還有效時，點畫面不會跳登入
require('./_keep');
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const b=await chromium.launch();const errs=[];let fail=0;const ok=(c,m)=>{console.log((c?'ok   ':'FAIL ')+m);if(!c)fail++};
const HTML=fs.readFileSync(path.join(__dirname,'../../index.html'),'utf8');
async function run(seed){
  const c=await b.newContext({viewport:{width:390,height:844}});
  await c.route('https://rike.test/**',r=>{const u=r.request().url();if(/\.html|\/(#.*)?$/.test(u))return r.fulfill({contentType:'text/html',body:HTML});r.fulfill({status:404,body:''})});
  await c.route('https://accounts.google.com/gsi/client',r=>r.fulfill({contentType:'text/javascript',body:`window.__req=[];window.google={accounts:{oauth2:{initTokenClient:cfg=>({requestAccessToken:o=>{window.__req.push(o);setTimeout(()=>cfg.callback({access_token:'new',expires_in:3600}),10)}}),revoke:()=>{}}}};`}));
  await c.route('https://www.googleapis.com/**',r=>{const u=r.request().url();
    if(/files\?spaces/.test(u))return r.fulfill({contentType:'application/json',body:JSON.stringify({files:[]})});
    r.fulfill({contentType:'application/json',body:'{"id":"f1"}'})});
  await c.addInitScript(seed);
  const pg=await c.newPage();pg.on('pageerror',e=>errs.push(e.message));
  let toasts=[];await pg.exposeFunction('__t',t=>toasts.push(t));
  await pg.addInitScript(()=>{new MutationObserver(()=>{const t=document.querySelector('.toast,#toast');if(t&&t.textContent)window.__t(t.textContent)}).observe(document,{subtree:true,childList:true,characterData:true})});
  await pg.goto('https://rike.test/index.html#go=pomo');await pg.waitForTimeout(1800);
  await pg.mouse.click(200,420);await pg.waitForTimeout(600);
  const st=await pg.evaluate(()=>({req:window.__req||[],tok:JSON.parse(localStorage.getItem('sd-gd-tok')||'null')}));
  await c.close();return {st,toasts:toasts.join(' | ')};
}
const base=()=>{sessionStorage.setItem('sd-splash-seen','1');localStorage.setItem('sd-welcome','true')};
// 1 同步已開、通行證過期
let r=await run(()=>{sessionStorage.setItem('sd-splash-seen','1');localStorage.setItem('sd-welcome','true');localStorage.setItem('sd-gd-on','true');localStorage.setItem('sd-g-hint','"me@example.com"');localStorage.setItem('sd-gd-tok',JSON.stringify({tok:'old',exp:Date.now()-1000}))});
ok(/續上同步/.test(r.toasts),'提示裡說點一下也會續上同步（'+r.toasts.slice(0,80)+'）');
ok(r.st.req.length===1&&r.st.req[0].prompt===''&&r.st.req[0].login_hint==='me@example.com','第一次點畫面：續上同步，帶記住的帳號、不要求同意');
ok(r.st.tok&&r.st.tok.tok==='new','拿到新的通行證');
// 2 同步已開、通行證有效
r=await run(()=>{sessionStorage.setItem('sd-splash-seen','1');localStorage.setItem('sd-welcome','true');localStorage.setItem('sd-gd-on','true');localStorage.setItem('sd-gd-tok',JSON.stringify({tok:'fresh',exp:Date.now()+3000000}))});
ok(r.st.req.length===0&&!/續上同步/.test(r.toasts),'通行證還有效：不跳登入、不提續上');
// 3 沒開同步
r=await run(base);
ok(r.st.req.length===0&&!/續上同步/.test(r.toasts),'沒開同步：不跳登入');
console.log('errors',errs);await b.close();process.exit(fail||errs.length?1:0)})();
