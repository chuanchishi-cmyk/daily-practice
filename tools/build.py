# 由 src/studydesk.html（Artifact 版原始碼）產生 GitHub Pages 用的 index.html
# 用法：在 repo 根目錄執行  python3 tools/build.py
import io,os,shutil
BASE='https://chuanchishi-cmyk.github.io/daily-practice/'
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC=os.path.join(ROOT,'src','studydesk.html')
s=io.open(SRC,encoding='utf8').read()
body=s.replace("const STANDALONE=false;","const STANDALONE=true;")
head='''<!doctype html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<script>(function(){var L="zh";try{L=JSON.parse(localStorage.getItem("sd-lang"))||"zh"}catch(e){}if(L!=="en"&&L!=="vi")L="zh";window.APPLANG=L==="zh"?"zh":"en";window.APPLOC=L;if(L!=="zh"){document.documentElement.lang=L;document.write('<script src="i18n-'+L+'.js?v=44"><\\/script>')}})();</script>
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="description" content="Inkday 日課（Daily practice）：免費的生產力工具，番茄鐘、備考計畫與考試倒數、習慣追蹤，加上日常覺察、禪修計時與隨二十四節氣變換的四季底色。免下載、免註冊，加到手機主畫面就是 App，資料只存在你的瀏覽器。">
<meta name="theme-color" content="#f6f3ee" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#1c1a17" media="(prefers-color-scheme: dark)">
<meta property="og:title" content="Inkday 日課｜番茄鐘・讀書計畫・習慣追蹤">
<meta property="og:description" content="番茄鐘、論文地圖、覺察日記與靜心。免下載、免註冊，加到手機主畫面就是 App。">
<meta name="robots" content="max-image-preview:large">
<meta property="og:image" content="https://chuanchishi-cmyk.github.io/daily-practice/img/og-home.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta property="og:url" content="https://chuanchishi-cmyk.github.io/daily-practice/">
<meta name="google-site-verification" content="-Bll2sHb96rgkMB_by2s3tlGC8hrQsXs97dnOnlehzA">
<link rel="canonical" href="https://chuanchishi-cmyk.github.io/daily-practice/">
<link rel="alternate" hreflang="zh-Hant" href="https://chuanchishi-cmyk.github.io/daily-practice/">
<link rel="alternate" hreflang="en" href="https://chuanchishi-cmyk.github.io/daily-practice/en.html">
<link rel="alternate" hreflang="vi" href="https://chuanchishi-cmyk.github.io/daily-practice/vi.html">
<link rel="alternate" hreflang="x-default" href="https://chuanchishi-cmyk.github.io/daily-practice/">
<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebApplication","name":"Inkday 日課","alternateName":["Inkday","日課","Daily Practice"],"url":"https://chuanchishi-cmyk.github.io/daily-practice/","description":"免下載、免註冊的每日練習工作台：番茄鐘與讀書計時、月曆與統計、計畫地圖、覺察日記、靜心計時與每日小語。加到手機主畫面就是 App，資料只存在你的瀏覽器。","applicationCategory":"ProductivityApplication","operatingSystem":"iOS, Android, Windows, macOS, Linux（網頁瀏覽器）","browserRequirements":"需要支援 JavaScript 的現代瀏覽器","inLanguage":["zh-Hant","en","vi"],"isAccessibleForFree":true,"offers":{"@type":"Offer","price":"0","priceCurrency":"TWD"},"image":"https://chuanchishi-cmyk.github.io/daily-practice/icon-512.png","featureList":["番茄鐘與白噪音","讀書與工作計時","月曆與統計","計畫地圖","覺察日記","靜心計時","今日收尾","iPhone 捷徑一鍵開始"]}</script>
<meta property="og:type" content="website">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">
<link rel="icon" type="image/png" sizes="192x192" href="icon-192.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="日課">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<script>if('serviceWorker' in navigator&&/^https?:/.test(location.protocol)){var hadSW=!!navigator.serviceWorker.controller;addEventListener('load',function(){navigator.serviceWorker.register('sw.js',{updateViaCache:'none'}).then(function(r){document.addEventListener('visibilitychange',function(){if(!document.hidden)r.update().catch(function(){})});setInterval(function(){r.update().catch(function(){})},36e5)}).catch(function(){})});navigator.serviceWorker.addEventListener('controllerchange',function(){if(hadSW){try{sessionStorage.setItem('sd-updated','1')}catch(e){}var a=document.activeElement;if(!a||!/INPUT|TEXTAREA|SELECT/.test(a.tagName))location.reload()}})}</script>
<style>:root{color-scheme:light}body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>
<script>/* 匿名造訪統計（GoatCounter，不用 cookie）：只在網站版計數，只送頁面路徑，不送網址參數與 # 後面的內容，也不碰日課資料 */if(location.hostname.endsWith('.github.io')){window.goatcounter={path:function(){return location.pathname}};var gcS=document.createElement('script');gcS.async=true;gcS.src='https://gc.zgo.at/count.js';gcS.setAttribute('data-goatcounter','https://lientien.goatcounter.com/count');document.head.appendChild(gcS)}</script>
'''
te=body.index('</title>')+len('</title>')
body=body.replace('<title>日課</title>','<title>Inkday 日課｜番茄鐘・讀書計畫・習慣追蹤</title>',1)
te=body.index('</title>')+len('</title>')
out=head+body[:te]+'\n</head>\n<body>\n'+body[te:]+'\n</body>\n</html>\n'
io.open(os.path.join(ROOT,'index.html'),'w',encoding='utf8').write(out)
# guide.html：版本與「最近更新」跟著 CHANGELOG 自動更新
import re,html as H
ver=re.search(r"const APP_VER='([^']*)'",s).group(1)
cl=s[s.index('const CHANGELOG=['):]
items=re.findall(r"\{d:'(\d{4}-\d\d-\d\d)',lv:'(major)',t:'([^']*)'(?:,g:'([^']*)')?\}",cl[:cl.index('];')])[:4]
for d,lv,t,gl in items:
  if not gl: print('提醒：重要更新缺少使用說明的一句話（g:）→',t[:30])
def short(t):
  x=re.split('[；。]',t)[0]
  return x if len(x)<=70 else x[:x.rfind('、',0,70)]+'等'

GP=os.path.join(ROOT,'guide.html');g=io.open(GP,encoding='utf8').read()
li=''.join('\n    <li>%s</li>'%H.escape(gl or short(t)) for d,lv,t,gl in items)+'\n  '
g=re.sub(r'<!--AUTO-NEWS-->.*?<!--/AUTO-NEWS-->','<!--AUTO-NEWS-->'+li+'<!--/AUTO-NEWS-->',g,flags=re.S)
g=re.sub(r'<!--AUTO-VER-->.*?<!--/AUTO-VER-->','<!--AUTO-VER-->版本 '+ver+'<!--/AUTO-VER-->',g,flags=re.S)
# guide.html：功能一覽跟著 src 的 GUIDE_FEAT 與 CHANGELOG 自動更新（每項附最近 60 天新增的一則）
import json,datetime
gf=json.loads(re.search(r"const GUIDE_FEAT=(\[.*?\]);\n",s).group(1))
allc=re.findall(r"\{d:'(\d{4}-\d\d-\d\d)',lv:'(major|minor)',t:'([^']*)'\}",cl[:cl.index('];')])
lim=(datetime.date.fromisoformat(ver[:10].replace('.','-'))-datetime.timedelta(days=60)).isoformat() if re.match(r'\d{4}\.\d\d\.\d\d',ver) else ''
def recent(f):
  for d,lv,t in allc:
    if d>=lim and any(k in re.split('[，：（]',t)[0] for k in f['kw']):
      i=t.find('：');body=t[i+1:] if 0<=i<=8 else t
      x=re.split('[，；：（]',body)[0];x=x.split('、')[0] if len(x)>24 else x
      return ''  # 使用說明只放使用者需要知道的：不列各功能的最近變動
  return ''
fl='\n  <ul class="feat">'+''.join('\n    <li><b>%s</b><span>%s</span>%s</li>'%(H.escape(f['n']),H.escape(f['d']),recent(f)) for f in gf)+'\n  </ul>\n  '
g=re.sub(r'<!--AUTO-FEAT-->.*?<!--/AUTO-FEAT-->','<!--AUTO-FEAT-->'+fl+'<!--/AUTO-FEAT-->',g,flags=re.S)
io.open(GP,'w',encoding='utf8').write(g)
print('built')

# sitemap.xml：三個公開頁面，lastmod 用今天（每次發版都會更新）
import datetime
_d=datetime.date.today().isoformat()
# 主題介紹頁（tools/landing.py）
import sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import landing
_lp=landing.build(ROOT,'版本 '+ver)
_u=[('',1.0,'weekly')]+[(f,0.9,'monthly') for f in _lp]+[('guide.html',0.8,'weekly'),('guide-en.html',0.6,'monthly'),('guide-vi.html',0.6,'monthly'),('privacy.html',0.3,'yearly')]
# 圖片也列進 sitemap（image 擴充），讓 Google 圖片搜尋找到各頁的高解析截圖
_img={'':[('img/inkday-pomodoro-timer.webp','Inkday 日課的番茄鐘')]}
for _p in landing.PAGES:
  _l=[_p['shot']]+([_p['duo'][2]] if _p['duo'][2][0]!=_p['shot'][0] else [])
  _img[_p['file']]=[(a,c) for a,c in _l]
def _imgx(u):
  return ''.join(f'<image:image><image:loc>{BASE}{a}</image:loc><image:caption>{H.escape(c)}</image:caption></image:image>' for a,c in _img.get(u,[]))
io.open(os.path.join(ROOT,'sitemap.xml'),'w',encoding='utf8').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'+''.join(f'  <url><loc>{BASE}{u}</loc><lastmod>{_d}</lastmod><changefreq>{f}</changefreq><priority>{p}</priority>{_imgx(u)}</url>\n' for u,p,f in _u)+'</urlset>\n')
