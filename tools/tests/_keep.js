// 測試用：讓測試頁面寫進 localStorage／sessionStorage 的資料，在重新整理後一定還在。
// 機器很忙時，無介面的 Chromium 重新整理 file:// 頁面，偶爾會讀到還沒跟上最新寫入的 storage
// （測試假時鐘跳回現在、App 剛存的設定不見），造成和 App 無關的假失敗。
// 這裡在每個測試頁面把 storage 的寫入、刪除、清空同步記在 window.name（重新整理後同步保留），
// 頁面載入時先用它還原。App 仍然要自己寫進 storage，沒寫的東西不會被補上，所以不會掩蓋 App 忘了存檔的問題。
// 用法：在測試檔最上面加一行 require('./_keep');
const pw = require('playwright');
const KEEP = () => {
  const P = Storage.prototype, set = P.setItem, del = P.removeItem, clr = P.clear;
  const which = st => (st === localStorage ? 'l' : 's');
  const read = () => { try { return JSON.parse(window.name || '{}') } catch (e) { return {} } };
  const write = f => { try { const W = read(); W.__st = W.__st || { l: null, s: null }; f(W.__st); window.name = JSON.stringify(W) } catch (e) {} };
  // restore: the mirror holds the full latest contents of each storage it has seen
  try {
    const M = read().__st;
    if (M) for (const [t, st] of [['l', localStorage], ['s', sessionStorage]]) if (M[t]) {
      clr.call(st); for (const [k, v] of Object.entries(M[t])) set.call(st, k, v);
    }
  } catch (e) {}
  const snap = st => { const o = {}; for (let i = 0; i < st.length; i++) { const k = st.key(i); o[k] = st.getItem(k) } return o };
  P.setItem = function (k, v) { set.call(this, k, v); const t = which(this), o = snap(this); write(M => { M[t] = o }) };
  P.removeItem = function (k) { del.call(this, k); const t = which(this), o = snap(this); write(M => { M[t] = o }) };
  P.clear = function () { clr.call(this); const t = which(this); write(M => { M[t] = {} }) };
};
if (!pw.chromium.__keep) {
  const launch = pw.chromium.launch.bind(pw.chromium);
  pw.chromium.launch = async (...a) => {
    const b = await launch(...a);
    const newContext = b.newContext.bind(b), newPage = b.newPage.bind(b);
    b.newContext = async (...x) => { const c = await newContext(...x); await c.addInitScript(KEEP); return c; };
    b.newPage = async (...x) => { const p = await newPage(...x); await p.addInitScript(KEEP); return p; };
    return b;
  };
  pw.chromium.__keep = true;
}
