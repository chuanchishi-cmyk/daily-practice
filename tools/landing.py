# 主題介紹頁：給搜尋引擎與第一次來的人看的靜態頁（中文四頁＋英文、越南文各一頁）
# 由 tools/build.py 呼叫；改內容就改下面的 PAGES，再跑 build.py。
import io, os, json, html as H

BASE = 'https://chuanchishi-cmyk.github.io/daily-practice/'
GC = '''<script>if(location.hostname.endsWith('.github.io')){window.goatcounter={path:function(){return location.pathname}};var gcS=document.createElement('script');gcS.async=true;gcS.src='https://gc.zgo.at/count.js';gcS.setAttribute('data-goatcounter','https://lientien.goatcounter.com/count');document.head.appendChild(gcS)}</script>'''

CSS = '''
/* 新宋式：宣紙底、墨色字、赭石與天青兩種點色；標題用宋體（Noto Serif TC），內文用黑體好讀；
   不用框與色塊，靠留白與細線分段。手機版留白更多，一欄由上往下讀。 */
:root{--bg:#f5f1ea;--surface:#fbf8f2;--sunk:#efe9df;--ink:#2f2a25;--muted:#776d63;--line:#e2dacd;--accent:#a65b3a;--accent2:#8f4c2f;--sage:#4f7568;
--serif:"Noto Serif TC","Songti TC","Source Han Serif TC","Noto Serif CJK TC","PMingLiU",serif;
--sans:-apple-system,"PingFang TC","Noto Sans TC",system-ui,"Microsoft JhengHei","Segoe UI",sans-serif}
:lang(en),:lang(vi){--serif:"Noto Serif","Iowan Old Style","Palatino Linotype",Georgia,serif}
@media (prefers-color-scheme:dark){:root{--bg:#1b1916;--surface:#221f1b;--sunk:#26221e;--ink:#ece4d8;--muted:#a3978a;--line:#39332c;--accent:#cf8a62;--accent2:#e09d76;--sage:#8fb3a3}}
*{box-sizing:border-box;min-width:0}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:16.5px/1.9 var(--sans);letter-spacing:.01em}
a{color:var(--sage);text-underline-offset:3px;text-decoration-thickness:1px}
.wrap{max-width:960px;margin:0 auto;padding:22px 28px 80px}
nav.top{display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap;font-size:14.5px;padding-bottom:16px;border-bottom:1px solid var(--line)}
nav.top .brand{display:flex;align-items:center;gap:10px;color:var(--ink);text-decoration:none;font-family:var(--serif);font-weight:600;letter-spacing:.06em}
nav.top .brand img{width:28px;height:28px;border-radius:7px}
nav.top .links{display:flex;gap:4px 20px;flex-wrap:wrap}
nav.top .links a{color:var(--muted);text-decoration:none;padding:3px 0;border-bottom:1px solid transparent}
nav.top .links a:hover{color:var(--ink)}
nav.top .links a[aria-current]{color:var(--ink);border-bottom-color:var(--accent)}
.hero{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:56px;align-items:center;padding:72px 0 16px}
.hero h1{font-family:var(--serif);font-weight:600;font-size:clamp(30px,3.9vw,42px);line-height:1.38;letter-spacing:.05em;margin:0 0 24px;text-wrap:balance}
/* 標題每一句整句換行，不會只剩一兩個字掉到下一行 */
.hero h1 .ln{display:inline-block}
.hero .lead{font-size:17.5px;line-height:1.95;margin:0 0 32px;max-width:30em}
:lang(en) .hero h1,:lang(vi) .hero h1{letter-spacing:0;line-height:1.2}
.cta{display:inline-flex;align-items:center;gap:10px;background:var(--accent);color:#fffaf4;text-decoration:none;font-weight:600;letter-spacing:.08em;padding:12px 30px;border-radius:6px;min-height:48px;transition:background .2s}
.cta:hover{background:var(--accent2)}
:lang(en) .cta,:lang(vi) .cta{letter-spacing:.01em}
.note{color:var(--muted);font-size:14px;line-height:1.85;margin:16px 0 0;max-width:32em}
.muted{color:var(--muted)}
.shot{justify-self:center;width:min(100%,320px);height:auto;aspect-ratio:390/700;object-fit:cover;object-position:top;border-radius:26px;border:1px solid var(--line);box-shadow:0 30px 50px -28px rgba(70,48,28,.35);background:var(--surface)}
section{padding:72px 0 0;margin:0}
h2{position:relative;font-family:var(--serif);font-weight:600;font-size:25px;line-height:1.45;letter-spacing:.08em;margin:0 0 26px;padding-top:20px}
h2::before{content:"";position:absolute;top:0;left:0;width:28px;height:2px;background:var(--accent)}
:lang(en) h2,:lang(vi) h2{letter-spacing:.005em}
h3{font-family:var(--serif);font-weight:600;font-size:17.5px;line-height:1.5;letter-spacing:.04em;margin:0 0 6px}
:lang(en) h3,:lang(vi) h3{letter-spacing:0}
.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0 40px}
.grid div{border-top:1px solid var(--line);padding:20px 0 26px}
.grid p{margin:0;color:var(--muted);font-size:15px;line-height:1.9}
.duo{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,250px);gap:56px;align-items:center}
.duo img{width:100%;max-width:300px;justify-self:center;height:auto;aspect-ratio:390/700;object-fit:cover;object-position:top;border-radius:20px;border:1px solid var(--line)}
ol.steps{list-style:none;margin:0;padding:0;counter-reset:s}
ol.steps li{counter-increment:s;position:relative;padding:12px 0 12px 46px;border-top:1px solid var(--line)}
ol.steps li:first-child{border-top:0;padding-top:4px}
ol.steps li::before{content:counter(s,cjk-decimal);position:absolute;left:0;top:11px;width:28px;text-align:center;font-family:var(--serif);font-size:18px;color:var(--accent)}
ol.steps li:first-child::before{top:3px}
:lang(en) ol.steps li::before,:lang(vi) ol.steps li::before{content:counter(s)}
details{border-top:1px solid var(--line);padding:16px 0}
details:last-of-type{border-bottom:1px solid var(--line)}
summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:18px;font-family:var(--serif);font-weight:600;font-size:16.5px;letter-spacing:.03em}
summary::-webkit-details-marker{display:none}
summary::after{content:"+";flex:none;color:var(--muted);font:300 20px/1.2 var(--sans)}
details[open] summary::after{content:"−"}
details p{margin:12px 0 0;color:var(--muted);line-height:1.9}
.src p{max-width:44em}
/* 下一站：每頁最後只推薦一個地方，頁頁相連 */
.next{display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:center;gap:20px;border-radius:16px;padding:30px 34px;text-decoration:none;color:var(--ink);background:var(--sunk);transition:background .2s}
.next:hover{background:color-mix(in srgb,var(--accent) 7%,var(--sunk))}
.next:hover i{transform:translateX(4px)}.next i{transition:transform .2s}
.next small{display:block;color:var(--accent);font-size:13px;letter-spacing:.24em;margin-bottom:4px}
.next b{display:block;font-family:var(--serif);font-weight:600;font-size:22px;letter-spacing:.06em}
.next .nx{display:block}
.next .nx>span{display:block;color:var(--muted);margin-top:6px;font-size:15.5px}
.next i{font-style:normal;font-size:22px;color:var(--accent)}
:lang(en) .next small,:lang(vi) .next small{letter-spacing:.12em;text-transform:uppercase}
:lang(en) .next b,:lang(vi) .next b{letter-spacing:0}
.more{display:flex;flex-wrap:wrap;gap:6px 22px;margin:20px 0 0;font-size:14.5px;color:var(--muted)}
.more a{color:var(--muted)}
section.art{padding-top:64px}
.art .intro{color:var(--muted);margin:0 0 24px;max-width:40em}
.seasons{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px 22px}
.season h3{font-size:30px;margin:0;letter-spacing:.12em}
.season .sub{color:var(--muted);font-size:13px;margin:0 0 8px;letter-spacing:.06em}
.season figure{margin:0 0 8px;text-align:center}
.season img{width:100%;max-width:200px;height:auto;mix-blend-mode:darken}
.season figcaption{font-family:var(--serif);font-size:14px;color:var(--muted);letter-spacing:.08em;margin-top:-6px}
.art .credit{color:var(--muted);font-size:12.5px;margin:14px 0 0}
:lang(en) .season h3,:lang(vi) .season h3,:lang(en) .season figcaption,:lang(vi) .season figcaption,:lang(en) .season .sub,:lang(vi) .season .sub{letter-spacing:.01em}
/* 深色模式：紙色不能融進夜色，改成一面圓形團扇（柔邊、調暗），不出現方框 */
@media (prefers-color-scheme:dark){.season img{mix-blend-mode:normal;border-radius:50%;filter:brightness(.74);-webkit-mask-image:radial-gradient(closest-side,#000 88%,transparent 100%);mask-image:radial-gradient(closest-side,#000 88%,transparent 100%)}.season figcaption{margin-top:6px}}
footer{text-align:center;color:var(--muted);font-size:13px;line-height:2.1;margin-top:88px;padding-top:26px;border-top:1px solid var(--line)}
footer a{color:var(--muted)}
/* 手機：一欄、留白加大、導覽列一列可左右滑；往下捲後底部出現開始按鈕 */
.mcta{display:none}
@media (max-width:760px){
body{font-size:16.5px}
.wrap{padding:16px 22px 104px}
nav.top{flex-wrap:nowrap;flex-direction:column;align-items:stretch;gap:12px;padding-bottom:0;border-bottom:0}
nav.top .links{flex-wrap:nowrap;overflow-x:auto;gap:24px;margin:0 -22px;padding:4px 22px 12px;border-bottom:1px solid var(--line);scrollbar-width:none;-webkit-mask-image:linear-gradient(90deg,#000 86%,transparent);mask-image:linear-gradient(90deg,#000 86%,transparent)}
nav.top .links::-webkit-scrollbar{display:none}
nav.top .links a{flex:none;white-space:nowrap;padding:4px 0}
.hero{grid-template-columns:1fr;gap:44px;padding:48px 0 8px}
.hero h1{font-size:31px;line-height:1.45;margin-bottom:20px}
:lang(en) .hero h1,:lang(vi) .hero h1{font-size:32px;line-height:1.22}
.hero .lead{font-size:16.5px;margin-bottom:28px}
.shot{width:min(68%,260px);border-radius:22px}
section{padding-top:60px}
section.art{padding-top:56px}
h2{font-size:22px;margin-bottom:20px;padding-top:18px}
.grid{grid-template-columns:1fr;gap:0}.grid div{padding:18px 0 20px}
.duo{grid-template-columns:1fr;gap:36px}.duo img{max-width:230px}
.seasons{grid-template-columns:repeat(2,minmax(0,1fr));gap:16px 20px}.season h3{font-size:24px}
.next{padding:24px 22px;gap:14px}
.next b{font-size:20px}
footer{margin-top:72px}
.mcta{display:flex;position:fixed;left:22px;right:22px;bottom:calc(14px + env(safe-area-inset-bottom,0px));z-index:20;justify-content:center;align-items:center;gap:8px;min-height:50px;border-radius:8px;background:var(--accent);color:#fffaf4;font-weight:600;letter-spacing:.08em;text-decoration:none;box-shadow:0 14px 30px -12px rgba(70,48,28,.45);opacity:0;transform:translateY(16px);pointer-events:none;transition:opacity .25s,transform .25s}
.mcta.on{opacity:1;transform:none;pointer-events:auto}
}
'''
# 宋體標題字型（與 App 相同，Google Fonts 依用到的字分段下載）
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+TC:wght@500;600&family=Noto+Serif:wght@500;600&display=swap">'

ZH_NAV = [('pomodoro.html', '番茄鐘'), ('study-planner.html', '讀書計畫'), ('habit-tracker.html', '習慣追蹤'), ('meditation-timer.html', '靜心計時'), ('best-state.html', '最佳狀態'), ('seasons.html', '四季節氣'), ('guide.html', '使用說明')]
EN_NAV = [('en.html', 'Overview'), ('best-state-en.html', 'Best state'), ('seasons-en.html', 'Seasons'), ('./', 'Open the app')]
VI_NAV = [('vi.html', 'Giới thiệu'), ('best-state-vi.html', 'Trạng thái tốt nhất'), ('seasons-vi.html', 'Bốn mùa'), ('./', 'Mở ứng dụng')]
BEST_ALT = ''.join(f'<link rel="alternate" hreflang="{hl}" href="{BASE}{f}">\n' for hl, f in [('zh-Hant', 'best-state.html'), ('en', 'best-state-en.html'), ('vi', 'best-state-vi.html'), ('x-default', 'best-state.html')])
# 「方法與出處」區塊：書籍來源與免責說明（不是心理測驗）
def src_html(h2, src, note):
    return f'<section class="src"><h2>{h2}</h2><p>{src}</p><p class="muted" style="margin-bottom:0">{note}</p></section>'

# 四季頁中英越互指
SEASON_ALT = ''.join(f'<link rel="alternate" hreflang="{hl}" href="{BASE}{f}">\n' for hl, f in [('zh-Hant', 'seasons.html'), ('en', 'seasons-en.html'), ('vi', 'seasons-vi.html'), ('x-default', 'seasons.html')])

# 節氣插畫區（四季頁用）：每季兩張，不做卡片，直接畫在紙上
JQ_ART = [('lichun', 'chunfen'), ('lixia', 'xiaoshu'), ('liqiu', 'qiufen'), ('lidong', 'daxue')]
def art_html(h2, intro, seasons, credit):
    out = f'<section class="art"><h2>{h2}</h2><p class="intro">{intro}</p><div class="seasons">'
    for (name, sub, caps), files in zip(seasons, JQ_ART):
        out += f'<div class="season"><h3>{name}</h3><p class="sub">{sub}</p>' + ''.join(f'<figure><img src="art/jieqi/{f}.webp" alt="{c}" width="176" height="176" loading="lazy"><figcaption>{c}</figcaption></figure>' for f, c in zip(files, caps)) + '</div>'
    return out + f'</div><p class="credit">{credit}</p></section>'
CREDITS_URL = 'https://github.com/chuanchishi-cmyk/daily-practice/blob/main/art/jieqi/CREDITS.md'

PAGES = [
 dict(file='pomodoro.html', lang='zh-Hant', nav=ZH_NAV,
  title='免費番茄鐘・讀書計時器｜Inkday 日課',
  desc='Inkday 日課是免費的線上番茄鐘與讀書計時器：25 分鐘專注、5 分鐘休息，可改成 20＋5、白噪音、螢幕關掉也會響，還會記下每天專注了多久。免下載、免註冊。',
  h1='免費番茄鐘，<br>專注一次比一次久', lead='打開就能計時。專注 25 分鐘、休息 5 分鐘，每四輪休息久一點；時間到會輕輕提醒，並記下今天專注了多久、花在哪一科。',
  cta=('./', '免費開始專注'), note='免下載、免註冊，手機和電腦都能用；加到手機主畫面就像一般 App。',
  shot=('img/inkday-pomodoro-timer.webp', 'Inkday 日課的番茄鐘畫面：倒數 25 分鐘與記錄標籤'),
  feats=[('可以調整的長度', '25＋5、20＋5，或自己設定專注、短休、長休與幾輪長休一次。'), ('白噪音與提示音', '夏夜蟲鳴、鳥鳴流水、潮汐；螢幕關掉也照樣響鈴。'), ('自動記錄', '每一顆番茄記到科目或計畫，月曆和統計看得到累積。'),
         ('專注分兩段', '大量閱讀時，前半只讀、後半集中查資料，中間輕響一聲。'), ('暫停也記得', '寫一句做到哪裡，下次開始同一科時會提醒你上次停在哪。'), ('iPhone 一鍵開始', '用捷徑放在主畫面或小工具，一按就開始計時。')],
  duo=('番茄鐘怎麼用？', ['選一件要做的事，按下「開始」。', '專注到響鈴，中途想到的雜事記在「隨手記」，不打斷自己。', '休息時起來喝水、看遠方，不滑手機。', '四輪之後休息久一點，再開始下一組。'], ('img/inkday-three-things-habit-tracker.webp', '今天最重要的三件事')),
  faq=[('番茄鐘要收費嗎？', '完全免費，不用註冊，也沒有廣告。'), ('手機鎖定畫面還會響嗎？', '會。建議先把網頁加到手機主畫面再使用，並把音量打開。'), ('資料會存在哪裡？', '只存在你的瀏覽器裡；想在手機和電腦同步，可以連到你自己的 Google 雲端硬碟。')],
  more=['study-planner.html', 'habit-tracker.html', 'meditation-timer.html']),
 dict(file='study-planner.html', lang='zh-Hant', nav=ZH_NAV,
  title='讀書計畫・備考計畫與考試倒數｜Inkday 日課',
  desc='用 Inkday 日課排讀書與備考計畫：考試、申請截止的倒數天數，依離考試的時間給練習重點，考前目標衝刺也有提醒；把大目標拆成每天的小步驟，月曆與統計看見每天讀了多少。免費、免註冊。',
  h1='讀書計畫與考試倒數，<br>每天知道下一步', lead='設定考試或截止日，日課會倒數，並依離考試多遠，提醒這段時間該把力氣放在哪裡。大目標拆成小步驟，每天做最小的一步就好。',
  cta=('./#exam', '設定我的考試'), note='考試、比賽、演出、發表都適用；多個目標也能一起倒數。',
  shot=('img/inkday-study-planner-exam-countdown.webp', 'Inkday 日課的考試倒數與準備階段'),
  feats=[('多個目標一起倒數', '托福、申請截止、期末考，最近的排在最前面。'), ('依階段給重點', '離考試越近，提醒從打底、解決問題，到考前衝刺、模擬考與調整作息。'), ('計畫地圖', '把論文或長期計畫拆成階段與小步驟，今天只做下一步。'),
         ('測驗計時', '單科練習、限時小考、整場模擬考的分段計時。'), ('錯題與複習', '記下錯題與原因，依間隔提醒複習。'), ('看見累積', '月曆和統計顯示每天、每週讀了多少，哪一科花最多時間。')],
  duo=('怎麼開始排計畫？', ['在「目標準備」寫下考試名稱與日期。', '在「計畫地圖」把要準備的內容拆成幾個階段。', '每天早上在「今日」寫下最重要的三件事。', '用番茄鐘專注，晚上看看今天推進了多少。'], ('img/inkday-calendar-focus-log.webp', '月曆上每天的專注量')),
  faq=[('可以同時準備好幾個考試嗎？', '可以，每個目標都會各自倒數，今日頁會顯示最近的幾個。'), ('不是考試也能用嗎？', '可以，比賽、演出、發表、申請截止都能設定，用語會跟著情境換。'), ('需要下載 App 嗎？', '不用，打開網頁就能用，也可以加到手機主畫面。'), ('還有其他版本嗎？', '還有 claude.ai 版：多了雁書（Claude 讀信回信）、靜心問答與 AI 建議，但需要登入 claude.ai。兩個版本的資料不互通，可以用備份檔搬移。')],
  more=['pomodoro.html', 'habit-tracker.html', 'meditation-timer.html']),
 dict(file='habit-tracker.html', lang='zh-Hant', nav=ZH_NAV,
  title='習慣追蹤・每日三件事與日常覺察｜Inkday 日課',
  desc='Inkday 日課的習慣追蹤：每天寫下最重要的三件事、連續天數休一天不算中斷、作息與睡眠紀錄、用覺察日記做日常覺察，一天結束前三分鐘收尾。用小步驟養成讀書與生活的好習慣，免費、免註冊。',
  h1='每天三件事，<br>習慣慢慢長出來', lead='早上寫下今天最重要的三件事，晚上花三分鐘收尾：清空雜事、寫下明天的第一步。連續天數休一天不算中斷，累了就做兩分鐘的最小版本。',
  cta=('./#today', '寫下今天的三件事'), note='依《原子習慣》的做法設計：讓好習慣容易開始、看得見進度。',
  shot=('img/inkday-three-things-habit-tracker.webp', 'Inkday 日課的今天最重要的三件事'),
  feats=[('今天與明天的三件事', '睡前先排好明天，早上一打開就能開始。'), ('今日收尾', '收工前三分鐘：隨手記清空、明天第一步、關視窗、收桌面。'), ('連續天數不苛刻', '休一天不算中斷，隔幾天就從兩分鐘重新開始。'),
         ('作息觀測', '記下昨晚幾點睡、睡得如何，每週給你一份作息報告。'), ('覺察日記', '記下心情與晚上的回顧，看見自己的節奏。'), ('每日小語', '依你最近的狀況，給一兩句安靜的提醒。')],
  duo=('一天怎麼用？', ['早上：寫下三件事，選一件先做。', '白天：用番茄鐘專注，雜事記在隨手記。', '收工前：三分鐘收尾，寫下明天的第一步。', '睡前一小時：收工提醒，手機放遠一點。'], ('img/inkday-calendar-focus-log.webp', '月曆上的累積')),
  faq=[('漏了一天，連續天數會歸零嗎？', '不會。休一天不算中斷，日課會提醒你隔天接回來。'), ('可以自訂要追蹤的習慣嗎？', '可以，在「新增頁面」用每日打卡、計數器、紀錄表組合自己的習慣頁。'), ('要不要登入？', '不用，資料存在你的瀏覽器；也可以同步到自己的 Google 雲端硬碟。')],
  more=['pomodoro.html', 'study-planner.html', 'meditation-timer.html']),
 dict(file='meditation-timer.html', lang='zh-Hant', nav=ZH_NAV,
  title='靜心計時器・禪修計時・線上冥想｜Inkday 日課',
  desc='Inkday 日課的靜心計時器，也是禪修計時器：3、5、10、15 分鐘或自訂，三聲木魚開始、拍板與引磬結束，選感受呼吸、數息、身體掃描等方法，結束後給溫和的回饋並記下每次練習。免費、免註冊。',
  h1='靜心計時，<br>讓頭腦真的休息', lead='選好時間就開始。三聲木魚開始，結束前兩聲拍板、一聲引磬，像有人陪你下坐；可以選感受呼吸、數息、身體掃描或行走。',
  cta=('./#mind', '開始靜心'), note='讀書、工作的空檔靜坐三分鐘，下一段專注更好進入狀態。',
  shot=('img/inkday-meditation-timer.webp', 'Inkday 日課的靜心計時器'),
  feats=[('多種長度', '3、5、10、15、30 分鐘、1 小時，也能自訂。'), ('真實的提示音', '木魚、拍板、引磬，結束提醒溫和不嚇人。'), ('練習方法', '感受呼吸、數息、身體掃描、行走等，附簡短說明。'),
         ('練習後的回饋', '寫下剛才的狀態，日課依方法與狀況給一段溫和的回饋。'), ('看見持續', '連續天數、本週與本月的練習時間。'), ('番茄鐘的好搭檔', '長休時可以直接靜心三分鐘。')],
  duo=('第一次靜心', ['找一個舒服的姿勢，坐直但不用力。', '選 3 或 5 分鐘，方法選「感受呼吸」。', '心跑掉了，再回到呼吸就好，不用責怪自己。', '聽到引磬，慢慢睜開眼睛，記下一句感受。'], ('img/inkday-pomodoro-timer.webp', '番茄鐘')),
  faq=[('可以當禪修計時器用嗎？', '可以。坐禪、經行都能計時：三聲木魚開始，結束前兩聲拍板、一聲引磬；長度可自訂到 4 小時。'), ('完全沒有靜坐經驗也可以嗎？', '可以，從 3 分鐘開始，每種方法都有簡短的說明。'), ('螢幕關掉還會響嗎？', '會。加到手機主畫面後，鎖定畫面也會照時間響。'), ('和宗教有關嗎？', '沒有。這是專注與放鬆的練習，任何人都能用。'), ('網站版和 claude.ai 版有什麼不同？', '兩個版本的靜心計時一樣；claude.ai 版的回饋由 Claude 依禪修資料庫（妙境長老、智者大師、聖嚴法師等老師的教導）回覆，也能直接問禪修問題。網站版免登入、能加到手機主畫面。')],
  more=['pomodoro.html', 'habit-tracker.html', 'study-planner.html']),
 dict(file='seasons.html', lang='zh-Hant', nav=ZH_NAV,
  title='四季與二十四節氣・禪意生活的日課｜Inkday 日課',
  desc='Inkday 日課跟著二十四節氣變換底色與插畫：立春的嫩綠、夏日的淡青、秋天的蜜黃、冬日的雪白。節氣卡、節日小卡與月曆，讓讀書、工作與靜心之外，也感受生活中的每一天。帶一點禪意的生活美學，免費、免註冊。',
  h1='跟著節氣，<br>感受每一天', lead='日課的底色隨二十四節氣慢慢變換。節氣前後，今日頁會出現一張當令的植物畫和一句提醒；開場時，秋天飄落葉、冬天落細雪。在專注與計畫之間，留一點看見季節的餘裕。',
  cta=('./', '打開今天的日課'), note='季節變化可以在設定裡關掉；深色模式也有對應的夜色。',
  shot=('img/inkday-solar-terms-autumn.webp', 'Inkday 日課在秋分這天的今日頁：節氣卡與楓葉插畫'),
  art_html='<section class="art"><h2>二十四節氣</h2><p class="intro">每個節氣一種當令的植物。插畫取自江戶時代毛利梅園的《梅園草木花譜》，手繪設色，淡淡的，像一頁老書。</p><div class="seasons"><div class="season"><h3>春</h3><p class="sub">嫩綠・萬物生發</p><figure><img src="art/jieqi/lichun.webp" alt="立春・梅的插畫" width="176" height="176" loading="lazy"><figcaption>立春・梅</figcaption></figure><figure><img src="art/jieqi/chunfen.webp" alt="春分・桃的插畫" width="176" height="176" loading="lazy"><figcaption>春分・桃</figcaption></figure></div><div class="season"><h3>夏</h3><p class="sub">淡青・清涼</p><figure><img src="art/jieqi/lixia.webp" alt="立夏・荷的插畫" width="176" height="176" loading="lazy"><figcaption>立夏・荷</figcaption></figure><figure><img src="art/jieqi/xiaoshu.webp" alt="小暑・梔子的插畫" width="176" height="176" loading="lazy"><figcaption>小暑・梔子</figcaption></figure></div><div class="season"><h3>秋</h3><p class="sub">蜜黃・沉靜</p><figure><img src="art/jieqi/liqiu.webp" alt="立秋・菊的插畫" width="176" height="176" loading="lazy"><figcaption>立秋・菊</figcaption></figure><figure><img src="art/jieqi/qiufen.webp" alt="秋分・楓的插畫" width="176" height="176" loading="lazy"><figcaption>秋分・楓</figcaption></figure></div><div class="season"><h3>冬</h3><p class="sub">雪白・歲寒</p><figure><img src="art/jieqi/lidong.webp" alt="立冬・水仙的插畫" width="176" height="176" loading="lazy"><figcaption>立冬・水仙</figcaption></figure><figure><img src="art/jieqi/daxue.webp" alt="大雪・松的插畫" width="176" height="176" loading="lazy"><figcaption>大雪・松</figcaption></figure></div></div><p class="credit">插畫：毛利梅園《梅園草木花譜》（日本國立國會圖書館藏，公有領域）。出處與處理方式見 <a href="https://github.com/chuanchishi-cmyk/daily-practice/blob/main/art/jieqi/CREDITS.md">CREDITS</a>。</p></section>',
  feats=[('隨節氣變換的底色', '以立春、立夏、立秋、立冬為界，每季再分前後兩段，顏色慢慢過渡。'), ('節氣卡', '節氣前兩天到後兩天出現，一種當令植物、兩個關鍵詞、一句生活提醒。'), ('節日小卡', '元旦、春節、元宵、端午、中秋等，配上清代《清俗紀聞》的木刻線描。'),
         ('會變的開場畫面', '春天花瓣、秋天落葉、冬天細雪，平常日子是一道暖光。'), ('月曆', '每天的專注、三件事與覺察日記都留在月曆上，回頭看得見一年的節奏。'), ('日常覺察', '覺察日記記下心情與晚上的回顧；靜心計時讓一天有個安靜的段落。')],
  duo=('四季怎麼出現在日課裡', ['打開日課，開場畫面依季節飄花瓣、落葉或細雪。', '節氣前後，今日頁上方出現當令植物與一句提醒。', '一年中的節日，有一張配古書木刻插圖的小卡。', '不想要變化，設定裡可以固定成原本的底色。'], ('img/inkday-seasons-opening-screen.webp', '秋天的開場畫面：落葉')),
  faq=[('節氣日期怎麼算？', '依太陽的位置以天文算法計算，換算成台灣時間，每年都會自動更新。'), ('可以關掉季節變化嗎？', '可以，在「設定 → 外觀與語言」展開「四季顏色…」，關掉「隨四季變換」，就回到原本的底色。'), ('插畫是從哪裡來的？', '節氣插畫取自江戶時代的《梅園草木花譜》，節日插圖取自清代的《清俗紀聞》，都是公有領域的古籍；只有元旦的瓶梅是另外繪製的。'), ('這和宗教有關嗎？', '沒有。節氣是古人觀察自然的曆法，日課只是借它提醒你看看窗外、照顧作息。')],
  more=['habit-tracker.html', 'meditation-timer.html', 'pomodoro.html'],
  alt_html=SEASON_ALT, other='English・Tiếng Việt', otherh='seasons-en.html'),
 dict(file='seasons-en.html', lang='en', nav=EN_NAV,
  title='Inkday seasons — the 24 solar terms in a calm daily planner',
  desc='Inkday changes its colours with the 24 solar terms: pale celadon in spring, moon-white in summer, honey in autumn, snow-white in winter. Solar-term cards, holiday cards and a calendar help you notice each day beyond study, work and meditation — a quiet, Zen-inspired everyday aesthetic. Free, no sign-up.',
  h1='Follow the seasons,<br>notice every day', lead='Inkday’s background shifts slowly with the 24 solar terms of the traditional East Asian calendar. Around each solar term, the Today page shows a seasonal plant painting and a short reminder; when you open it, leaves drift in autumn and light snow falls in winter. A little room to notice the season between focus and plans.',
  cta=('./', 'Open Inkday'), note='Seasonal colours can be turned off in Settings, and dark mode has matching night tones. Switch the interface to English in Settings.',
  shot=('img/inkday-solar-terms-autumn-en.webp', 'Inkday’s Today page on the Autumn Equinox: a solar-term card with a maple painting'),
  art_html=art_html('The 24 solar terms', 'Each solar term has a plant of the season. The paintings come from the <i>Baien Sōmoku Kafu</i>, a hand-coloured botanical album by the Edo-period naturalist Mōri Baien — soft and faded, like a page from an old book.',
    [('Spring', 'Celadon · new growth', ('Start of Spring · plum', 'Spring Equinox · peach')), ('Summer', 'Moon-white · coolness', ('Start of Summer · lotus', 'Lesser Heat · gardenia')), ('Autumn', 'Honey · stillness', ('Start of Autumn · chrysanthemum', 'Autumn Equinox · maple')), ('Winter', 'Snow-white · deep cold', ('Start of Winter · narcissus', 'Greater Snow · pine'))],
    f'Paintings: Mōri Baien, <i>Baien Sōmoku Kafu</i> (National Diet Library, Japan; public domain). Sources and processing: <a href="{CREDITS_URL}">CREDITS</a>.'),
  feats=[('Colours that follow the solar terms', 'The year turns at the starts of spring, summer, autumn and winter; each season has an early and a late phase, blending gradually.'), ('Solar-term cards', 'From two days before to two days after each solar term: a seasonal plant, two keywords and one everyday reminder.'), ('Holiday cards', 'New Year, Lunar New Year, the Lantern Festival, Dragon Boat, Mid-Autumn and more, with woodcuts from the Qing-era <i>Qingsu Jiwen</i>.'.replace('<i>', '').replace('</i>', '')),
         ('An opening screen that changes', 'Petals in spring, falling leaves in autumn, light snow in winter; on ordinary days, a warm glow.'), ('Calendar', 'Focus time, three things and your journal stay on the calendar, so you can look back on the rhythm of your year.'), ('Everyday awareness', 'A reflection journal for moods and evening reviews; a meditation timer for a quiet pause in the day.')],
  duo=('How the seasons appear in Inkday', ['Open Inkday: the opening screen shows petals, leaves or snow for the season.', 'Around each solar term, a seasonal plant and a reminder appear at the top of Today.', 'On holidays, a small card with an old woodcut illustration.', 'Prefer no changes? Keep the original colours in Settings.'], ('img/inkday-seasons-opening-screen-en.webp', 'The autumn opening screen: a falling leaf')),
  faq=[('How are the solar-term dates calculated?', 'From the sun’s position using astronomical formulas, converted to Taiwan time and updated automatically every year.'), ('Can I turn off the seasonal colours?', 'Yes. In Settings → Appearance & language, open “Seasonal colours, zoom, opening screen” and turn off “Follow the seasons”.'), ('Where do the illustrations come from?', 'The solar-term paintings are from the Edo-period Baien Sōmoku Kafu and the holiday illustrations from the Qing-era Qingsu Jiwen, both public-domain books. Only the New Year plum vase was drawn separately.'), ('Is it religious?', 'No. The solar terms are an old calendar based on watching nature; Inkday simply uses them to remind you to look outside and look after your rhythm.')],
  more=[], alt_html=SEASON_ALT, other='中文・Tiếng Việt', otherh='seasons.html'),
 dict(file='seasons-vi.html', lang='vi', nav=VI_NAV,
  title='Inkday bốn mùa — 24 tiết khí trong một ứng dụng sống chậm',
  desc='Inkday đổi màu theo 24 tiết khí: xanh men ngọc mùa xuân, trắng ánh trăng mùa hè, vàng mật mùa thu, trắng tuyết mùa đông. Thẻ tiết khí, thẻ ngày lễ và lịch giúp bạn cảm nhận từng ngày bên cạnh việc học, công việc và thiền — nét đẹp đời thường thanh tịnh. Miễn phí, không cần đăng ký.',
  h1='Theo tiết khí,<br>cảm nhận từng ngày', lead='Màu nền của Inkday chuyển dần theo 24 tiết khí của lịch truyền thống phương Đông. Quanh mỗi tiết khí, trang Hôm nay có một bức tranh cây cỏ theo mùa và một lời nhắc ngắn; khi mở ứng dụng, mùa thu có lá rơi, mùa đông có tuyết nhẹ. Giữa tập trung và kế hoạch, chừa một chút khoảng lặng để nhìn mùa.',
  cta=('./', 'Mở Inkday'), note='Có thể tắt màu theo mùa trong Cài đặt; chế độ tối cũng có tông màu đêm tương ứng. Đổi giao diện sang tiếng Việt trong Cài đặt.',
  shot=('img/inkday-solar-terms-autumn-vi.webp', 'Trang Hôm nay của Inkday vào tiết Thu phân: thẻ tiết khí với tranh lá phong'),
  art_html=art_html('24 tiết khí', 'Mỗi tiết khí một loài cây cỏ theo mùa. Tranh lấy từ <i>Baien Sōmoku Kafu</i>, tập tranh thực vật vẽ tay tô màu của nhà tự nhiên học thời Edo Mōri Baien — nhạt nhòa như một trang sách cũ.',
    [('Xuân', 'Men ngọc · đâm chồi', ('Lập xuân · hoa mơ', 'Xuân phân · hoa đào')), ('Hạ', 'Trắng trăng · mát lành', ('Lập hạ · hoa sen', 'Tiểu thử · hoa dành dành')), ('Thu', 'Vàng mật · tĩnh lặng', ('Lập thu · hoa cúc', 'Thu phân · lá phong')), ('Đông', 'Trắng tuyết · giá rét', ('Lập đông · thủy tiên', 'Đại tuyết · cây tùng'))],
    f'Tranh: Mōri Baien, <i>Baien Sōmoku Kafu</i> (Thư viện Quốc hội Nhật Bản; phạm vi công cộng). Nguồn và cách xử lý: <a href="{CREDITS_URL}">CREDITS</a>.'),
  feats=[('Màu nền theo tiết khí', 'Năm chia mốc ở Lập xuân, Lập hạ, Lập thu, Lập đông; mỗi mùa có đầu mùa và cuối mùa, màu chuyển dần.'), ('Thẻ tiết khí', 'Từ hai ngày trước đến hai ngày sau mỗi tiết khí: một loài cây theo mùa, hai từ khóa và một lời nhắc đời thường.'), ('Thẻ ngày lễ', 'Tết Dương lịch, Tết Nguyên đán, Rằm tháng Giêng, Đoan ngọ, Trung thu…, kèm tranh khắc gỗ từ sách Thanh tục kỷ văn thời Thanh.'),
         ('Màn hình mở đầu thay đổi', 'Mùa xuân cánh hoa, mùa thu lá rơi, mùa đông tuyết nhẹ; ngày thường là một vầng sáng ấm.'), ('Lịch', 'Thời gian tập trung, ba việc và nhật ký đều nằm trên lịch, nhìn lại thấy nhịp điệu cả năm.'), ('Tỉnh thức hằng ngày', 'Nhật ký tỉnh thức ghi tâm trạng và lời nhìn lại buổi tối; hẹn giờ thiền cho ngày một khoảng lặng.')],
  duo=('Bốn mùa xuất hiện trong Inkday thế nào', ['Mở Inkday: màn hình mở đầu có cánh hoa, lá rơi hoặc tuyết theo mùa.', 'Quanh mỗi tiết khí, đầu trang Hôm nay có cây cỏ theo mùa và một lời nhắc.', 'Vào ngày lễ, có một thẻ nhỏ với tranh khắc gỗ cổ.', 'Không muốn thay đổi? Giữ màu nền gốc trong Cài đặt.'], ('img/inkday-seasons-opening-screen-vi.webp', 'Màn hình mở đầu mùa thu: một chiếc lá rơi')),
  faq=[('Ngày tiết khí được tính thế nào?', 'Theo vị trí mặt trời bằng công thức thiên văn, đổi sang giờ Đài Loan, tự cập nhật mỗi năm.'), ('Có tắt được màu theo mùa không?', 'Được. Vào Cài đặt → Giao diện & ngôn ngữ, mở “Màu theo mùa, thu phóng, màn hình mở đầu” rồi tắt “Theo mùa”.'), ('Tranh minh họa lấy từ đâu?', 'Tranh tiết khí lấy từ Baien Sōmoku Kafu thời Edo, tranh ngày lễ từ Thanh tục kỷ văn thời Thanh, đều là sách cổ thuộc phạm vi công cộng. Chỉ có bình hoa mơ ngày Tết Dương lịch là vẽ riêng.'), ('Có liên quan đến tôn giáo không?', 'Không. Tiết khí là cách tính lịch xưa dựa trên quan sát thiên nhiên; Inkday chỉ mượn nó để nhắc bạn nhìn ra ngoài cửa sổ và chăm sóc nhịp sống.')],
  more=[], alt_html=SEASON_ALT, other='中文・English', otherh='seasons.html'),
 dict(file='best-state.html', lang='zh-Hant', nav=ZH_NAV,
  title='我的最佳狀態：精力曲線、驅動力測驗與兩週小實驗｜Inkday 日課',
  desc='Inkday 日課的「我的最佳狀態」：約 14 分鐘找出你的生理時鐘、一天的精力曲線，以及 12 個基本價值裡最能推動你的力量，再用兩週的小實驗驗證。做完之後，日課會依你的節奏調整番茄鐘長度、提醒時間與每日小語。免費、免註冊。',
  h1='認識自己，<br>找到你的最佳狀態', lead='你什麼時候頭腦最清楚？什麼最能讓你動起來？回答一些關於日常生活的問題，得到一份個人報告：生理時鐘、一天的精力曲線、最能推動你的價值。再用兩週的小實驗，看看哪個改變對你真的有用。',
  cta=('./#quiz', '開始我的最佳狀態'), note='約 14 分鐘，以選擇題為主；中途離開也能接著做。答案只存在你的裝置。',
  shot=('img/inkday-best-state-energy.webp', 'Inkday 日課「我的最佳狀態」報告：生理時鐘與一天的精力曲線'),
  feats=[('精力曲線', '依睡眠時間與三個生活情境，找出你一天的高峰、低谷與回升；在「今日」做精力打卡，曲線會加入你的真實數據。'), ('驅動力測驗', '12 個基本價值分成核心驅動、重要支持等層級，看見最能推動你的力量，以及彼此拉扯的地方。'), ('兩週的小實驗', '固定起床、早 15 分鐘上床、睡前收工、起床曬太陽……選一個試兩週，日課幫你比較前後的睡眠與白天狀態。'),
         ('睡眠與白天的關聯', '睡得晚、睡得少的隔天，專注和精力有什麼不同，用你自己的紀錄說話。'), ('會自己調整的日課', '做完之後，番茄鐘長度、每日提醒、「明天的三件事」出現的時間，都會照你的節奏調整。'), ('更貼近你的每日小語', '今日小語、覺察日記的回饋與時段提醒，換成最能推動你的說法和更具體的生活建議。')],
  duo=('做完之後，日課會怎麼變？', ['番茄鐘換成比較接近你一次能專注的長度（你自己改過的設定不會動）。', '每日提醒、收工提醒和「明天的三件事」，照你的作息時間出現。', '依時段給建議：高峰時段做最重要的事，低谷時段休息或處理例行事。', '每兩週依你的實際紀錄校準；作息變了，會先問你要不要更新報告。'], ('img/inkday-best-state-values.webp', '價值輪廓：最能推動你的力量')),
  after_html=src_html('方法與出處', '生理時鐘依時間生物學家 Till Roenneberg 的研究，以休假日的睡眠中點估算你的時型（見《Internal Time》）；一天的高峰、低谷與回升，參考 Daniel H. Pink《When》；價值輪廓採用 Chris Bailey《Intentional》的 12 個基本價值。報告裡的推薦書還有：專注與休息參考 Gloria Mark《Attention Span》，光線與生理時鐘參考 Russell Foster《Life Time》，把價值變成每天的小步驟參考 James Clear《原子習慣》（Atomic Habits）。',
    '「我的最佳狀態」是自我探索的練習，不是心理測驗、人格測驗或醫療評估；結果只供參考，也不是標籤，生活改變時結果也會跟著變。如果長期失眠、情緒低落或身體不適，請尋求醫師或心理專業人員的協助。'),
  faq=[('這是心理測驗嗎？', '不是。這是整理作息與動力的自我探索，不做診斷、不貼標籤；結果只供參考。'), ('要花多少時間？', '約 14 分鐘，以選擇題為主，最後幾題簡答可以不填；中途離開，回來可以接著做。'), ('結果會變嗎？', '會。在「今日」做精力打卡、記錄睡眠，報告會參考你的實際紀錄；隔一段時間也可以重新測驗，題目會換一批。'), ('資料會上傳嗎？', '不會。答案和報告只存在你的瀏覽器；想在手機和電腦同步，可以連到你自己的 Google 雲端硬碟。')],
  more=['habit-tracker.html', 'meditation-timer.html', 'seasons.html'], alt_html=BEST_ALT, other='English・Tiếng Việt', otherh='best-state-en.html'),
 dict(file='best-state-en.html', lang='en', nav=EN_NAV,
  title='My best state — energy curve, motivation test and two-week experiments | Inkday',
  desc='Inkday’s “My best state”: in about 14 minutes, find your body clock, your daily energy curve and which of 12 core values move you most, then test a change with a two-week experiment. Afterwards Inkday adapts its Pomodoro length, reminder times and daily notes to your rhythm. Free, no sign-up.',
  h1='Know yourself,<br>find your best state', lead='When is your mind clearest? What really gets you moving? Answer some questions about everyday life and get a personal report: your body clock, your daily energy curve and the values that drive you. Then run a two-week experiment to see which change actually helps.',
  cta=('./#quiz', 'Start My best state'), note='About 14 minutes, mostly multiple choice; you can stop and pick up later. Your answers stay on your device. Switch the interface to English in Settings.',
  shot=('img/inkday-best-state-energy-en.webp', 'Inkday “My best state” report: body clock and daily energy curve'),
  feats=[('Energy curve', 'From your sleep times and three everyday scenarios, find your daily peak, trough and recovery; log your energy on Today and the curve adds your real data.'), ('Motivation test', '12 core values sorted into core drivers, important supports and more, showing what moves you most and where values pull against each other.'), ('Two-week experiments', 'A fixed wake time, bed 15 minutes earlier, a wind-down hour, morning light… try one for two weeks and Inkday compares your sleep and days before and after.'),
         ('Sleep and your day', 'How focus and energy differ after late or short nights, shown from your own records.'), ('An app that adapts', 'Afterwards, your Pomodoro length, daily reminders and when “tomorrow’s three things” appears all follow your rhythm.'), ('Notes that fit you', 'Today’s note, journal feedback and time-of-day tips use the words that move you, with more concrete everyday advice.')],
  duo=('What changes afterwards?', ['The Pomodoro moves closer to how long you can usually focus (settings you changed yourself stay as they are).', 'Daily reminders, the wind-down reminder and “tomorrow’s three things” follow your sleep times.', 'Tips by time of day: important work at your peak, rest or routine tasks in your trough.', 'Every two weeks it recalibrates from your real records; if your rhythm changes, it asks before updating the report.'], ('img/inkday-best-state-values-en.webp', 'Values profile: what moves you most')),
  after_html=src_html('Methods and sources', 'The body clock follows chronobiologist Till Roenneberg’s research, estimating your chronotype from the midpoint of sleep on free days (see <i>Internal Time</i>); the daily peak, trough and recovery draw on Daniel H. Pink’s <i>When</i>; the values profile uses the 12 core values from Chris Bailey’s <i>Intentional</i>. The report’s further reading also includes Gloria Mark’s <i>Attention Span</i> on focus and breaks, Russell Foster’s <i>Life Time</i> on light and the body clock, and James Clear’s <i>Atomic Habits</i> on turning values into small daily steps.',
    '“My best state” is a self-exploration exercise, not a psychological, personality or medical test. Results are for reference only and are not a label — they change as your life changes. If you have long-term sleep problems, low mood or physical discomfort, please seek help from a doctor or mental-health professional.'),
  faq=[('Is this a psychological test?', 'No. It is a self-exploration of your rhythm and motivation — no diagnosis, no labels; results are for reference only.'), ('How long does it take?', 'About 14 minutes, mostly multiple choice; the last few short answers are optional. You can stop and continue later.'), ('Will the results change?', 'Yes. Energy check-ins and sleep logs on Today feed into the report, and you can retake it later with a fresh set of questions.'), ('Is my data uploaded?', 'No. Answers and reports stay in your browser; you can optionally sync through your own Google Drive.')],
  more=[], alt_html=BEST_ALT, other='中文・Tiếng Việt', otherh='best-state.html'),
 dict(file='best-state-vi.html', lang='vi', nav=VI_NAV,
  title='Trạng thái tốt nhất của tôi — đường năng lượng, trắc nghiệm động lực và thử nghiệm hai tuần | Inkday',
  desc='“Trạng thái tốt nhất của tôi” trong Inkday: khoảng 14 phút để tìm đồng hồ sinh học, đường năng lượng trong ngày và những giá trị trong 12 giá trị cơ bản thúc đẩy bạn nhất, rồi kiểm chứng bằng thử nghiệm hai tuần. Sau đó Inkday điều chỉnh độ dài Pomodoro, giờ nhắc và lời nhỏ mỗi ngày theo nhịp của bạn. Miễn phí, không cần đăng ký.',
  h1='Hiểu mình,<br>tìm trạng thái tốt nhất', lead='Khi nào đầu óc bạn minh mẫn nhất? Điều gì thật sự thúc đẩy bạn? Trả lời vài câu hỏi về đời sống hằng ngày để nhận một bản báo cáo riêng: đồng hồ sinh học, đường năng lượng trong ngày và những giá trị thúc đẩy bạn. Rồi thử một thay đổi trong hai tuần để xem điều gì thật sự có ích.',
  cta=('./#quiz', 'Bắt đầu'), note='Khoảng 14 phút, chủ yếu trắc nghiệm; có thể dừng và làm tiếp sau. Câu trả lời chỉ lưu trên thiết bị của bạn. Đổi giao diện sang tiếng Việt trong Cài đặt.',
  shot=('img/inkday-best-state-energy-vi.webp', 'Báo cáo “Trạng thái tốt nhất của tôi” trong Inkday: đồng hồ sinh học và đường năng lượng'),
  feats=[('Đường năng lượng', 'Từ giờ ngủ và ba tình huống đời thường, tìm đỉnh, đáy và lúc hồi phục trong ngày; ghi năng lượng ở Hôm nay, đường cong sẽ thêm dữ liệu thật của bạn.'), ('Trắc nghiệm động lực', '12 giá trị cơ bản chia thành động lực cốt lõi, hỗ trợ quan trọng…, cho thấy điều thúc đẩy bạn nhất và chỗ các giá trị giằng co nhau.'), ('Thử nghiệm hai tuần', 'Dậy cùng giờ, lên giường sớm 15 phút, một giờ khép lại trước khi ngủ, phơi nắng buổi sáng… chọn một điều thử hai tuần, Inkday so sánh giấc ngủ và ban ngày trước và sau.'),
         ('Giấc ngủ và ban ngày', 'Sau những đêm ngủ muộn hay ngủ ít, sự tập trung và năng lượng khác thế nào — nhìn từ chính ghi chép của bạn.'), ('Ứng dụng tự điều chỉnh', 'Sau đó, độ dài Pomodoro, lời nhắc mỗi ngày và lúc “ba việc ngày mai” xuất hiện đều theo nhịp của bạn.'), ('Lời nhỏ hợp với bạn', 'Lời nhỏ hôm nay, phản hồi nhật ký và gợi ý theo khung giờ dùng cách nói thúc đẩy bạn nhất, với lời khuyên đời thường cụ thể hơn.')],
  duo=('Sau khi làm xong, Inkday thay đổi gì?', ['Pomodoro gần hơn với thời gian bạn thường tập trung được (cài đặt bạn tự đổi sẽ giữ nguyên).', 'Lời nhắc mỗi ngày, nhắc khép lại ngày và “ba việc ngày mai” theo giờ ngủ của bạn.', 'Gợi ý theo khung giờ: việc quan trọng vào lúc đỉnh, nghỉ hoặc việc thường lệ lúc đáy.', 'Mỗi hai tuần hiệu chỉnh theo ghi chép thật; nếu nhịp sống thay đổi, sẽ hỏi bạn trước khi cập nhật báo cáo.'], ('img/inkday-best-state-values-vi.webp', 'Hồ sơ giá trị: điều thúc đẩy bạn nhất')),
  after_html=src_html('Phương pháp và nguồn', 'Đồng hồ sinh học dựa trên nghiên cứu của nhà sinh học thời gian Till Roenneberg, ước tính kiểu thời gian (chronotype) từ điểm giữa giấc ngủ vào ngày nghỉ (xem <i>Internal Time</i>); đỉnh, đáy và lúc hồi phục trong ngày tham khảo <i>When</i> của Daniel H. Pink; hồ sơ giá trị dùng 12 giá trị cơ bản trong <i>Intentional</i> của Chris Bailey. Sách nên đọc trong báo cáo còn có <i>Attention Span</i> của Gloria Mark về tập trung và nghỉ ngơi, <i>Life Time</i> của Russell Foster về ánh sáng và đồng hồ sinh học, và <i>Atomic Habits</i> của James Clear về cách biến giá trị thành những bước nhỏ mỗi ngày.',
    '“Trạng thái tốt nhất của tôi” là một bài tự khám phá, không phải trắc nghiệm tâm lý, trắc nghiệm tính cách hay đánh giá y khoa. Kết quả chỉ để tham khảo và không phải nhãn dán — nó thay đổi khi cuộc sống bạn thay đổi. Nếu mất ngủ, buồn bã kéo dài hoặc cơ thể khó chịu, hãy tìm đến bác sĩ hoặc chuyên gia tâm lý.'),
  faq=[('Đây có phải trắc nghiệm tâm lý không?', 'Không. Đây là bài tự khám phá nhịp sinh hoạt và động lực — không chẩn đoán, không dán nhãn; kết quả chỉ để tham khảo.'), ('Mất bao lâu?', 'Khoảng 14 phút, chủ yếu trắc nghiệm; vài câu trả lời ngắn cuối có thể bỏ qua. Có thể dừng và làm tiếp sau.'), ('Kết quả có thay đổi không?', 'Có. Các lần ghi năng lượng và giấc ngủ ở Hôm nay được đưa vào báo cáo; sau một thời gian bạn có thể làm lại với bộ câu hỏi mới.'), ('Dữ liệu có bị tải lên không?', 'Không. Câu trả lời và báo cáo chỉ nằm trong trình duyệt; có thể đồng bộ qua Google Drive của riêng bạn.')],
  more=[], alt_html=BEST_ALT, other='中文・English', otherh='best-state.html'),
 dict(file='en.html', lang='en', nav=EN_NAV,
  title='Inkday — free Pomodoro timer, study planner and habit tracker',
  desc='Inkday is a free Pomodoro timer, study planner and habit tracker that runs in your browser: focus timer with white noise, exam countdowns, three things a day, sleep log and a meditation timer. No sign-up, no ads; your data stays on your device.',
  h1='Focus a little,<br>every day', lead='A quiet desk for studying and work: a Pomodoro timer that logs your sessions, countdowns to exams and deadlines, three most important things a day, a short wrap-up at the end of the day, and a meditation timer.',
  cta=('./', 'Start for free'), note='Works on phones and computers. Add it to your home screen and it behaves like an app. Switch the language to English in Settings.',
  shot=('img/inkday-pomodoro-timer-en.webp', 'Inkday Pomodoro timer in English'),
  feats=[('Pomodoro timer', '25+5 or 20+5, long breaks, white noise, and it rings even with the screen off.'), ('Study planner', 'Countdowns to several exams or deadlines, with tips for each stage.'), ('Three things a day', 'Plan tonight, start tomorrow; a three-minute wrap-up before you stop.'),
         ('Habit-friendly streaks', 'A one-day rest doesn’t break your streak.'), ('Sleep and rhythm', 'Log last night’s sleep and get a weekly report.'), ('Meditation timer', 'Wooden fish to start, clappers and a bell to end.')],
  duo=('How it works', ['Write down today’s three most important things.', 'Start a Pomodoro and park stray thoughts in quick notes.', 'Take real breaks: water, a stretch, look far away.', 'Wrap up in three minutes and write tomorrow’s first step.'], ('img/inkday-three-things-en.webp', 'Today’s three most important things')),
  faq=[('Is it free?', 'Yes. No sign-up and no ads.'), ('Where is my data stored?', 'Only in your browser. You can optionally sync through your own Google Drive.'), ('What languages are available?', 'Traditional Chinese, English and Vietnamese.'), ('Is there another version?', 'There is also a claude.ai version (Chinese interface) with Claude-written letter replies, meditation Q&A and AI suggestions; it requires a claude.ai account. The two versions don’t share data, but you can move it with a backup file.')],
  more=[]),
 dict(file='vi.html', lang='vi', nav=VI_NAV,
  title='Inkday — Pomodoro miễn phí, kế hoạch học tập và theo dõi thói quen',
  desc='Inkday là đồng hồ Pomodoro, kế hoạch học tập và theo dõi thói quen miễn phí, chạy ngay trên trình duyệt: hẹn giờ tập trung có tiếng ồn trắng, đếm ngược kỳ thi, ba việc mỗi ngày, ghi giấc ngủ và hẹn giờ thiền. Không cần đăng ký, không quảng cáo.',
  h1='Mỗi ngày<br>tập trung một chút', lead='Một góc làm việc yên tĩnh cho việc học và công việc: Pomodoro tự ghi lại thời gian, đếm ngược kỳ thi và hạn nộp, ba việc quan trọng mỗi ngày, ba phút khép lại cuối ngày và hẹn giờ thiền.',
  cta=('./', 'Bắt đầu miễn phí'), note='Dùng được trên điện thoại và máy tính; thêm vào màn hình chính là dùng như ứng dụng. Đổi sang tiếng Việt trong phần Cài đặt.',
  shot=('img/inkday-pomodoro-timer-vi.webp', 'Đồng hồ Pomodoro của Inkday bằng tiếng Việt'),
  feats=[('Pomodoro', '25+5 hoặc 20+5, nghỉ dài, tiếng ồn trắng, tắt màn hình vẫn reo.'), ('Kế hoạch học tập', 'Đếm ngược nhiều kỳ thi, gợi ý trọng tâm theo từng giai đoạn.'), ('Ba việc mỗi ngày', 'Tối lên kế hoạch, sáng bắt đầu; ba phút khép lại trước khi nghỉ.'),
         ('Chuỗi ngày dễ chịu', 'Nghỉ một ngày không làm đứt chuỗi.'), ('Giấc ngủ và nhịp sống', 'Ghi giấc ngủ đêm qua, nhận báo cáo hằng tuần.'), ('Hẹn giờ thiền', 'Mõ gỗ bắt đầu, phách và khánh kết thúc.')],
  duo=('Cách dùng', ['Viết ba việc quan trọng nhất hôm nay.', 'Bắt đầu một Pomodoro, ý nghĩ lạc đề ghi vào ghi nhanh.', 'Nghỉ thật sự: uống nước, vươn vai, nhìn ra xa.', 'Ba phút khép lại, viết bước đầu tiên của ngày mai.'], ('img/inkday-three-things-vi.webp', 'Ba việc quan trọng nhất hôm nay')),
  faq=[('Có miễn phí không?', 'Có. Không cần đăng ký, không quảng cáo.'), ('Dữ liệu lưu ở đâu?', 'Chỉ trong trình duyệt của bạn; có thể đồng bộ qua Google Drive của riêng bạn.'), ('Có những ngôn ngữ nào?', 'Tiếng Trung phồn thể, tiếng Anh và tiếng Việt.'), ('Có phiên bản khác không?', 'Còn có bản claude.ai (giao diện tiếng Trung) với thư hồi âm do Claude viết, hỏi đáp về thiền và gợi ý AI; cần tài khoản claude.ai. Hai bản không liên thông dữ liệu, nhưng có thể chuyển bằng tệp sao lưu.')],
  more=[]),
]

# 頁頁相連：每頁最後推薦「下一站」，依閱讀順序串起來（專注 → 計畫 → 習慣 → 靜心 → 認識自己 → 四季 → 開始使用）
SHORT = {'pomodoro.html': '番茄鐘', 'study-planner.html': '讀書計畫', 'habit-tracker.html': '每天三件事', 'meditation-timer.html': '靜心計時',
         'best-state.html': '我的最佳狀態', 'seasons.html': '四季與節氣', 'guide.html': '開始使用',
         'en.html': 'Overview', 'best-state-en.html': 'My best state', 'seasons-en.html': 'Seasons', 'guide-en.html': 'Get started',
         'vi.html': 'Giới thiệu', 'best-state-vi.html': 'Trạng thái tốt nhất', 'seasons-vi.html': 'Bốn mùa', 'guide-vi.html': 'Bắt đầu'}
NEXT = {
 'pomodoro.html': ('study-planner.html', '讀書計畫與考試倒數', '專注有了節奏，再給它一個方向：把考試或大目標，排進每一天。'),
 'study-planner.html': ('habit-tracker.html', '每天三件事', '計畫排好了，讓每天的一小步，慢慢長成習慣。'),
 'habit-tracker.html': ('meditation-timer.html', '靜心計時', '忙了一天，留三分鐘給自己，讓頭腦真的休息。'),
 'meditation-timer.html': ('best-state.html', '我的最佳狀態', '心靜下來，更聽得見自己：什麼時候精神最好？什麼最能推動你？'),
 'best-state.html': ('seasons.html', '四季與節氣', '認識了自己的節奏，也看看窗外季節的節奏。'),
 'seasons.html': ('guide.html', '開始使用', '三個步驟就能上手：放到手機主畫面，寫下今天的三件事。'),
 'en.html': ('best-state-en.html', 'My best state', 'Once your focus has a rhythm, get to know your own: when your mind is clearest, and what moves you.'),
 'best-state-en.html': ('seasons-en.html', 'Seasons and solar terms', 'You know your own rhythm now — notice the rhythm of the seasons, too.'),
 'seasons-en.html': ('guide-en.html', 'Get started', 'Three simple steps: add Inkday to your home screen and write down today’s three things.'),
 'vi.html': ('best-state-vi.html', 'Trạng thái tốt nhất của tôi', 'Khi sự tập trung đã có nhịp, hãy hiểu nhịp của chính mình: lúc nào đầu óc minh mẫn nhất, điều gì thúc đẩy bạn.'),
 'best-state-vi.html': ('seasons-vi.html', 'Bốn mùa và tiết khí', 'Đã hiểu nhịp của mình, hãy nhìn cả nhịp của bốn mùa ngoài kia.'),
 'seasons-vi.html': ('guide-vi.html', 'Bắt đầu', 'Ba bước đơn giản: thêm Inkday vào màn hình chính và viết ba việc của hôm nay.'),
}
ORDER = {'zh-Hant': ['pomodoro.html', 'study-planner.html', 'habit-tracker.html', 'meditation-timer.html', 'best-state.html', 'seasons.html', 'guide.html'],
         'en': ['en.html', 'best-state-en.html', 'seasons-en.html', 'guide-en.html'], 'vi': ['vi.html', 'best-state-vi.html', 'seasons-vi.html', 'guide-vi.html']}

L10N = {'zh-Hant': dict(contact='聯絡作者', feat='能做什麼', faq='常見問題', more='也可以看看', next='下一站', foot='免費・免註冊・資料只存在你的瀏覽器', privacy='隱私權政策', other='English・Tiếng Việt', otherh='en.html'),
        'en': dict(contact='Contact the author', feat='What you can do', faq='FAQ', more='See also', next='Next', foot='Free · no sign-up · your data stays in your browser', privacy='Privacy (Chinese)', other='中文・Tiếng Việt', otherh='pomodoro.html'),
        'vi': dict(contact='Liên hệ tác giả', feat='Bạn có thể làm gì', faq='Câu hỏi thường gặp', more='Xem thêm', next='Tiếp theo', foot='Miễn phí · không cần đăng ký · dữ liệu chỉ ở trong trình duyệt', privacy='Chính sách riêng tư (tiếng Trung)', other='中文・English', otherh='pomodoro.html')}
TITLES = {p['file']: (p['title'].split('｜')[0], p['desc'][:42] + '…') for p in PAGES}
ALT = '<link rel="alternate" hreflang="zh-Hant" href="' + BASE + '">\n<link rel="alternate" hreflang="en" href="' + BASE + 'en.html">\n<link rel="alternate" hreflang="vi" href="' + BASE + 'vi.html">\n<link rel="alternate" hreflang="x-default" href="' + BASE + '">'

def page(p, ver):
    e = H.escape; t = L10N[p['lang']]; url = BASE + p['file']
    ver = ver.replace('版本 ', {'zh-Hant': '版本 ', 'en': 'Version ', 'vi': 'Phiên bản '}[p['lang']])  # 頁尾版本號跟著頁面語言
    ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": p['title'], "url": url, "description": p['desc'], "inLanguage": p['lang'],
           "primaryImageOfPage": {"@type": "ImageObject", "url": BASE + p['shot'][0], "width": 780, "height": 1400, "caption": p['shot'][1]},
           "isPartOf": {"@type": "WebSite", "name": "Inkday 日課", "url": BASE},
           "about": {"@type": "WebApplication", "name": "Inkday 日課", "url": BASE, "applicationCategory": "ProductivityApplication", "operatingSystem": "Web", "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "TWD"}}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p['faq']]}]
    nav = ''.join(f'<a href="{h}"{" aria-current=\"page\"" if h == p["file"] else ""}>{e(n)}</a>' for h, n in p['nav'])
    feats = ''.join(f'<div><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in p['feats'])
    dt, steps, (di, da) = p['duo']
    faq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in p['faq'])
    nx = NEXT.get(p['file'])
    nxt = f'<a class="next" href="{nx[0]}"><span class="nx"><small>{t["next"]}</small><b>{e(nx[1])}</b><span>{e(nx[2])}</span></span><i aria-hidden="true">→</i></a>' if nx else ''
    more = ''.join(f'<a href="{f}">{e(SHORT[f])}</a>' for f in ORDER[p['lang']] if f not in (p['file'], nx and nx[0]))
    cta_h, cta_t = p['cta']; shot, shot_alt = p['shot']
    return f'''<!doctype html>
<html lang="{p['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(p['title'])}</title>
<meta name="description" content="{e(p['desc'])}">
<link rel="canonical" href="{url}">
{p.get('alt_html') or (ALT if p['lang'] != 'zh-Hant' else '')}
<meta property="og:title" content="{e(p['title'])}">
<meta property="og:description" content="{e(p['desc'])}">
<meta name="robots" content="max-image-preview:large">
<meta property="og:image" content="{BASE}img/og-{p['file'][:-5]}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f6f3ee">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace('<', '\\u003c')}</script>
{FONTS}
<style>{CSS}</style>
{GC}
</head>
<body>
<div class="wrap">
<nav class="top"><a class="brand" href="./"><img src="icon-192.png" alt="" width="30" height="30">Inkday 日課</a><span class="links">{nav}</span></nav>
<div class="hero">
  <div><h1>{'<br>'.join(f'<span class="ln">{x}</span>' for x in p['h1'].split('<br>'))}</h1><p class="lead">{e(p['lead'])}</p><a class="cta" href="{cta_h}">{e(cta_t)} →</a><p class="note">{e(p['note'])}</p></div>
  <img class="shot" src="{shot}" alt="{e(shot_alt)}" width="390" height="700" loading="eager" fetchpriority="high">
</div>
{p.get('art_html', '')}<section><h2>{t['feat']}</h2><div class="grid">{feats}</div></section>
<section class="duo"><div><h2>{e(dt)}</h2><ol class="steps">{''.join(f'<li>{e(s)}</li>' for s in steps)}</ol><p style="margin:16px 0 0"><a class="cta" href="{cta_h}">{e(cta_t)} →</a></p></div><img src="{di}" alt="{e(da)}" loading="lazy" width="390" height="700"></section>
{p.get('after_html', '')}<section><h2>{t['faq']}</h2>{faq}</section>
<section class="go">{nxt}<p class="more"><span>{t['more']}</span>{more}</p></section>
<a class="mcta" href="{cta_h}" aria-hidden="true" tabindex="-1">{e(cta_t)} →</a>
<script>(function(){{var b=document.querySelector('.mcta'),h=document.querySelector('.hero .cta'),n=document.querySelector('nav.top .links [aria-current]');if(n&&n.scrollIntoView&&innerWidth<=760){{var l=n.parentNode;l.scrollLeft=n.offsetLeft-l.clientWidth/2+n.clientWidth/2}}if(!b||!h||!('IntersectionObserver' in window))return;var vis=new Set(),past=false;function upd(){{var on=past&&!vis.size;b.classList.toggle('on',on);b.setAttribute('aria-hidden',on?'false':'true');b.tabIndex=on?0:-1}}
new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.target===h)past=!e.isIntersecting&&e.boundingClientRect.top<0;if(e.isIntersecting)vis.add(e.target);else vis.delete(e.target)}});upd()}}).observe(h);
var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting)vis.add(e.target);else vis.delete(e.target)}});upd()}});document.querySelectorAll('.cta').forEach(function(c){{if(c!==h)io.observe(c)}})}})();</script>
<footer>Inkday 日課・{t['foot']}<br><a href="{'guide.html' if p['lang'] == 'zh-Hant' else 'guide-' + p['lang'] + '.html'}">{ {'zh-Hant': '使用說明', 'en': 'Guide', 'vi': 'Hướng dẫn'}[p['lang']] }</a>・<a href="privacy.html">{t['privacy']}</a>・<a href="mailto:chuanchi.shi@dila.edu.tw">{t['contact']}</a>・<a href="{p.get('otherh', t['otherh'])}">{p.get('other', t['other'])}</a>・<span>{e(ver)}</span></footer>
</div>
</body>
</html>
'''

def build(root, ver):
    for p in PAGES:
        io.open(os.path.join(root, p['file']), 'w', encoding='utf8').write(page(p, ver))
    return [p['file'] for p in PAGES]

# ---------- iPhone 捷徑圖文教學（iphone.html）：每一步一張示意圖，標出要點的位置 ----------
def _phone(body, hx=None, hy=None, hr=16, box=None):
    if box:
        x, y, w, h = box
        body += f'<rect x="{x-4}" y="{y-4}" width="{w+8}" height="{h+8}" rx="10" fill="none" stroke="#c2704f" stroke-width="2.5"/>'
        hx = None
    ring = f'<circle cx="{hx}" cy="{hy}" r="{hr}" fill="none" stroke="#c2704f" stroke-width="3"/><circle cx="{hx}" cy="{hy}" r="{hr+7}" fill="none" stroke="#c2704f" stroke-width="1.5" opacity=".45"/>' if hx is not None else ''
    return (f'<svg viewBox="0 0 200 360" role="img" aria-hidden="true" class="ph">'
            f'<rect x="4" y="4" width="192" height="352" rx="30" fill="#fbfaf7" stroke="#cfc8bd" stroke-width="2"/>'
            f'<rect x="72" y="14" width="56" height="14" rx="7" fill="#2b2622"/>{body}{ring}</svg>')
def _t(x, y, s, size=11, w=400, fill='#3b3631', anchor='start'):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}" font-family="-apple-system,PingFang TC,Noto Sans TC,sans-serif">{H.escape(s)}</text>'
def _r(x, y, w, h, fill='#ecebe7', rx=10, stroke='none'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}"/>'

def _steps():
    S = []
    # 1 主畫面找到捷徑 App
    icons = ''.join(_r(22 + (i % 4) * 42, 52 + (i // 4) * 50, 32, 32, ['#d9d4cc', '#e2ddd5', '#d5d9d2', '#ddd6d0'][i % 4], 8) for i in range(16) if i != 9)
    icons += _r(64, 152, 32, 32, '#5b5bd6', 8) + _r(70, 158, 20, 20, '#ff5f87', 5) + _t(80, 196, '捷徑', 9, 600, anchor='middle')
    S.append(('打開「捷徑」App', '在主畫面或 App 資料庫找到藍紫色、像兩個疊在一起的方塊的「捷徑」圖示。找不到的話，到 App Store 搜尋「捷徑」免費下載（iPhone 內建）。', _phone(icons, 80, 168, 22)))
    # 2 右上角 +
    b = _t(20, 60, '所有捷徑', 15, 700) + _t(176, 60, '＋', 20, 400, '#3b6fd6', 'middle') + ''.join(_r(20 + (i % 2) * 84, 80 + (i // 2) * 64, 76, 54, ['#e8a0a0', '#9fc4e8', '#a8d3a8', '#e8cf9a'][i % 4], 12) for i in range(4))
    S.append(('點右上角的「＋」', '進入「捷徑」分頁（下方第一個），點右上角的「＋」新增一個捷徑。', _phone(b, 176, 55, 15)))
    # 3 加入動作 → 搜尋 URL → 打開 URL
    b = _t(20, 58, '新捷徑', 13, 700) + _r(20, 76, 160, 36, '#e7eefb', 10) + _t(100, 99, '＋ 加入動作', 12, 600, '#3b6fd6', 'middle') + _r(20, 128, 160, 28, '#ecebe7', 9) + _t(32, 146, '🔍 URL', 11, 400, '#6b645c') + _r(20, 166, 160, 34, '#fff', 9, '#ddd8cf') + _t(34, 188, '🧭  打開 URL', 12, 600) + _r(20, 206, 160, 34, '#fff', 9, '#ddd8cf') + _t(34, 228, 'URL', 12, 400, '#6b645c')
    S.append(('加入「打開 URL」這個動作', '點「加入動作」，在上方搜尋框輸入「URL」，在結果中點「打開 URL」。', _phone(b, box=(20, 166, 160, 34))))
    # 4 點 URL 字樣，貼上網址
    b = _t(20, 58, '新捷徑', 13, 700) + _r(20, 76, 160, 44, '#fff', 12, '#ddd8cf') + _t(34, 103, '打開', 12, 600) + _r(76, 89, 44, 20, '#dce7fb', 6) + _t(98, 103, 'URL', 11, 600, '#3b6fd6', 'middle') + _r(60, 128, 70, 26, '#2b2622', 8) + _t(95, 145, '貼上', 11, 600, '#fff', 'middle')
    S.append(('把網址貼進去', '先在下面（或日課裡）按「複製」複製網址，再點藍色的「URL」字樣，選「貼上」。', _phone(b, box=(76, 89, 44, 20))))
    # 5 改名、完成
    b = _r(30, 44, 140, 26, '#ecebe7', 9) + _t(100, 61, '打開 URL ⌄', 12, 700, anchor='middle') + _t(178, 61, '完成', 11, 600, '#3b6fd6', 'end') + _r(40, 76, 120, 92, '#fff', 12, '#ddd8cf') + _t(54, 98, '重新命名', 11, 600, '#3b6fd6') + _t(54, 122, '選擇圖像', 11) + _t(54, 146, '加入主畫面', 11)
    S.append(('取個名字，按「完成」', '點最上方的名稱，選「重新命名」，輸入例如「開始專注」。改好後點右上角「完成」，捷徑就做好了。', _phone(b, box=(46, 84, 100, 20))))
    # 6 加入主畫面
    b = _r(20, 60, 104, 54, '#9fc4e8', 12) + _t(28, 104, '開始專注', 10, 600, '#fff') + _r(28, 124, 140, 96, '#fff', 12, '#ddd8cf') + _t(42, 146, '分享', 11, 600) + _t(42, 170, '詳細資訊', 11) + _t(42, 194, '刪除', 11, 400, '#c0392b') + _r(20, 236, 160, 70, '#f3f2ef', 14) + _t(36, 262, '＋ 加入主畫面', 12, 700, '#3b6fd6') + _t(36, 288, '拷貝 iCloud 連結', 11, 400, '#6b645c')
    S.append(('放到主畫面', '在「所有捷徑」長按剛做好的捷徑，點「分享」，再點「加入主畫面」，最後按右上角「加入」。主畫面就會出現一個按鈕，一按就開始。', _phone(b, box=(26, 246, 148, 24))))
    return S

def iphone_page(ver):
    e = H.escape
    links = [('pomo', '開始番茄鐘（專注）', '最常用：一按就開始專注計時'), ('med10', '開始 10 分鐘靜心', '數字可以改，例如 med20 就是 20 分鐘'), ('pause', '暫停或繼續', '正在計時就暫停，暫停中就繼續')]
    rows = ''.join(f'<div class="lk"><div><b>{e(n)}</b><span>{e(d)}</span><code>{BASE}#go={g}</code></div><button class="cp" data-u="{BASE}#go={g}">複製</button></div>' for g, n, d in links)
    steps = ''.join(f'<li class="st"><div class="stx"><span class="no">{i}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>{svg}</li>' for i, (t, d, svg) in enumerate(_steps(), 1))
    extra_css = '''
.lk{display:flex;gap:16px;align-items:center;justify-content:space-between;border-top:1px solid var(--line);padding:16px 0}
.lk:last-child{border-bottom:1px solid var(--line)}
.lk b{font-family:var(--serif);font-weight:600}
.lk span{display:block;color:var(--muted);font-size:14.5px}.lk code{display:block;font-size:12px;color:var(--muted);overflow-wrap:anywhere;margin-top:2px}
.cp{flex:none;font:inherit;font-weight:600;letter-spacing:.06em;background:var(--accent);color:#fffaf4;border:0;border-radius:6px;padding:10px 20px;min-height:44px;cursor:pointer}
ol.sts{list-style:none;margin:0;padding:0;display:grid}
.st{display:grid;grid-template-columns:minmax(0,1fr) 170px;gap:32px;align-items:center;border-top:1px solid var(--line);padding:28px 0}
.st:first-child{border-top:0;padding-top:4px}
.stx h3{font-size:19px;margin:10px 0 6px}.stx p{margin:0;color:var(--muted)}
.no{display:inline-grid;place-items:center;width:32px;height:32px;border-radius:50%;border:1px solid var(--accent);color:var(--accent);font-family:var(--serif);font-weight:600}
.ph{width:170px;height:auto;display:block}
.intro-note{margin:28px 0 0;padding:18px 22px;border-radius:14px;background:var(--sunk);color:var(--muted);font-size:15px;line-height:1.9}
.intro-note b{color:var(--ink);font-family:var(--serif)}
ul.places{margin:0;padding:0;list-style:none}ul.places li{border-top:1px solid var(--line);padding:14px 0}ul.places li:first-child{border-top:0;padding-top:0}
ul.places b{font-family:var(--serif)}
@media (max-width:560px){.st{grid-template-columns:1fr;gap:20px}.ph{width:min(62%,200px);justify-self:center}}
'''
    js = '''<script>document.addEventListener('click',function(ev){var b=ev.target.closest('.cp');if(!b)return;var u=b.dataset.u;function done(){var o=b.textContent;b.textContent='已複製';setTimeout(function(){b.textContent=o},1600)}if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(u).then(done,function(){prompt('長按選取並複製：',u)})}else{prompt('長按選取並複製：',u)}});</script>'''
    ld = {"@context": "https://schema.org", "@type": "HowTo", "name": "用 iPhone 捷徑一鍵開始 Inkday 日課的番茄鐘", "inLanguage": "zh-Hant", "url": BASE + 'iphone.html',
          "step": [{"@type": "HowToStep", "position": i, "name": t, "text": d} for i, (t, d, _) in enumerate(_steps(), 1)]}
    nav = ''.join(f'<a href="{h}">{e(n)}</a>' for h, n in ZH_NAV)
    return f'''<!doctype html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>iPhone 一鍵開始番茄鐘：捷徑設定圖文教學｜Inkday 日課</title>
<meta name="description" content="用 iPhone 內建的「捷徑」做一個主畫面按鈕，一按就開始 Inkday 日課的番茄鐘或靜心。六個步驟，每一步都有示意圖，網址可以直接複製。">
<link rel="canonical" href="{BASE}iphone.html">
<meta property="og:title" content="iPhone 一鍵開始番茄鐘：捷徑設定圖文教學">
<meta property="og:image" content="{BASE}icon-512.png">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace('<', '\\u003c')}</script>
{FONTS}
<style>{CSS}{extra_css}</style>
{GC}
</head>
<body>
<div class="wrap">
<nav class="top"><a class="brand" href="./"><img src="icon-192.png" alt="" width="30" height="30">Inkday 日課</a><span class="links">{nav}</span></nav>
<div class="hero" style="display:block;padding-bottom:0"><h1>iPhone 一鍵開始：<br>做一個主畫面按鈕</h1>
<p class="lead" style="margin:0">用 iPhone 內建的「捷徑」App，做一個像 App 一樣的按鈕。之後不用打開日課找按鈕，一按就開始計時。大約 2 分鐘。</p></div>
<p class="intro-note"><b>開始之前</b>：捷徑一定是用 Safari 打開日課。如果你平常是從主畫面的日課圖示使用，那是另一份資料，捷徑打開時會看不到你的紀錄。先在主畫面的日課和 Safari 打開的日課，都到「設定 → 資料保護與同步」連上同一個 Google 帳號，兩邊的紀錄就會一樣。</p>
<section><h2>先複製要用的網址</h2><p style="margin:0 0 12px" class="muted">一個按鈕對應一個網址。第一次建議先做「開始番茄鐘」。</p>{rows}</section>
<section><h2>六個步驟</h2><ol class="sts">{steps}</ol></section>
<section><h2>也可以放在這些地方</h2><ul class="places">
<li><b>主畫面小工具</b>：在主畫面空白處長按 → 左上角「編輯」→「加入小工具」→ 搜尋「捷徑」→ 選大小 →「加入小工具」。一個小工具可以放好幾個捷徑。</li>
<li><b>Siri</b>：直接說「嘿 Siri，開始專注」（就是你取的捷徑名稱）。</li>
<li><b>控制中心</b>（iOS 18 以上）：從右上角往下滑 → 左上角「＋」→「加入控制項目」→ 搜尋「捷徑」→ 選你的捷徑。</li>
<li><b>動作按鈕</b>（iPhone 15 Pro 以上）：「設定」→「動作按鈕」→ 滑到「捷徑」→ 選你的捷徑。</li>
</ul></section>
<section id="faq"><h2>常見問題</h2>
<details><summary>按下去之後沒有聲音？</summary><p>iPhone 不讓網頁在沒有點擊的情況下出聲。打開後先點一下畫面，結束時就會響鈴，鎖定畫面的播放／暫停也能用。</p></details>
<details><summary>打開的日課沒有我的紀錄？</summary><p>捷徑會用 Safari 打開網站版日課。下面幾種情況，你的紀錄都不在 Safari 這一份：平常從主畫面的日課圖示使用（主畫面 App 和 Safari 的資料分開存放）；平常用 claude.ai 版；Safari 開著私密瀏覽，或用了另一個 Safari 設定檔。最省事的做法：在原本的日課和 Safari 打開的日課，都到「設定 → 資料保護與同步」連上同一個 Google 帳號，紀錄就會自動同步。claude.ai 版不能用 Google 同步，可以在 claude.ai 版下載備份檔，再到 Safari 打開的日課「從備份還原」。</p></details>
<details><summary>每次打開都要重新登入 Google？</summary><p>為了保護帳號，Google 給網頁的同步通行證只有一小時，過期後要續一次。從捷徑打開後，第一次點畫面時日課會順便續上，通常視窗一閃就好，不必再選帳號。如果每次都要輸入密碼：先確認 Safari 不是在私密瀏覽（私密分頁每次都會清空）；另外，主畫面的日課和 Safari 的登入是分開的，捷徑用的是 Safari，所以要在 Safari 裡登入一次 Google。</p></details>
<details><summary>想同時開勿擾模式？</summary><p>在第 3 步多加一個動作「設定專注模式」，選「勿擾」→「開啟」，把它拖到「打開 URL」上面。</p></details>
<details><summary>可以改成 20 分鐘番茄鐘嗎？</summary><p>番茄鐘的長度用日課設定裡的數字；在日課「設定 → 番茄鐘」改成 20 分鐘，捷徑就會用 20 分鐘開始。</p></details>
</section>
<section class="go"><a class="next" href="guide.html"><span class="nx"><small>下一站</small><b>使用說明</b><span>資料存在哪裡、手機和電腦怎麼同步，都整理在這裡。</span></span><i aria-hidden="true">→</i></a>
<p style="text-align:center;margin:40px 0 0"><a class="cta" href="./">打開日課 →</a></p></section>
<footer>Inkday 日課・<a href="guide.html">使用說明</a>・<a href="privacy.html">隱私權政策</a>・<a href="mailto:chuanchi.shi@dila.edu.tw">聯絡作者</a>・<span>{e(ver)}</span></footer>
</div>
{js}
</body>
</html>
'''

_build_orig = build
def build(root, ver):
    out = _build_orig(root, ver)
    io.open(os.path.join(root, 'iphone.html'), 'w', encoding='utf8').write(iphone_page(ver))
    return out + ['iphone.html']

# ---------- 加到手機主畫面（install.html）：iPhone／Android／電腦，每一步一張示意圖 ----------
def _bar(y=316):  # Safari 下方工具列
    return _r(10, y, 180, 34, '#f1f0ec', 0) + _t(24, y + 22, '‹', 16, 400, '#3b6fd6') + _t(56, y + 22, '›', 16, 400, '#c9c4bc') + _t(100, y + 22, '⬆', 14, 600, '#3b6fd6', 'middle') + _t(140, y + 22, '▢', 14, 400, '#3b6fd6', 'middle') + _t(174, y + 22, '⧉', 13, 400, '#3b6fd6', 'middle')
def _install_steps():
    URL = _r(20, 280, 160, 26, '#e6e4df', 13) + _t(100, 297, 'chuanchishi-cmyk.github.io', 9, 400, '#6b645c', 'middle')
    APP = _r(20, 46, 160, 210, '#fffdfa', 12, '#e2ddd4') + _t(36, 76, '今日', 15, 700) + _r(36, 90, 128, 60, '#f0ece5', 10) + _t(100, 128, '25:00', 20, 700, '#c2704f', 'middle') + _r(36, 160, 128, 14, '#ece9e3', 5) + _r(36, 182, 100, 14, '#ece9e3', 5)
    ios = [
     ('用 Safari 打開日課', '用 iPhone 內建的 Safari 打開日課網址。如果是從 LINE、Instagram 點開的，先點右下角或右上角的「⋯」，選「用 Safari 開啟」。', _phone(APP + URL + _bar(), box=(20, 280, 160, 26))),
     ('點下方的「分享」按鈕', '點畫面下方中間的「分享」按鈕（方框加向上的箭頭）。新版 iOS 如果沒看到，先點網址列旁的「⋯」，再點「分享」。', _phone(APP + URL + _bar(), 100, 333, 15)),
     ('往下滑，點「加入主畫面」', '分享選單打開後往下滑，找到「加入主畫面」（方框裡有一個＋）。', _phone(_r(14, 120, 172, 196, '#f3f2ef', 16) + ''.join(_r(24 + i * 38, 134, 30, 30, ['#9fc4e8', '#a8d3a8', '#e8cf9a', '#e8a0a0'][i], 15) for i in range(4)) + _r(24, 180, 152, 28, '#fff', 8) + _t(36, 199, '拷貝', 11) + _r(24, 214, 152, 28, '#fff', 8) + _t(36, 233, '加入書籤', 11) + _r(24, 248, 152, 28, '#fff', 8) + _t(36, 267, '⊞  加入主畫面', 11, 700), box=(24, 248, 152, 28))),
     ('點右上角的「加入」', '確認名稱是「日課」，點右上角的「加入」。', _phone(_t(24, 52, '取消', 11, 400, '#3b6fd6') + _t(178, 52, '加入', 12, 700, '#3b6fd6', 'end') + _t(100, 76, '加入主畫面', 12, 700, anchor='middle') + _r(20, 90, 160, 56, '#fff', 12, '#e2ddd4') + _r(30, 100, 36, 36, '#c2704f', 9) + _t(78, 116, '日課', 12, 600) + _t(78, 134, 'chuanchishi-cmyk…', 8, 400, '#8a8178'), 162, 48, 14)),
     ('之後從主畫面打開', '主畫面會出現日課的圖示，之後都從這裡打開，就像一般 App：沒有網路也能用，螢幕鎖定照樣響鈴，資料也比較不會被清掉。', _phone(''.join(_r(22 + (i % 4) * 42, 52 + (i // 4) * 50, 32, 32, ['#d9d4cc', '#e2ddd5', '#d5d9d2', '#ddd6d0'][i % 4], 8) for i in range(12) if i != 6) + _r(106, 102, 32, 32, '#c2704f', 8) + _t(122, 146, '日課', 9, 600, anchor='middle'), 122, 118, 22)),
    ]
    CHR = _r(10, 40, 180, 30, '#f1f0ec', 0) + _r(18, 46, 140, 18, '#e6e4df', 9) + _t(28, 59, 'chuanchishi-cmyk.github.io', 8, 400, '#6b645c') + _t(176, 60, '⋮', 16, 700, '#3b3631', 'middle')
    APP2 = _r(20, 80, 160, 170, '#fffdfa', 12, '#e2ddd4') + _t(36, 108, '今日', 15, 700) + _r(36, 120, 128, 56, '#f0ece5', 10) + _t(100, 156, '25:00', 20, 700, '#c2704f', 'middle')
    MENU = _r(70, 64, 118, 170, '#fff', 10, '#ddd8cf') + _t(82, 88, '新分頁', 11) + _t(82, 112, '書籤', 11) + _t(82, 136, '記錄', 11) + _t(82, 160, '安裝應用程式', 11, 700) + _t(82, 184, '設定', 11)
    android = [
     ('用 Chrome 打開日課', '用 Chrome 打開日課網址。從 LINE 點開的話，先點右上角「⋮」，選「用預設瀏覽器開啟」。', _phone(CHR + APP2, box=(18, 46, 140, 18))),
     ('點右上角的「⋮」', '點網址列右邊的三個點「⋮」。', _phone(CHR + APP2, 176, 55, 13)),
     ('點「安裝應用程式」', '選單裡點「安裝應用程式」；有些手機寫的是「加到主畫面」。', _phone(CHR + APP2 + MENU, box=(76, 146, 106, 22))),
     ('按「安裝」', '跳出確認視窗後，按「安裝」。', _phone(_r(20, 120, 160, 110, '#fff', 14, '#ddd8cf') + _r(32, 134, 32, 32, '#c2704f', 8) + _t(72, 155, '安裝應用程式？', 11, 700) + _t(74, 172, '日課', 10, 400, '#8a8178') + _t(124, 212, '取消', 11, 600, '#5f8a74', 'end') + _t(172, 212, '安裝', 11, 700, '#5f8a74', 'end'), 157, 208, 18)),
     ('從主畫面或應用程式清單打開', '主畫面或應用程式清單會出現日課，之後都從這裡打開。', _phone(''.join(_r(22 + (i % 4) * 42, 52 + (i // 4) * 50, 32, 32, ['#d9d4cc', '#e2ddd5', '#d5d9d2', '#ddd6d0'][i % 4], 16) for i in range(12) if i != 5) + _r(64, 102, 32, 32, '#c2704f', 16) + _t(80, 146, '日課', 9, 600, anchor='middle'), 80, 118, 22)),
    ]
    def pc(body, hx=None, hy=None, box=None):
        ring = ''
        if box:
            x, y, w, h = box; ring = f'<rect x="{x-4}" y="{y-4}" width="{w+8}" height="{h+8}" rx="8" fill="none" stroke="#c2704f" stroke-width="2.5"/>'
        elif hx is not None:
            ring = f'<circle cx="{hx}" cy="{hy}" r="14" fill="none" stroke="#c2704f" stroke-width="3"/>'
        return f'<svg viewBox="0 0 320 200" class="ph pc" aria-hidden="true"><rect x="4" y="4" width="312" height="192" rx="12" fill="#fbfaf7" stroke="#cfc8bd" stroke-width="2"/><rect x="4" y="4" width="312" height="30" rx="12" fill="#efede8"/>{_r(16, 12, 230, 16, "#fff", 8)}{_t(26, 24, "chuanchishi-cmyk.github.io/daily-practice", 8, 400, "#6b645c")}{body}{ring}</svg>'
    pcs = [
     ('用 Chrome 或 Edge 打開日課', '在電腦上用 Chrome 或 Edge 打開日課網址。', pc(_r(20, 48, 280, 130, '#fffdfa', 10, '#e2ddd4') + _t(36, 76, '今日', 15, 700), box=(16, 12, 230, 16))),
     ('點網址列右側的「安裝」圖示', '網址列最右邊會出現一個小圖示（螢幕加向下箭頭），點它。', pc(_t(232, 25, '⇩', 12, 700, '#3b6fd6', 'middle') + _r(20, 48, 280, 130, '#fffdfa', 10, '#e2ddd4'), 232, 20)),
     ('按「安裝」', '跳出視窗後按「安裝」。日課會變成獨立視窗的 App，也會出現在桌面或開始選單。', pc(_r(150, 40, 150, 80, '#fff', 10, '#ddd8cf') + _t(164, 64, '要安裝應用程式嗎？', 11, 700) + _t(164, 82, '日課', 10, 400, '#8a8178') + _r(240, 94, 48, 20, '#3b6fd6', 10) + _t(264, 108, '安裝', 10, 700, '#fff', 'middle'), box=(240, 94, 48, 20))),
    ]
    return ios, android, pcs

def install_page(ver):
    e = H.escape
    ios, android, pcs = _install_steps()
    def ol(S): return '<ol class="sts">' + ''.join(f'<li class="st"><div class="stx"><span class="no">{i}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>{svg}</li>' for i, (t, d, svg) in enumerate(S, 1)) + '</ol>'
    extra = '''
ol.sts{list-style:none;margin:0;padding:0;display:grid}
.st{display:grid;grid-template-columns:minmax(0,1fr) 170px;gap:32px;align-items:center;border-top:1px solid var(--line);padding:28px 0}
.st:first-child{border-top:0;padding-top:4px}
.stx h3{font-size:19px;margin:10px 0 6px}.stx p{margin:0;color:var(--muted)}
.no{display:inline-grid;place-items:center;width:32px;height:32px;border-radius:50%;border:1px solid var(--accent);color:var(--accent);font-family:var(--serif);font-weight:600}
.ph{width:170px;height:auto;display:block}.ph.pc{width:260px}#pc .st{grid-template-columns:minmax(0,1fr) 260px}
.tabs{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 28px}
.tabs a{border:1px solid var(--line);background:var(--surface);color:var(--ink);border-radius:6px;padding:9px 18px;text-decoration:none;font-weight:600;min-height:44px;display:inline-flex;align-items:center}
.tabs a[aria-current]{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.pane{display:none}.pane.on{display:block}
@media (max-width:620px){.st,#pc .st{grid-template-columns:1fr}.ph{width:min(62%,200px);justify-self:center}.ph.pc{width:100%}}
'''
    js = '''<script>(function(){var ua=navigator.userAgent,def=/iPhone|iPad|iPod/.test(ua)||(/Macintosh/.test(ua)&&navigator.maxTouchPoints>1)?'ios':/Android/.test(ua)?'android':'pc';
function show(id){document.querySelectorAll('.pane').forEach(function(p){p.classList.toggle('on',p.id===id)});document.querySelectorAll('.tabs a').forEach(function(a){if(a.getAttribute('href')==='#'+id)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')})}
var h=location.hash.slice(1);show(['ios','android','pc'].indexOf(h)>=0?h:def);addEventListener('hashchange',function(){var h=location.hash.slice(1);if(['ios','android','pc'].indexOf(h)>=0)show(h)})})();</script>'''
    ld = {"@context": "https://schema.org", "@type": "HowTo", "name": "把 Inkday 日課加到手機主畫面，變成 App", "inLanguage": "zh-Hant", "url": BASE + 'install.html',
          "step": [{"@type": "HowToStep", "position": i, "name": t, "text": d} for i, (t, d, _) in enumerate(ios, 1)]}
    nav = ''.join(f'<a href="{h}">{e(n)}</a>' for h, n in ZH_NAV)
    return f'''<!doctype html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>把日課加到手機主畫面，變成 App：圖文教學｜Inkday 日課</title>
<meta name="description" content="三十秒把 Inkday 日課加到 iPhone、Android 手機主畫面或電腦，就像一般 App：免下載、離線也能用、螢幕鎖定照樣響鈴。每一步都有示意圖。">
<link rel="canonical" href="{BASE}install.html">
<meta property="og:title" content="把日課加到手機主畫面，變成 App：圖文教學">
<meta property="og:image" content="{BASE}icon-512.png">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace('<', '\\u003c')}</script>
{FONTS}
<style>{CSS}{extra}</style>
{GC}
</head>
<body>
<div class="wrap">
<nav class="top"><a class="brand" href="./"><img src="icon-192.png" alt="" width="30" height="30">Inkday 日課</a><span class="links">{nav}</span></nav>
<div class="hero" style="display:block;padding-bottom:0"><h1>把日課加到主畫面，<br>變成一個 App</h1>
<p class="lead" style="margin:0">不用到 App Store 下載，三十秒就好。加到主畫面之後：沒有網路也能用、螢幕鎖定照樣響鈴，資料也比較不會被瀏覽器清掉。</p></div>
<section style="padding-top:48px">
<div class="tabs" role="tablist"><a href="#ios">iPhone／iPad</a><a href="#android">Android</a><a href="#pc">電腦</a></div>
<div class="pane" id="ios">{ol(ios)}</div>
<div class="pane" id="android">{ol(android)}</div>
<div class="pane" id="pc">{ol(pcs)}<p class="note">Mac 的 Safari：上方選單「檔案」→「加入 Dock」。不想安裝的話，加入書籤也可以。</p></div>
</section>
<section id="faq"><h2>常見問題</h2>
<details><summary>為什麼要加到主畫面？</summary><p>從主畫面打開的日課像一般 App：全螢幕、沒有網路也能記錄、螢幕鎖定時番茄鐘照樣響。iPhone 的 Safari 會清掉 7 天沒開的網站資料，主畫面的 App 不會。</p></details>
<details><summary>加到主畫面後，之前的紀錄不見了？</summary><p>iPhone 會把 Safari 和主畫面 App 的資料分開存放。先在 Safari 打開的日課「設定 → 資料保護」按「下載備份檔」，再到主畫面的日課按「從備份還原」。</p></details>
<details><summary>從 LINE 或 Instagram 打開，找不到「加入主畫面」？</summary><p>App 裡的瀏覽器不能加到主畫面。先點「⋯」選「用 Safari 開啟」（Android 選「用預設瀏覽器開啟」），再照上面的步驟。</p></details>
<details><summary>要怎麼刪除？</summary><p>和一般 App 一樣，長按主畫面上的日課圖示，選「移除 App」或「解除安裝」。刪除前記得先下載備份檔。</p></details>
</section>
<section class="go"><a class="next" href="iphone.html"><span class="nx"><small>下一站</small><b>iPhone 一鍵開始</b><span>再做一個主畫面按鈕，一按就開始專注。</span></span><i aria-hidden="true">→</i></a>
<p style="text-align:center;margin:40px 0 0"><a class="cta" href="./">打開日課 →</a></p></section>
<footer>Inkday 日課・<a href="guide.html">使用說明</a>・<a href="iphone.html">iPhone 一鍵開始</a>・<a href="privacy.html">隱私權政策</a>・<a href="mailto:chuanchi.shi@dila.edu.tw">聯絡作者</a>・<span>{e(ver)}</span></footer>
</div>
{js}
</body>
</html>
'''

_build_orig2 = build
def build(root, ver):
    out = _build_orig2(root, ver)
    io.open(os.path.join(root, 'install.html'), 'w', encoding='utf8').write(install_page(ver))
    return out + ['install.html']

# 教學頁的英文、越南文版（tools/landing_i18n.py）
import landing_i18n
_build_orig3 = build
def build(root, ver):
    out = _build_orig3(root, ver)
    for f in ['iphone.html', 'install.html']:
        zh = io.open(os.path.join(root, f), encoding='utf8').read()
        for lang in ['en', 'vi']:
            g = f.replace('.html', f'-{lang}.html')
            io.open(os.path.join(root, g), 'w', encoding='utf8').write(landing_i18n.localize(zh, lang, f))
            out.append(g)
    # en.html / vi.html 頁尾連到同語言的教學頁
    for lang, a, b in [('en', 'Add to home screen', 'iPhone one-tap start'), ('vi', 'Thêm vào màn hình chính', 'Bắt đầu một chạm trên iPhone')]:
        fp = os.path.join(root, f'{lang}.html')
        h = io.open(fp, encoding='utf8').read()
        if f'install-{lang}.html' not in h:
            h = h.replace('<a href="privacy.html">', f'<a href="install-{lang}.html">{a}</a>・<a href="iphone-{lang}.html">{b}</a>・<a href="privacy.html">', 1)
            io.open(fp, 'w', encoding='utf8').write(h)

    # 教學頁（中英越）互相宣告 hreflang，讓 Google 依語言顯示對的那一頁
    import re as _re
    for f in ['iphone', 'install']:
        alt = ''.join(f'<link rel="alternate" hreflang="{hl}" href="{BASE}{f}{suf}.html">\n' for hl, suf in [('zh-Hant', ''), ('en', '-en'), ('vi', '-vi')]) + f'<link rel="alternate" hreflang="x-default" href="{BASE}{f}.html">'
        for suf in ['', '-en', '-vi']:
            fp = os.path.join(root, f + suf + '.html'); h = io.open(fp, encoding='utf8').read()
            if 'hreflang' not in h:
                h = _re.sub(r'(<link rel="canonical"[^>]*>)', lambda m: m.group(1) + '\n' + alt, h, count=1)
                io.open(fp, 'w', encoding='utf8').write(h)
    return out
