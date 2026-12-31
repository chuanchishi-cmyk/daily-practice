// 主題介紹頁的 App 截圖（img/*.webp）：同一套手機尺寸、2 倍解析度、同樣的示範資料，換版時重拍就一致。
// 用法：node tools/landing_shots.js   （先跑過 tools/build.py，會用 index.html；輸出 PNG 後用 Python/Pillow 轉 WebP）
const {chromium} = require('playwright');
const fs = require('fs'), path = require('path'), {execFileSync} = require('child_process');
const ROOT = path.join(__dirname, '..'), OUT = path.join(ROOT, 'img'), TMP = fs.mkdtempSync(require('os').tmpdir() + '/shots-');
const HTML = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');
const W = 390, H = 700; // 手機畫面（CSS px）；輸出 780×1400

// 示範資料：固定日期，讓畫面每次都一樣
const TODAY = '2026-12-22';
const QUIZ = JSON.parse(fs.readFileSync(path.join(ROOT, 'tools/tests/fixtures/quiz-v3.json'), 'utf8'));
function seed(lang, date, best) {
  const T = date || TODAY, days = {}, base = new Date(T + 'T12:00:00+08:00');
  const subs = ['T', 'B', 'P', 'T', 'B', 'M'];
  for (let i = 1; i <= 21; i++) {
    if ([9, 16].includes(i)) continue; // 有幾天休息，月曆才自然
    const d = new Date(base - i * 864e5), k = d.toISOString().slice(0, 10), n = 1 + ((i * 7) % 4);
    days[k] = {date: k, j: i <= 8 ? {practice: [{id: 'p' + i, t: k + 'T07:00:00+08:00', min: 10, method: '呼吸覺察', q: 3}]} : {}, counts: {}, sessions: Array.from({length: n}, (_, j) => ({t: k + 'T' + String(9 + j * 2).padStart(2, '0') + ':00:00+08:00', min: 25, sub: subs[(i + j) % subs.length]}))};
  }
  const t3 = lang === 'en' ? ['Finish chapter 3 and write notes', 'Speaking practice, 30 min', 'List people for reference letters']
    : lang === 'vi' ? ['Đọc xong chương 3 và ghi ý chính', 'Luyện nói 30 phút', 'Lập danh sách người viết thư giới thiệu']
    : ['讀完第三章並寫重點', '口說練習 30 分鐘', '整理推薦信名單'];
  days[T] = {date: T, counts: {}, sessions: [{t: T + 'T09:00:00+08:00', min: 25, sub: 'T'}], j: {top3: [{t: t3[0], done: true}, {t: t3[1]}, {t: t3[2]}]}};
  const exams = lang === 'zh' ? [{id: 'e1', name: '托福考試', date: '2027-01-29'}, {id: 'e2', name: '申請截止', date: '2027-03-28'}] : [{id: 'g1', name: '', date: ''}];
  const subjects = lang === 'en' ? [{id: 'T', name: 'Thesis', c: 4, unit: 'pages'}, {id: 'P', name: 'Project', c: 5, unit: ''}, {id: 'B', name: 'Reading', c: 10, unit: 'pages'}, {id: 'M', name: 'Meditation', c: 9, unit: 'min'}, {id: 'E', name: 'Exercise', c: 8, unit: 'min'}]
    : lang === 'vi' ? [{id: 'T', name: 'Luận văn', c: 4, unit: 'trang'}, {id: 'P', name: 'Dự án', c: 5, unit: ''}, {id: 'B', name: 'Đọc sách', c: 10, unit: 'trang'}, {id: 'M', name: 'Thiền', c: 9, unit: 'phút'}, {id: 'E', name: 'Vận động', c: 8, unit: 'phút'}] : null;
  const main = {hidden: [], optIn: {}, exams, exScene: 'exam'};
  if (best) {
    // 我的最佳狀態：完成的報告（測試用的示範結果）、進行中的兩週小實驗、近 12 天的睡眠與精力打卡
    main.slpExp = {k: 'wake', start: new Date(base - 5 * 864e5).toISOString().slice(0, 10)};
    for (let i = 0; i <= 12; i++) {
      const k = new Date(base - i * 864e5).toISOString().slice(0, 10), d = days[k] || (days[k] = {date: k, j: {}, counts: {}, sessions: []});
      d.slp = {bed: ['23:30', '23:10', '00:20', '23:40', '23:05', '23:50', '23:20'][i % 7], wake: ['07:30', '07:15', '08:00', '07:30', '07:10', '07:40', '07:20'][i % 7], q: [4, 4, 3, 4, 5, 3, 4][i % 7]};
      d.en = [{t: '09:30', e: 4}, {t: '14:30', e: 2}, {t: '17:30', e: 3}];
    }
  }
  if (subjects) main.subjects = subjects;
  return {meta: {main}, days, projects: {}, reviews: {}, quiz: best ? {r1: QUIZ} : {}, quotes: {}, pnotes: {}, pages: {}, mistakes: {}, mocks: {}};
}

// 每張圖：檔名、語言、路由、要對齊到畫面上方的區塊、拍之前要做的事
const SHOTS = [
  {f: 'inkday-three-things-habit-tracker', lang: 'zh', route: 'today', pick: 'top3'},
  {f: 'inkday-pomodoro-timer', lang: 'zh', route: 'today', pick: 'pomo', run: true},
  {f: 'inkday-study-planner-exam-countdown', lang: 'zh', route: 'exam', pick: 'top'},
  {f: 'inkday-meditation-timer', lang: 'zh', route: 'mind', pick: 'top'},
  {f: 'inkday-calendar-focus-log', lang: 'zh', route: 'calendar', pick: 'top'},
  {f: 'inkday-pomodoro-timer-en', lang: 'en', route: 'today', pick: 'pomo', run: true},
  {f: 'inkday-pomodoro-timer-vi', lang: 'vi', route: 'today', pick: 'pomo', run: true},
  {f: 'inkday-solar-terms-autumn', lang: 'zh', route: 'today', pick: 'top', date: '2026-09-23', season: true},
  {f: 'inkday-seasons-opening-screen', lang: 'zh', route: 'today', pick: 'top', date: '2026-09-23', season: true, splash: true},
  {f: 'inkday-solar-terms-autumn-en', lang: 'en', route: 'today', pick: 'top', date: '2026-09-23', season: true},
  {f: 'inkday-seasons-opening-screen-en', lang: 'en', route: 'today', pick: 'top', date: '2026-09-23', season: true, splash: true},
  {f: 'inkday-solar-terms-autumn-vi', lang: 'vi', route: 'today', pick: 'top', date: '2026-09-23', season: true},
  {f: 'inkday-seasons-opening-screen-vi', lang: 'vi', route: 'today', pick: 'top', date: '2026-09-23', season: true, splash: true},
  {f: 'inkday-best-state-energy', lang: 'zh', route: 'quiz', pick: {text: '精力曲線'}, best: true},
  {f: 'inkday-best-state-values', lang: 'zh', route: 'quiz', pick: {text: '價值輪廓'}, best: true},
  {f: 'inkday-best-state-energy-en', lang: 'en', route: 'quiz', pick: {text: 'energy curve'}, best: true},
  {f: 'inkday-best-state-values-en', lang: 'en', route: 'quiz', pick: {text: 'Values profile'}, best: true},
  {f: 'inkday-best-state-energy-vi', lang: 'vi', route: 'quiz', pick: {text: 'Đường năng lượng'}, best: true},
  {f: 'inkday-best-state-values-vi', lang: 'vi', route: 'quiz', pick: {text: 'Hồ sơ giá trị'}, best: true},
  {f: 'inkday-three-things-en', lang: 'en', route: 'today', pick: 'top3'},
  {f: 'inkday-three-things-vi', lang: 'vi', route: 'today', pick: 'top3'},
];

// 拍之前檢查畫面上看得到的文字：長串小數、NaN、undefined、[object …]；英越畫面不應出現中文
async function audit(p, s) {
  const r = await p.evaluate(lang => {
    const vis = [], H = innerHeight, w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n;
    while ((n = w.nextNode())) { const t = n.data.trim(); if (!t) continue; const el = n.parentElement; if (!el || el.closest('script,style,[hidden]')) continue;
      const b = el.getBoundingClientRect(); if (b.bottom < 0 || b.top > H || !b.width || getComputedStyle(el).visibility === 'hidden' || getComputedStyle(el).display === 'none') continue; vis.push(t) }
    const bad = [];
    vis.forEach(t => { if (/\d\.\d{4,}|\bNaN\b|\bundefined\b|\bnull\b|\[object /.test(t)) bad.push(t.slice(0, 60));
      if (lang !== 'zh' && /[\u4e00-\u9fff]/.test(t) && !/^(Inkday 日課|日課)$/.test(t)) bad.push('CJK: ' + t.slice(0, 40)) });
    return bad;
  }, s.lang);
  if (r.length) { AUDIT.push(s.f + ': ' + r.join(' | ')); }
}
const AUDIT = [];
(async () => {
  const b = await chromium.launch();
  for (const s of SHOTS) {
    const c = await b.newContext({viewport: {width: W, height: H}, deviceScaleFactor: 2, timezoneId: 'Asia/Taipei', locale: 'zh-TW', colorScheme: 'light'});
    await c.route('https://rike.test/**', r => {
      const u = new URL(r.request().url()), f = path.join(ROOT, decodeURIComponent(u.pathname).replace(/^\/+/, ''));
      if (/\.html$|\/$/.test(u.pathname)) return r.fulfill({contentType: 'text/html', body: HTML});
      if (fs.existsSync(f) && fs.statSync(f).isFile()) return r.fulfill({path: f});
      r.fulfill({status: 404, body: ''});
    });
    await c.route(/^https:\/\/(?!rike\.test)/, r => r.abort());
    await c.addInitScript(([data, lang, iso, season, splash]) => {
      if (!splash) sessionStorage.setItem('sd-splash-seen', '1');
      localStorage.setItem('sd-welcome', 'true');
      localStorage.setItem('sd-lang', JSON.stringify(lang));
      localStorage.setItem('sd-season', season ? '"on"' : '"off"'); // 一般介紹頁用中性底色；四季頁才開季節
      localStorage.setItem('studydesk-v1', JSON.stringify(data));
      const D = Date, off = new D(iso) - D.now();
      class FD extends D { constructor(...a) { if (a.length) super(...a); else super(D.now() + off) } static now() { return D.now() + off } }
      window.Date = FD;
    }, [seed(s.lang, s.date, s.best), s.lang, (s.date || TODAY) + 'T09:30:00+08:00', !!s.season, !!s.splash]);
    const p = await c.newPage();
    await p.goto('https://rike.test/index.html#' + s.route);
    await p.waitForTimeout(s.splash ? 2000 : 1500);
    if (s.splash) { const png = path.join(TMP, s.f + '.png'); await audit(p, s); await p.screenshot({path: png}); await c.close(); console.log(s.f); continue; }
    await p.addStyleTag({content: '.qnfab,.banner,.toast,.wn,.coach,.bknudge,.gcbar{display:none!important}#main{padding-bottom:900px!important}'});
    if (s.run) { await p.evaluate(() => { const x = [...document.querySelectorAll('button')].find(b => /開始|Start|Bắt đầu/.test(b.textContent) && b.closest('.card') && b.closest('.card').querySelector('.clock')); x && x.click() }); await p.waitForTimeout(2300); }
    const y = await p.evaluate(pick => {
      const cards = [...document.querySelectorAll('#main section.card, #main .card')];
      let el = null;
      if (pick === 'top3') el = cards.find(c => c.querySelector('.t3'));
      else if (pick && pick.text) { const h = [...document.querySelectorAll('#main h2, #main h3')].find(x => x.textContent.includes(pick.text)); el = h && (h.closest('section, .card') || h); }
      else if (pick === 'pomo') el = cards.find(c => c.querySelector('.clock'));
      if (!el) return 0;
      const bar = [...document.querySelectorAll('nav,header')].filter(n => getComputedStyle(n).position.match(/sticky|fixed/)).reduce((m, n) => Math.max(m, n.getBoundingClientRect().bottom), 0);
      const r = el.getBoundingClientRect(), top = r.top + scrollY;
      if (pick !== 'top3') return top - bar - 10 + (pick && pick.dy || 0);
      // 卡片底部留 16px 完整露出；上緣往上找最近的元素邊界，避免切過按鈕或標籤
      let y0 = r.bottom + scrollY + 16 - innerHeight;
      const els = [...document.querySelectorAll('#main section, #main .card, #main h2, #main h3, #main label, #main p, #main hr, #main .row, #main button, #main input, #main .chip')]
        .map(n => { const q = n.getBoundingClientRect(); return {t: q.top + scrollY, b: q.bottom + scrollY} });
      const edge = els.map(o => o.t).filter(t => t <= y0 + bar + 2).sort((a, b) => b - a)[0];
      if (edge == null) return y0;
      // 上方最靠近的元素底部；留白只用兩者之間真正的空隙，不讓上一排的邊露出來
      const above = Math.max(-1e9, ...els.filter(o => o.b <= edge + 1 && o.t < edge - 1).map(o => o.b));
      const gap = Math.max(0, Math.min(10, edge - above - 3));
      return Math.min(y0, edge - bar - gap);
    }, s.pick);
    await p.evaluate(y => scrollTo(0, y), y);
    await p.waitForTimeout(300);
    const png = path.join(TMP, s.f + '.png');
    await audit(p, s);
    await p.screenshot({path: png});
    await c.close();
    console.log(s.f);
  }
  await b.close();
  console.log(AUDIT.length ? '畫面檢查發現問題：\n' + AUDIT.join('\n') : '畫面檢查：沒有發現小數、NaN、undefined 或殘留中文');
  // PNG → WebP（品質 88；轉檔用 Pillow）
  execFileSync('python3', ['-I', '-c', `
import sys,glob,os
from PIL import Image
src,dst=sys.argv[1],sys.argv[2]
for f in glob.glob(os.path.join(src,'*.png')):
    Image.open(f).convert('RGB').save(os.path.join(dst,os.path.basename(f)[:-4]+'.webp'),quality=88,method=6)
`, TMP, OUT]);
  fs.rmSync(TMP, {recursive: true});
})();
