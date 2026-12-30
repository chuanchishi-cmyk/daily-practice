// 分享預覽圖（og:image，1200×630）：首頁與各介紹頁各一張。左邊品牌與標題，右邊該頁的手機截圖。
// 用法：先跑 node tools/landing_shots.js（截圖），再跑 node tools/landing_og.js；輸出 img/og-*.jpg
const {chromium} = require('playwright');
const fs = require('fs'), path = require('path'), {execFileSync} = require('child_process');
const ROOT = path.join(__dirname, '..'), TMP = fs.mkdtempSync(require('os').tmpdir() + '/og-');

const CARDS = [
  {f: 'home', h: 'Inkday 日課', s: '番茄鐘・讀書計畫・習慣追蹤<br>日常覺察與禪修計時', img: 'inkday-pomodoro-timer', foot: '免費・免註冊・手機和電腦都能用'},
  {f: 'pomodoro', h: '免費番茄鐘，<br>專注一次比一次久', s: '25 分鐘專注、5 分鐘休息，自動記錄每天專注了多久', img: 'inkday-pomodoro-timer', foot: '免費・免註冊・鎖定畫面也會響'},
  {f: 'study-planner', h: '讀書計畫與考試倒數，<br>每天知道下一步', s: '備考計畫、考前衝刺，依離考試多遠提醒重點', img: 'inkday-study-planner-exam-countdown', foot: '考試・比賽・演出・申請截止'},
  {f: 'habit-tracker', h: '每天三件事，<br>習慣慢慢長出來', s: '今天最重要的三件事、三分鐘收尾、日常覺察', img: 'inkday-three-things-habit-tracker', foot: '連續天數休一天不算中斷'},
  {f: 'meditation-timer', h: '靜心計時，<br>讓頭腦真的休息', s: '禪修計時：三聲木魚開始，拍板與引磬結束', img: 'inkday-meditation-timer', foot: '3 分鐘到 4 小時・練習後有溫和的回饋'},
  {f: 'seasons', h: '跟著節氣，<br>感受每一天', s: '隨二十四節氣變換的底色、節氣卡與古書插畫', img: 'inkday-solar-terms-autumn', foot: '帶一點禪意的生活美學'},
  {f: 'best-state', h: '認識自己，<br>找到你的最佳狀態', s: '精力曲線、驅動力測驗與兩週小實驗，做完日課會照你的節奏調整', img: 'inkday-best-state-energy', foot: '約 12 分鐘・自我探索，不是心理測驗'},
  {f: 'best-state-en', h: 'Know yourself,<br>find your best state', s: 'Energy curve, motivation test and two-week experiments; then Inkday adapts to you', img: 'inkday-best-state-energy-en', foot: 'About 12 minutes · self-exploration, not a test', lang: 'en'},
  {f: 'best-state-vi', h: 'Hiểu mình,<br>tìm trạng thái tốt nhất', s: 'Đường năng lượng, trắc nghiệm động lực, thử nghiệm hai tuần; rồi Inkday điều chỉnh theo bạn', img: 'inkday-best-state-energy-vi', foot: 'Khoảng 12 phút · tự khám phá, không phải trắc nghiệm', lang: 'vi'},
  {f: 'seasons-en', h: 'Follow the seasons,<br>notice every day', s: 'Colours, cards and old paintings that follow the 24 solar terms', img: 'inkday-solar-terms-autumn-en', foot: 'A quiet, Zen-inspired everyday aesthetic', lang: 'en'},
  {f: 'seasons-vi', h: 'Theo tiết khí,<br>cảm nhận từng ngày', s: 'Màu nền, thẻ và tranh cổ theo 24 tiết khí', img: 'inkday-solar-terms-autumn-vi', foot: 'Nét đẹp đời thường, thanh tịnh như thiền', lang: 'vi'},
  {f: 'en', h: 'Focus a little,<br>every day', s: 'Free Pomodoro timer, study planner and habit tracker', img: 'inkday-pomodoro-timer-en', foot: 'Free · no sign-up · works on phone and computer', lang: 'en'},
  {f: 'vi', h: 'Mỗi ngày<br>tập trung một chút', s: 'Pomodoro, kế hoạch học tập và theo dõi thói quen miễn phí', img: 'inkday-pomodoro-timer-vi', foot: 'Miễn phí · không cần đăng ký', lang: 'vi'},
];

const html = c => `<!doctype html><html lang="${c.lang || 'zh-Hant'}"><meta charset="utf-8"><style>
*{box-sizing:border-box;margin:0}
body{width:1200px;height:630px;overflow:hidden;background:#f6f3ee;color:#3b3631;font-family:"WenQuanYi Zen Hei","Noto Sans TC",sans-serif;position:relative}
body:before{content:"";position:absolute;inset:0;background:radial-gradient(circle at 78% 30%,rgba(232,190,128,.22),transparent 55%),radial-gradient(circle at 10% 100%,rgba(143,166,141,.16),transparent 50%)}
.l{position:absolute;left:84px;top:78px;width:620px}
.brand{display:flex;align-items:center;gap:16px;font-size:30px;font-weight:700;letter-spacing:.02em}
.brand img{width:64px;height:64px;border-radius:16px;box-shadow:0 4px 14px rgba(80,55,30,.18)}
h1{font-size:${c.lang ? 58 : 62}px;line-height:1.22;margin-top:56px;letter-spacing:.01em}
p{font-size:28px;line-height:1.5;color:#6b625a;margin-top:26px}
.foot{position:absolute;left:84px;bottom:62px;font-size:22px;color:#8a8178;letter-spacing:.04em}
.foot b{display:inline-block;width:42px;height:3px;background:#b8643f;vertical-align:middle;margin-right:14px;border-radius:2px}
.ph{position:absolute;right:92px;top:58px;width:316px;height:620px;border-radius:34px;overflow:hidden;border:1px solid #e2dbd0;box-shadow:0 26px 60px rgba(80,55,30,.22);background:#fffdfa}
.ph img{width:100%;display:block}
</style><body>
<div class="l"><div class="brand"><img src="file://${ROOT}/icon-192.png">Inkday 日課</div><h1>${c.h}</h1><p>${c.s}</p></div>
<div class="foot"><b></b>${c.foot}</div>
<div class="ph"><img src="file://${ROOT}/img/${c.img}.webp"></div>
</body></html>`;

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 1200, height: 630}, deviceScaleFactor: 1});
  for (const c of CARDS) {
    const f = path.join(TMP, c.f + '.html');
    fs.writeFileSync(f, html(c));
    await p.goto('file://' + f);
    await p.waitForTimeout(300);
    await p.screenshot({path: path.join(TMP, 'og-' + c.f + '.png')});
    console.log('og-' + c.f);
  }
  await b.close();
  execFileSync('python3', ['-I', '-c', `
import sys,glob,os
from PIL import Image
src,dst=sys.argv[1],sys.argv[2]
for f in glob.glob(os.path.join(src,'og-*.png')):
    Image.open(f).convert('RGB').save(os.path.join(dst,os.path.basename(f)[:-4]+'.jpg'),quality=88,optimize=True,progressive=True)
`, TMP, path.join(ROOT, 'img')]);
  fs.rmSync(TMP, {recursive: true});
})();
