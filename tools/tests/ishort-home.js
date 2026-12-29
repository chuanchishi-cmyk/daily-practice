// iPhone 主畫面 App 的「iPhone 一鍵開始」設定：先說明捷徑會打開 Safari 裡的另一份日課，建議兩邊連同一個 Google 帳號；Safari 裡不顯示
require('./_keep');
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const b=await chromium.launch();const errs=[];let fail=0;const ok=(c,m)=>{console.log((c?'ok   ':'FAIL ')+m);if(!c)fail++};
const HTML=fs.readFileSync(path.join(__dirname,'../../index.html'),'utf8');
const UA='Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1';
async function txt(home){const c=await b.newContext({viewport:{width:390,height:844},userAgent:UA});
  await c.route('https://rike.test/**',r=>r.fulfill({contentType:'text/html',body:HTML}));
  await c.addInitScript(home=>{sessionStorage.setItem('sd-splash-seen','1');localStorage.setItem('sd-welcome','true');if(home)Object.defineProperty(navigator,'standalone',{get:()=>true})},home);
  const pg=await c.newPage();pg.on('pageerror',e=>errs.push(e.message));await pg.goto('https://rike.test/index.html#prefs');await pg.waitForTimeout(1500);
  const t=await pg.evaluate(()=>{const d=[...document.querySelectorAll('details')].find(x=>/iPhone 一鍵開始/.test(x.textContent));if(d)d.open=true;return d?d.textContent:''});
  const btn=!!(await pg.$('details[open] [data-act=gdOn]'));await c.close();return [t,btn]}
let [t,btn]=await txt(true);
ok(/你現在用的是主畫面上的日課/.test(t)&&/同一個 Google 帳號/.test(t),'主畫面 App：說明捷徑打開的是另一份，建議連同一個 Google 帳號');
ok(btn,'附「這裡先連上 Google 同步」');
[t]=await txt(false);ok(t&&!/你現在用的是主畫面上的日課/.test(t),'Safari 裡：不顯示這段');
console.log('errors',errs);await b.close();process.exit(fail||errs.length?1:0)})();
