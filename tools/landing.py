# 主題介紹頁：給搜尋引擎與第一次來的人看的靜態頁（中文四頁＋英文、越南文各一頁）
# 由 tools/build.py 呼叫；改內容就改下面的 PAGES，再跑 build.py。
import io, os, json, html as H

BASE = 'https://chuanchishi-cmyk.github.io/daily-practice/'
GC = '''<script>if(location.hostname.endsWith('.github.io')){window.goatcounter={path:function(){return location.pathname}};var gcS=document.createElement('script');gcS.async=true;gcS.src='https://gc.zgo.at/count.js';gcS.setAttribute('data-goatcounter','https://lientien.goatcounter.com/count');document.head.appendChild(gcS)}</script>'''

CSS = '''
:root{--bg:#f6f3ee;--surface:#fffdfa;--sunk:#f0ece5;--ink:#3b3631;--muted:#7d746b;--line:#e6e0d6;--accent:#b8643f;--sage:#4f7a64}
@media (prefers-color-scheme:dark){:root{--bg:#1c1a17;--surface:#26231f;--sunk:#211e1b;--ink:#eee7dc;--muted:#a89d90;--line:#3a352f;--accent:#d98a62;--sage:#86b09a}}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.75 -apple-system,"PingFang TC","Noto Sans TC",system-ui,"Microsoft JhengHei","Segoe UI",sans-serif}
a{color:var(--sage)}
.wrap{max-width:980px;margin:0 auto;padding:20px 18px 56px}
nav.top{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;font-size:14px}
nav.top .brand{display:flex;align-items:center;gap:8px;color:var(--ink);text-decoration:none;font-weight:700}
nav.top .brand img{width:30px;height:30px;border-radius:8px}
nav.top .links{display:flex;gap:14px;flex-wrap:wrap}
nav.top .links a{color:var(--muted);text-decoration:none}
nav.top .links a[aria-current]{color:var(--ink);font-weight:600}
.hero{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:32px;align-items:center;padding:36px 0 12px}
.hero h1{font-family:"Noto Serif TC","Songti TC","Noto Serif",Georgia,serif;font-size:clamp(30px,5vw,46px);line-height:1.15;margin:0 0 14px}
.hero .lead{font-size:17px;margin:0 0 20px}
.cta{display:inline-flex;align-items:center;gap:8px;background:var(--accent);color:#fff;text-decoration:none;font-weight:700;padding:12px 26px;border-radius:999px;min-height:46px}
.note{color:var(--muted);font-size:14px;margin:10px 0 0}
.shot{justify-self:center;width:min(100%,340px);border-radius:22px;border:1px solid var(--line);box-shadow:0 18px 40px rgba(80,55,30,.14);background:var(--surface)}
section{background:var(--surface);border:1px solid var(--line);border-radius:18px;padding:22px 24px;margin-top:18px}
h2{font-size:21px;margin:0 0 12px}
h3{font-size:16px;margin:0 0 4px}
.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.grid div{background:var(--sunk);border-radius:14px;padding:14px 16px}
.grid p{margin:0;color:var(--muted);font-size:15px}
.duo{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,260px);gap:24px;align-items:center}
.duo img{width:100%;border-radius:16px;border:1px solid var(--line)}
ol.steps{margin:0;padding-left:22px}ol.steps li{margin:6px 0}
details{border-top:1px solid var(--line);padding:10px 0}details:first-of-type{border-top:0}
summary{cursor:pointer;font-weight:600}
details p{margin:8px 0 0;color:var(--muted)}
.more{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px}
.more a{display:block;background:var(--sunk);border-radius:14px;padding:12px 14px;text-decoration:none;color:var(--ink)}
.more a span{display:block;color:var(--muted);font-size:14px}
footer{text-align:center;color:var(--muted);font-size:13px;margin-top:30px}
@media (max-width:760px){.hero{grid-template-columns:1fr;gap:20px;padding-top:24px}.shot{width:min(78%,320px)}.grid{grid-template-columns:1fr}.duo{grid-template-columns:1fr}.duo img{max-width:300px;justify-self:center}}
'''

ZH_NAV = [('pomodoro.html', '番茄鐘'), ('study-planner.html', '讀書計畫'), ('habit-tracker.html', '習慣追蹤'), ('meditation-timer.html', '靜心計時'), ('guide.html', '使用說明')]

PAGES = [
 dict(file='pomodoro.html', lang='zh-Hant', nav=ZH_NAV,
  title='免費番茄鐘・讀書計時器｜Inkday 日課',
  desc='Inkday 日課是免費的線上番茄鐘與讀書計時器：25 分鐘專注、5 分鐘休息，可改成 20＋5、白噪音、螢幕關掉也會響，還會記下每天專注了多久。免下載、免註冊。',
  h1='免費番茄鐘，<br>專注一次比一次久', lead='打開就能計時。專注 25 分鐘、休息 5 分鐘，每四輪休息久一點；時間到會輕輕提醒，並記下今天專注了多久、花在哪一科。',
  cta=('./', '免費開始專注'), note='免下載、免註冊，手機和電腦都能用；加到手機主畫面就像一般 App。',
  shot=('img/pomodoro.webp', 'Inkday 日課的番茄鐘畫面：倒數 25 分鐘與記錄標籤'),
  feats=[('可以調整的長度', '25＋5、20＋5，或自己設定專注、短休、長休與幾輪長休一次。'), ('白噪音與提示音', '夏夜蟲鳴、鳥鳴流水、潮汐；螢幕關掉也照樣響鈴。'), ('自動記錄', '每一顆番茄記到科目或計畫，月曆和統計看得到累積。'),
         ('專注分兩段', '大量閱讀時，前半只讀、後半集中查資料，中間輕響一聲。'), ('暫停也記得', '寫一句做到哪裡，下次開始同一科時會提醒你上次停在哪。'), ('iPhone 一鍵開始', '用捷徑放在主畫面或小工具，一按就開始計時。')],
  duo=('番茄鐘怎麼用？', ['選一件要做的事，按下「開始」。', '專注到響鈴，中途想到的雜事記在「隨手記」，不打斷自己。', '休息時起來喝水、看遠方，不滑手機。', '四輪之後休息久一點，再開始下一組。'], ('img/today-top3.webp', '今天最重要的三件事')),
  faq=[('番茄鐘要收費嗎？', '完全免費，不用註冊，也沒有廣告。'), ('手機鎖定畫面還會響嗎？', '會。建議先把網頁加到手機主畫面再使用，並把音量打開。'), ('資料會存在哪裡？', '只存在你的瀏覽器裡；想在手機和電腦同步，可以連到你自己的 Google 雲端硬碟。')],
  more=['study-planner.html', 'habit-tracker.html', 'meditation-timer.html']),
 dict(file='study-planner.html', lang='zh-Hant', nav=ZH_NAV,
  title='讀書計畫表與考試倒數｜Inkday 日課',
  desc='用 Inkday 日課排讀書計畫：考試、申請截止的倒數天數，依離考試的時間給練習重點；把大目標拆成每天的小步驟，月曆與統計看見每天讀了多少。免費、免註冊。',
  h1='讀書計畫與考試倒數，<br>每天知道下一步', lead='設定考試或截止日，日課會倒數，並依離考試多遠，提醒這段時間該把力氣放在哪裡。大目標拆成小步驟，每天做最小的一步就好。',
  cta=('./#exam', '設定我的考試'), note='考試、比賽、演出、發表都適用；多個目標也能一起倒數。',
  shot=('img/exam.webp', 'Inkday 日課的考試倒數與準備階段'),
  feats=[('多個目標一起倒數', '托福、申請截止、期末考，最近的排在最前面。'), ('依階段給重點', '離考試越近，提醒從打底、解決問題到模擬考與調整作息。'), ('計畫地圖', '把論文或長期計畫拆成階段與小步驟，今天只做下一步。'),
         ('測驗計時', '單科練習、限時小考、整場模擬考的分段計時。'), ('錯題與複習', '記下錯題與原因，依間隔提醒複習。'), ('看見累積', '月曆和統計顯示每天、每週讀了多少，哪一科花最多時間。')],
  duo=('怎麼開始排計畫？', ['在「目標準備」寫下考試名稱與日期。', '在「計畫地圖」把要準備的內容拆成幾個階段。', '每天早上在「今日」寫下最重要的三件事。', '用番茄鐘專注，晚上看看今天推進了多少。'], ('img/calendar.webp', '月曆上每天的專注量')),
  faq=[('可以同時準備好幾個考試嗎？', '可以，每個目標都會各自倒數，今日頁會顯示最近的幾個。'), ('不是考試也能用嗎？', '可以，比賽、演出、發表、申請截止都能設定，用語會跟著情境換。'), ('需要下載 App 嗎？', '不用，打開網頁就能用，也可以加到手機主畫面。'), ('還有其他版本嗎？', '還有 claude.ai 版：多了雁書（Claude 讀信回信）、靜心問答與 AI 建議，但需要登入 claude.ai。兩個版本的資料不互通，可以用備份檔搬移。')],
  more=['pomodoro.html', 'habit-tracker.html', 'meditation-timer.html']),
 dict(file='habit-tracker.html', lang='zh-Hant', nav=ZH_NAV,
  title='習慣追蹤與每日三件事｜Inkday 日課',
  desc='Inkday 日課的習慣追蹤：每天寫下最重要的三件事、連續天數休一天不算中斷、作息與睡眠紀錄、一天結束前的三分鐘收尾。用小步驟養成讀書與生活的好習慣，免費、免註冊。',
  h1='每天三件事，<br>習慣慢慢長出來', lead='早上寫下今天最重要的三件事，晚上花三分鐘收尾：清空雜事、寫下明天的第一步。連續天數休一天不算中斷，累了就做兩分鐘的最小版本。',
  cta=('./#today', '寫下今天的三件事'), note='依《原子習慣》的做法設計：讓好習慣容易開始、看得見進度。',
  shot=('img/today-top3.webp', 'Inkday 日課的今天最重要的三件事'),
  feats=[('今天與明天的三件事', '睡前先排好明天，早上一打開就能開始。'), ('今日收尾', '收工前三分鐘：隨手記清空、明天第一步、關視窗、收桌面。'), ('連續天數不苛刻', '休一天不算中斷，隔幾天就從兩分鐘重新開始。'),
         ('作息觀測', '記下昨晚幾點睡、睡得如何，每週給你一份作息報告。'), ('覺察日記', '記下心情與晚上的回顧，看見自己的節奏。'), ('每日小語', '依你最近的狀況，給一兩句安靜的提醒。')],
  duo=('一天怎麼用？', ['早上：寫下三件事，選一件先做。', '白天：用番茄鐘專注，雜事記在隨手記。', '收工前：三分鐘收尾，寫下明天的第一步。', '睡前一小時：收工提醒，手機放遠一點。'], ('img/calendar.webp', '月曆上的累積')),
  faq=[('漏了一天，連續天數會歸零嗎？', '不會。休一天不算中斷，日課會提醒你隔天接回來。'), ('可以自訂要追蹤的習慣嗎？', '可以，在「新增頁面」用每日打卡、計數器、紀錄表組合自己的習慣頁。'), ('要不要登入？', '不用，資料存在你的瀏覽器；也可以同步到自己的 Google 雲端硬碟。')],
  more=['pomodoro.html', 'study-planner.html', 'meditation-timer.html']),
 dict(file='meditation-timer.html', lang='zh-Hant', nav=ZH_NAV,
  title='靜心計時器・線上冥想計時｜Inkday 日課',
  desc='Inkday 日課的靜心計時器：3、5、10、15 分鐘或自訂，三聲木魚開始、拍板與引磬結束，選感受呼吸、數息、身體掃描等方法，結束後給溫和的回饋並記下每次練習。免費、免註冊。',
  h1='靜心計時，<br>讓頭腦真的休息', lead='選好時間就開始。三聲木魚開始，結束前兩聲拍板、一聲引磬，像有人陪你下坐；可以選感受呼吸、數息、身體掃描或行走。',
  cta=('./#mind', '開始靜心'), note='讀書、工作的空檔靜坐三分鐘，下一段專注更好進入狀態。',
  shot=('img/meditation.webp', 'Inkday 日課的靜心計時器'),
  feats=[('多種長度', '3、5、10、15、30 分鐘、1 小時，也能自訂。'), ('真實的提示音', '木魚、拍板、引磬，結束提醒溫和不嚇人。'), ('練習方法', '感受呼吸、數息、身體掃描、行走等，附簡短說明。'),
         ('練習後的回饋', '寫下剛才的狀態，日課依方法與狀況給一段溫和的回饋。'), ('看見持續', '連續天數、本週與本月的練習時間。'), ('番茄鐘的好搭檔', '長休時可以直接靜心三分鐘。')],
  duo=('第一次靜心', ['找一個舒服的姿勢，坐直但不用力。', '選 3 或 5 分鐘，方法選「感受呼吸」。', '心跑掉了，再回到呼吸就好，不用責怪自己。', '聽到引磬，慢慢睜開眼睛，記下一句感受。'], ('img/pomodoro.webp', '番茄鐘')),
  faq=[('完全沒有靜坐經驗也可以嗎？', '可以，從 3 分鐘開始，每種方法都有簡短的說明。'), ('螢幕關掉還會響嗎？', '會。加到手機主畫面後，鎖定畫面也會照時間響。'), ('和宗教有關嗎？', '沒有。這是專注與放鬆的練習，任何人都能用。'), ('網站版和 claude.ai 版有什麼不同？', '兩個版本的靜心計時一樣；claude.ai 版的回饋由 Claude 依禪修資料庫（妙境長老、智者大師、聖嚴法師等老師的教導）回覆，也能直接問禪修問題。網站版免登入、能加到手機主畫面。')],
  more=['pomodoro.html', 'habit-tracker.html', 'study-planner.html']),
 dict(file='en.html', lang='en', nav=[('en.html', 'Overview'), ('./', 'Open the app')],
  title='Inkday — free Pomodoro timer, study planner and habit tracker',
  desc='Inkday is a free Pomodoro timer, study planner and habit tracker that runs in your browser: focus timer with white noise, exam countdowns, three things a day, sleep log and a meditation timer. No sign-up, no ads; your data stays on your device.',
  h1='Focus a little,<br>every day', lead='A quiet desk for studying and work: a Pomodoro timer that logs your sessions, countdowns to exams and deadlines, three most important things a day, a short wrap-up at the end of the day, and a meditation timer.',
  cta=('./', 'Start for free'), note='Works on phones and computers. Add it to your home screen and it behaves like an app. Switch the language to English in Settings.',
  shot=('img/en-pomodoro.webp', 'Inkday Pomodoro timer in English'),
  feats=[('Pomodoro timer', '25+5 or 20+5, long breaks, white noise, and it rings even with the screen off.'), ('Study planner', 'Countdowns to several exams or deadlines, with tips for each stage.'), ('Three things a day', 'Plan tonight, start tomorrow; a three-minute wrap-up before you stop.'),
         ('Habit-friendly streaks', 'A one-day rest doesn’t break your streak.'), ('Sleep and rhythm', 'Log last night’s sleep and get a weekly report.'), ('Meditation timer', 'Wooden fish to start, clappers and a bell to end.')],
  duo=('How it works', ['Write down today’s three most important things.', 'Start a Pomodoro and park stray thoughts in quick notes.', 'Take real breaks: water, a stretch, look far away.', 'Wrap up in three minutes and write tomorrow’s first step.'], ('img/en-pomodoro.webp', 'Pomodoro timer')),
  faq=[('Is it free?', 'Yes. No sign-up and no ads.'), ('Where is my data stored?', 'Only in your browser. You can optionally sync through your own Google Drive.'), ('What languages are available?', 'Traditional Chinese, English and Vietnamese.'), ('Is there another version?', 'There is also a claude.ai version (Chinese interface) with Claude-written letter replies, meditation Q&A and AI suggestions; it requires a claude.ai account. The two versions don’t share data, but you can move it with a backup file.')],
  more=[]),
 dict(file='vi.html', lang='vi', nav=[('vi.html', 'Giới thiệu'), ('./', 'Mở ứng dụng')],
  title='Inkday — Pomodoro miễn phí, kế hoạch học tập và theo dõi thói quen',
  desc='Inkday là đồng hồ Pomodoro, kế hoạch học tập và theo dõi thói quen miễn phí, chạy ngay trên trình duyệt: hẹn giờ tập trung có tiếng ồn trắng, đếm ngược kỳ thi, ba việc mỗi ngày, ghi giấc ngủ và hẹn giờ thiền. Không cần đăng ký, không quảng cáo.',
  h1='Mỗi ngày<br>tập trung một chút', lead='Một góc làm việc yên tĩnh cho việc học và công việc: Pomodoro tự ghi lại thời gian, đếm ngược kỳ thi và hạn nộp, ba việc quan trọng mỗi ngày, ba phút khép lại cuối ngày và hẹn giờ thiền.',
  cta=('./', 'Bắt đầu miễn phí'), note='Dùng được trên điện thoại và máy tính; thêm vào màn hình chính là dùng như ứng dụng. Đổi sang tiếng Việt trong phần Cài đặt.',
  shot=('img/vi-pomodoro.webp', 'Đồng hồ Pomodoro của Inkday bằng tiếng Việt'),
  feats=[('Pomodoro', '25+5 hoặc 20+5, nghỉ dài, tiếng ồn trắng, tắt màn hình vẫn reo.'), ('Kế hoạch học tập', 'Đếm ngược nhiều kỳ thi, gợi ý trọng tâm theo từng giai đoạn.'), ('Ba việc mỗi ngày', 'Tối lên kế hoạch, sáng bắt đầu; ba phút khép lại trước khi nghỉ.'),
         ('Chuỗi ngày dễ chịu', 'Nghỉ một ngày không làm đứt chuỗi.'), ('Giấc ngủ và nhịp sống', 'Ghi giấc ngủ đêm qua, nhận báo cáo hằng tuần.'), ('Hẹn giờ thiền', 'Mõ gỗ bắt đầu, phách và khánh kết thúc.')],
  duo=('Cách dùng', ['Viết ba việc quan trọng nhất hôm nay.', 'Bắt đầu một Pomodoro, ý nghĩ lạc đề ghi vào ghi nhanh.', 'Nghỉ thật sự: uống nước, vươn vai, nhìn ra xa.', 'Ba phút khép lại, viết bước đầu tiên của ngày mai.'], ('img/vi-pomodoro.webp', 'Pomodoro')),
  faq=[('Có miễn phí không?', 'Có. Không cần đăng ký, không quảng cáo.'), ('Dữ liệu lưu ở đâu?', 'Chỉ trong trình duyệt của bạn; có thể đồng bộ qua Google Drive của riêng bạn.'), ('Có những ngôn ngữ nào?', 'Tiếng Trung phồn thể, tiếng Anh và tiếng Việt.'), ('Có phiên bản khác không?', 'Còn có bản claude.ai (giao diện tiếng Trung) với thư hồi âm do Claude viết, hỏi đáp về thiền và gợi ý AI; cần tài khoản claude.ai. Hai bản không liên thông dữ liệu, nhưng có thể chuyển bằng tệp sao lưu.')],
  more=[]),
]

L10N = {'zh-Hant': dict(feat='能做什麼', faq='常見問題', more='其他功能', foot='免費・免註冊・資料只存在你的瀏覽器', privacy='隱私權政策', other='English・Tiếng Việt', otherh='en.html'),
        'en': dict(feat='What you can do', faq='FAQ', more='More', foot='Free · no sign-up · your data stays in your browser', privacy='Privacy (Chinese)', other='中文・Tiếng Việt', otherh='pomodoro.html'),
        'vi': dict(feat='Bạn có thể làm gì', faq='Câu hỏi thường gặp', more='Thêm', foot='Miễn phí · không cần đăng ký · dữ liệu chỉ ở trong trình duyệt', privacy='Chính sách riêng tư (tiếng Trung)', other='中文・English', otherh='pomodoro.html')}
TITLES = {p['file']: (p['title'].split('｜')[0], p['desc'][:42] + '…') for p in PAGES}
ALT = '<link rel="alternate" hreflang="zh-Hant" href="' + BASE + '">\n<link rel="alternate" hreflang="en" href="' + BASE + 'en.html">\n<link rel="alternate" hreflang="vi" href="' + BASE + 'vi.html">\n<link rel="alternate" hreflang="x-default" href="' + BASE + '">'

def page(p, ver):
    e = H.escape; t = L10N[p['lang']]; url = BASE + p['file']
    ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": p['title'], "url": url, "description": p['desc'], "inLanguage": p['lang'],
           "isPartOf": {"@type": "WebSite", "name": "Inkday 日課", "url": BASE},
           "about": {"@type": "WebApplication", "name": "Inkday 日課", "url": BASE, "applicationCategory": "ProductivityApplication", "operatingSystem": "Web", "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "TWD"}}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p['faq']]}]
    nav = ''.join(f'<a href="{h}"{" aria-current=\"page\"" if h == p["file"] else ""}>{e(n)}</a>' for h, n in p['nav'])
    feats = ''.join(f'<div><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in p['feats'])
    dt, steps, (di, da) = p['duo']
    faq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in p['faq'])
    more = ''.join(f'<a href="{f}">{e(TITLES[f][0])}<span>{e(TITLES[f][1])}</span></a>' for f in p['more'])
    cta_h, cta_t = p['cta']; shot, shot_alt = p['shot']
    return f'''<!doctype html>
<html lang="{p['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(p['title'])}</title>
<meta name="description" content="{e(p['desc'])}">
<link rel="canonical" href="{url}">
{ALT if p['lang'] != 'zh-Hant' or p['file'] == 'pomodoro.html' else ''}
<meta property="og:title" content="{e(p['title'])}">
<meta property="og:description" content="{e(p['desc'])}">
<meta property="og:image" content="{BASE}icon-512.png">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#f6f3ee">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace('<', '\\u003c')}</script>
<style>{CSS}</style>
{GC}
</head>
<body>
<div class="wrap">
<nav class="top"><a class="brand" href="./"><img src="icon-192.png" alt="" width="30" height="30">Inkday 日課</a><span class="links">{nav}</span></nav>
<div class="hero">
  <div><h1>{p['h1']}</h1><p class="lead">{e(p['lead'])}</p><a class="cta" href="{cta_h}">{e(cta_t)} →</a><p class="note">{e(p['note'])}</p></div>
  <img class="shot" src="{shot}" alt="{e(shot_alt)}" width="360" height="700" loading="eager">
</div>
<section><h2>{t['feat']}</h2><div class="grid">{feats}</div></section>
<section class="duo"><div><h2>{e(dt)}</h2><ol class="steps">{''.join(f'<li>{e(s)}</li>' for s in steps)}</ol><p style="margin:16px 0 0"><a class="cta" href="{cta_h}">{e(cta_t)} →</a></p></div><img src="{di}" alt="{e(da)}" loading="lazy" width="300" height="400"></section>
<section><h2>{t['faq']}</h2>{faq}</section>
{f'<section><h2>{t["more"]}</h2><div class="more">{more}</div></section>' if more else ''}
<footer>Inkday 日課・{t['foot']}<br><a href="guide.html">{'使用說明' if p['lang'] == 'zh-Hant' else 'Guide (Chinese)'}</a>・<a href="privacy.html">{t['privacy']}</a>・<a href="{t['otherh']}">{t['other']}</a>・<span>{e(ver)}</span></footer>
</div>
</body>
</html>
'''

def build(root, ver):
    for p in PAGES:
        io.open(os.path.join(root, p['file']), 'w', encoding='utf8').write(page(p, ver))
    return [p['file'] for p in PAGES]
