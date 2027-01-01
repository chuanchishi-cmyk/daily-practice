// 使用說明的英文、越南文靜態版（guide-en.html、guide-vi.html）
// 用網站本身的翻譯引擎（i18n-en.js / i18n-vi.js）把 guide.html 翻好，存成靜態頁，讓搜尋引擎收錄、直接打開就是該語言。
// 由 tools/i18n/build-i18n.py 在產生 i18n 檔之後呼叫：node tools/guide_i18n.js en|vi
const {chromium} = require('playwright');
const fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '..'), L = process.argv[2];
const BASE = 'https://chuanchishi-cmyk.github.io/daily-practice/';
const T = {
  en: {
    title: 'Inkday guide | Add to your home screen, iPhone Shortcuts and features',
    desc: 'How to use Inkday: add it to your home screen in 30 seconds, start a pomodoro with one tap from an iPhone Shortcut, where your data is kept, and what each feature does. Free, no download, no sign-up.',
    og: 'Inkday · Guide', ogd: 'Free, no download or sign-up — add it to your home screen and use it like an app.',
    name: 'Inkday guide', seasons: 'Seasons and the 24 solar terms', best: 'My best state: energy curve and motivation', topics: 'More about Inkday', landing: 'Inkday: free pomodoro timer, study planner and habit tracker',
    other: '<a href="guide.html" lang="zh-Hant">中文說明</a>・<a href="guide-vi.html" lang="vi">Hướng dẫn tiếng Việt</a>'
  },
  vi: {
    title: 'Hướng dẫn Inkday | Thêm vào màn hình chính, Phím tắt iPhone và các tính năng',
    desc: 'Cách dùng Inkday: thêm vào màn hình chính trong 30 giây, bắt đầu Pomodoro một chạm bằng Phím tắt iPhone, dữ liệu được lưu ở đâu và từng tính năng làm gì. Miễn phí, không cần tải, không cần đăng ký.',
    og: 'Inkday · Hướng dẫn', ogd: 'Miễn phí, không cần tải hay đăng ký — thêm vào màn hình chính là dùng như ứng dụng.',
    name: 'Hướng dẫn Inkday', seasons: 'Bốn mùa và 24 tiết khí', best: 'Trạng thái tốt nhất: năng lượng và động lực', topics: 'Tìm hiểu thêm về Inkday', landing: 'Inkday: hẹn giờ Pomodoro, kế hoạch học tập và theo dõi thói quen miễn phí',
    other: '<a href="guide.html" lang="zh-Hant">中文說明</a>・<a href="guide-en.html" lang="en">Guide in English</a>'
  }
}[L];
if (!T) { console.error('usage: node tools/guide_i18n.js en|vi'); process.exit(2); }

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.addInitScript(l => { try { localStorage.setItem('sd-lang', JSON.stringify(l)) } catch (e) {} }, L);
  await p.route(/^https?:/, r => r.abort()); // 不連外（統計、字型）
  await p.goto('file://' + path.join(ROOT, 'guide.html'));
  await p.waitForTimeout(1200);
  const out = await p.evaluate(({L, T, BASE}) => {
    const d = document, u = BASE + 'guide-' + L + '.html';
    // 拿掉執行期翻譯：載入器與 i18n 檔（靜態頁已經翻好）
    d.querySelectorAll('script').forEach(s => { if (/sd-lang|i18n-/.test(s.textContent) || /i18n-|zgo/.test(s.src || '')) s.remove() });
    d.documentElement.lang = L;
    d.title = T.title;
    const m = (sel, v) => { const e = d.querySelector(sel); if (e) e.setAttribute('content', v) };
    m('meta[name=description]', T.desc); m('meta[property="og:title"]', T.og); m('meta[property="og:description"]', T.ogd); m('meta[property="og:url"]', u);
    d.querySelector('link[rel=canonical]').href = u;
    const ld = d.querySelector('script[type="application/ld+json"]');
    if (ld) { const j = JSON.parse(ld.textContent); j.name = T.name; j.url = u; j.description = T.desc; j.inLanguage = L; ld.textContent = JSON.stringify(j) }
    // 連到同語言的頁面
    d.querySelectorAll('a[href]').forEach(a => {
      const h = a.getAttribute('href');
      if (h === 'install.html' || h === 'iphone.html') a.setAttribute('href', h.replace('.html', '-' + L + '.html'));
      if (h === './' || h === 'index.html') a.setAttribute('href', './');
    });
    // 功能介紹：中文介紹頁換成同語言的介紹頁，並附上其他語言的使用說明
    const tp = d.querySelector('#topics');
    if (tp) tp.innerHTML = `\n  <h2>${T.topics}</h2>\n  <ul class="topics">\n    <li><a href="${L}.html"><span>${T.landing}</span></a></li>\n    <li><a href="best-state-${L}.html"><span>${T.best}</span></a></li>\n    <li><a href="seasons-${L}.html"><span>${T.seasons}</span></a></li>\n  </ul>\n  <p class="muted" style="margin:16px 0 0" data-nt>${T.other}</p>\n`;
    // 翻譯引擎逐段翻，粗體、連結前後的空格會黏在一起：補上
    const W = /[A-Za-z0-9À-ỹ)”’]/, Wst = /[A-Za-z0-9À-ỹ(“‘]/;
    d.querySelectorAll('body b, body strong, body a, body em, body span').forEach(e => {
      const pv = e.previousSibling, nx = e.nextSibling, tx = e.textContent;
      if (pv && pv.nodeType === 3 && W.test(pv.data.slice(-1)) && Wst.test(tx[0] || '')) pv.data += ' ';
      if (nx && nx.nodeType === 3 && W.test(tx.slice(-1)) && Wst.test(nx.data[0] || '')) nx.data = ' ' + nx.data;
      if (nx && nx.nodeType === 3 && W.test(tx.slice(-1)) && /^—/.test(nx.data)) nx.data = ' ' + nx.data;
      if (pv && pv.nodeType === 3 && /[.;:!?]$/.test(pv.data) && Wst.test(tx[0] || '')) pv.data += ' ';
    });
    // 中文標點殘留
    const w = d.createTreeWalker(d.body, NodeFilter.SHOW_TEXT); let n; const cjk = [];
    while ((n = w.nextNode())) {
      if (n.parentElement.closest('script,style')) continue;
      n.data = n.data.replace(/。/g, '.').replace(/，/g, ', ').replace(/：(?=\S)/g, ': ');
      if (/[\u4e00-\u9fff]/.test(n.data) && !n.parentElement.closest('[data-nt],[lang="zh-Hant"]')) cjk.push(n.data.trim().slice(0, 50));
    }
    d.querySelectorAll('.pane').forEach(x => x.removeAttribute('hidden'));
    return {html: '<!DOCTYPE html>\n' + d.documentElement.outerHTML + '\n', cjk};
  }, {L, T, BASE});
  await b.close();
  // 逐段翻譯造成的語序、重複
  out.html = out.html.replace(/Inkday Inkday/g, 'Inkday').replace('<b>của riêng bạn</b> Google Drive', '<b>Google Drive của riêng bạn</b>');
  if (out.cjk.length) { console.error('guide-' + L + '.html 還有沒翻的中文：\n' + out.cjk.join('\n')); process.exit(1); }
  fs.writeFileSync(path.join(ROOT, 'guide-' + L + '.html'), out.html);
  console.log('guide-' + L + '.html');
})();
