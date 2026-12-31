#!/usr/bin/env python3
"""Generate en14.tsv / vi15.tsv: patterns for dynamic sentences (template strings with numbers / names)."""
import os
W=os.path.dirname(os.path.abspath(__file__))+'/'
P=[]
def p(rx,en,vi):P.append((rx,en,vi))
# Today page / coach
p(r'另外還有 (\d+) 則，在下面。','$1 more below.','Còn $1 mục nữa ở bên dưới.')
p(r'^還有 (\d+) 則$','$1 more','Còn $1 mục')
p(r'停了 (\d+) 天，重新開始本身就是一種能力。先挑三件事裡最小的那件，做兩分鐘。','It’s been $1 days — starting again is a skill in itself. Pick the smallest of your three things and give it two minutes.','Đã dừng $1 ngày — bắt đầu lại tự nó đã là một năng lực. Chọn việc nhỏ nhất trong ba việc và làm hai phút.')
p(r'隔了 (\d+) 天，不用一次補回來。先答應自己專注兩分鐘：打開書、寫下第一行，時間到想停就停。','It’s been $1 days — no need to make it all up at once. Promise yourself two minutes of focus: open the book, write the first line, and stop when time’s up if you like.','Đã $1 ngày rồi, không cần bù lại một lần. Hãy hứa với mình tập trung hai phút: mở sách, viết dòng đầu tiên, hết giờ muốn dừng thì dừng.')
p(r'隔了 (\d+) 天，重新開始也是一種能力。先做最小的一步(?:：(.+?))?。','It’s been $1 days — starting again is a skill too. Take the smallest step first: $2.','Đã $1 ngày — bắt đầu lại cũng là một năng lực. Làm bước nhỏ nhất trước: $2.')
p(r'已經 (\d+) 天沒做了，沒關係，今天做最小版就好(?:：(.+?))?。','It’s been $1 days — that’s okay. Just the smallest version today: $2.','Đã $1 ngày chưa làm, không sao, hôm nay làm bản nhỏ nhất thôi: $2.')
p(r'(Take the smallest step first|Just the smallest version today): \.','$1.','$1.')
p(r'(Làm bước nhỏ nhất trước|hôm nay làm bản nhỏ nhất thôi): \.','$1.','$1.')
p(r'已經 (\d+) 天了，這慢慢成了你的一部分。','$1 days now — it’s slowly becoming part of you.','Đã $1 ngày rồi, điều này dần trở thành một phần của bạn.')
p(r'^(\d+) 天，不知不覺走了好遠。','$1 days — you’ve come a long way without noticing.','$1 ngày, bất giác đã đi xa lắm rồi.')
p(r'連續 (\d+) 天，習慣正在成形。','$1 days in a row — the habit is taking shape.','$1 ngày liên tiếp, thói quen đang hình thành.')
p(r'^(\d+) 天了，節奏穩下來了。','$1 days — your rhythm has settled.','$1 ngày rồi, nhịp đã ổn định.')
p(r'連續 (\d+) 天，好的開始。','$1 days in a row — a good start.','$1 ngày liên tiếp, khởi đầu tốt.')
p(r'第 (\d+) 天，繼續保持這個步調。','Day $1 — keep this pace.','Ngày thứ $1, hãy giữ nhịp này.')
p(r'連續 (\d+) 天，今天也接上吧。','$1 days in a row — keep it going today.','$1 ngày liên tiếp, hôm nay nối tiếp nhé.')
p(r'已經 (\d+) 天，今天的這一票還沒投。','$1 days so far — today’s vote isn’t cast yet.','Đã $1 ngày, lá phiếu hôm nay chưa bỏ.')
p(r'又為「(.+?)」投了一票（本月第 (\d+) 次）','Another vote for “$1” ($2 this month)','Thêm một phiếu cho “$1” (lần thứ $2 trong tháng)')
p(r'最小版也算一票：又為「(.+?)」投了一票','The smallest version counts too: another vote for “$1”','Bản nhỏ nhất cũng tính một phiếu: thêm một phiếu cho “$1”')
p(r'再 (.+?) 就到目標了。','$1 more to reach your goal.','Thêm $1 nữa là đạt mục tiêu.')
p(r'近五週 (\d+) 天・休一天不算中斷','$1 days in the last five weeks · a one-day rest doesn’t break it','$1 ngày trong năm tuần gần đây · nghỉ một ngày không tính là gián đoạn')
p(r'現在是你的高峰時段（(.+?)），適合做最需要專注的事。','You’re in your peak hours now ($1) — a good time for your most focused work.','Bây giờ là khung giờ cao điểm của bạn ($1), hợp để làm việc cần tập trung nhất.')
p(r'你的高峰在(.+?)，把最重要的事留給那段時間。','Your peak is $1 — save the most important thing for then.','Cao điểm của bạn là $1, hãy để việc quan trọng nhất cho lúc đó.')
p(r'今天已經專注 (.+?)，三件事也都完成了，節奏很好。','You’ve focused $1 today and finished all three things — a good rhythm.','Hôm nay đã tập trung $1 và xong cả ba việc — nhịp rất tốt.')
p(r'今天已經專注 (.+?)，節奏很好。','You’ve focused $1 today — a good rhythm.','Hôm nay đã tập trung $1 — nhịp rất tốt.')
p(r'今天累積了 (.+?)，再一顆番茄可以，停在這裡也很好。','$1 so far today — one more pomodoro is fine, and stopping here is fine too.','Hôm nay đã tích lũy $1 — thêm một Pomodoro cũng được, dừng ở đây cũng tốt.')
p(r'三件事完成了 (\d+) 件。沒完成的，可以想想是時間不夠，還是它其實沒那麼急。','$1 of your three things done. For the rest, ask yourself: was it time, or was it not that urgent after all?','Đã xong $1 trong ba việc. Việc chưa xong, thử nghĩ xem là do thiếu thời gian, hay thật ra nó không gấp đến thế.')
p(r'三件事完成了 (\d+) 件，下一件先挑最小的那一步。','$1 of your three things done — for the next, start with the smallest step.','Đã xong $1 trong ba việc — việc tiếp theo, hãy bắt đầu từ bước nhỏ nhất.')
p(r'有空檔時，可以推進「(.+?)」的一小步：(.+?)。','When you have a gap, you could move “$1” forward a little: $2.','Khi rảnh, có thể đẩy “$1” thêm một bước nhỏ: $2.')
p(r'「(.+?)」的下一步：(.+?)。','Next step for “$1”: $2.','Bước tiếp theo của “$1”: $2.')
p(r'離「(.+?)」還有 (\d+) 天，今天做一點，就近一點。','$2 days until “$1” — a little today brings it a little closer.','Còn $2 ngày đến “$1” — hôm nay làm một chút là gần thêm một chút.')
p(r'「(.+?)」倒數 (\d+) 天，把最重要的一件排進精神最好的時段。','“$1” in $2 days — put the most important task in your best-energy hours.','“$1” còn $2 ngày — xếp việc quan trọng nhất vào lúc bạn tỉnh táo nhất.')
p(r'「(.+?)」已經延了 (\d+) 天，要不要拆成更小的一步，或換個時間做？','“$1” has been carried over for $2 days. Break it into a smaller step, or try another time?','“$1” đã bị dời $2 ngày. Chia thành bước nhỏ hơn, hay đổi sang lúc khác?')
p(r'今天心裡有些(.+?)，謝謝你願意看見它。','A little $1 today — thank you for being willing to notice it.','Hôm nay lòng có chút $1, cảm ơn bạn đã chịu nhìn thấy nó.')
p(r'留意一下，是什麼讓你感到(.+?)，之後可以再創造。','Notice what made you feel $1 — you can create it again.','Hãy để ý điều gì khiến bạn thấy $1, sau này có thể tạo lại.')
p(r'今天做到了 (\d+) 件事，每一件都算數。','You did $1 things today — every one counts.','Hôm nay bạn đã làm được $1 việc, việc nào cũng đáng kể.')
p(r'昨晚只睡了 (.+?) 小時，精力偏低很自然，今晚試著早點休息。','Only $1 h of sleep last night — low energy is natural. Try to rest earlier tonight.','Đêm qua chỉ ngủ $1 giờ, năng lượng thấp là tự nhiên, tối nay thử nghỉ sớm hơn.')
p(r'番茄鐘換成 (\d+) 分鐘了，比較接近你一次能專注的長度。','Your pomodoro is now $1 min — closer to how long you can focus in one go.','Pomodoro đã đổi thành $1 phút, gần hơn với khoảng thời gian bạn tập trung được mỗi lần.')
p(r'最近的專案還有 (\d+) 天到期','Nearest project due in $1 days','Dự án gần nhất còn $1 ngày đến hạn')
p(r'今天 (\d+) 次・','Today: $1 sessions · ','Hôm nay $1 lần · ')
p(r'^(\d+) 次・(.+?) 分鐘・平均安住 ','$1 sessions · $2 min · avg settledness ','$1 lần · $2 phút · độ an trú TB ')
p(r'精力 4–5 分的日子平均專注 (.+?) 分，1–2 分的日子 (.+?) 分。','On days with energy 4–5, average focus was $1 min; on days with 1–2, $2 min.','Những ngày năng lượng 4–5, tập trung trung bình $1 phút; những ngày 1–2, $2 phút.')
p(r'心境 4–5 分的日子平均 (.+?) 分，1–2 分的日子 (.+?) 分。','On days with mood 4–5, the average was $1 min; on days with 1–2, $2 min.','Những ngày tâm trạng 4–5, trung bình $1 phút; những ngày 1–2, $2 phút.')
p(r'更早的更新（(\d+)）','Earlier updates ($1)','Cập nhật trước đó ($1)')
p(r'再過 1 天是','Tomorrow: ','Ngày mai là ')
p(r'再過 (\d+) 天是','In $1 days: ','Còn $1 ngày nữa là ')
NUM=['一','二','三','四','五','六','七','八','九']
EN=['first','second','third','fourth','fifth','sixth','seventh','eighth','ninth']
for i,c in enumerate(NUM):
    p(r'今天進入'+c+r'九。從冬至起的 (\d+) 天裡，你有 (\d+) 天在練習，消寒圖已畫了 (\d+)／81 瓣。',
      'Today begins the '+EN[i]+' nine. Of the $1 days since the winter solstice you practised on $2; $3/81 petals painted.',
      'Hôm nay bắt đầu chặng chín ngày thứ '+str(i+1)+'. Trong $1 ngày kể từ Đông chí, bạn đã luyện tập $2 ngày; đã tô $3/81 cánh hoa.')
    p(r'今天進入'+c+r'九。從今天起，每練習一天，就在消寒圖上畫一瓣。',
      'Today begins the '+EN[i]+' nine. From today, each day you practise paints one petal on the chart.',
      'Hôm nay bắt đầu chặng chín ngày thứ '+str(i+1)+'. Từ hôm nay, mỗi ngày bạn tập sẽ tô một cánh hoa trên bảng.')
p(r'你平日睡得比休假日少，休假日多睡的有一部分是補眠，所以睡眠中點往前校正了約 (\d+) 分鐘（原本是 (\d+:\d+)）。',
  'You sleep less on workdays than on days off, so part of your extra sleep on days off is catching up; your sleep midpoint has been corrected about $1 minutes earlier (it was $2).',
  'Ngày thường bạn ngủ ít hơn ngày nghỉ, nên một phần giấc ngủ thêm vào ngày nghỉ là ngủ bù; điểm giữa giấc ngủ đã được hiệu chỉnh sớm hơn khoảng $1 phút (ban đầu là $2).')
# meetings / deadlines
p(r'和(.+?)的會談結束了（(.+?)）。趁記憶清楚，花五分鐘記下重點和下一步。','Your meeting with $1 has ended ($2). While it’s fresh, take five minutes to note the key points and next steps.','Buổi gặp với $1 đã kết thúc ($2). Khi còn nhớ rõ, dành năm phút ghi lại điểm chính và bước tiếp theo.')
p(r'和(.+?)的會談（(.+?)）結束了','Meeting with $1 ($2) has ended','Buổi gặp với $1 ($2) đã kết thúc')
p(r'「(.+?)」報名到 (.+?)，還有 (\d+) 天。報名後，到(.+?)取消「還沒報名」。','“$1”: registration closes $2, $3 days left. Once registered, untick “Not registered yet” in $4.','“$1”: hạn đăng ký $2, còn $3 ngày. Sau khi đăng ký, vào $4 bỏ chọn “Chưa đăng ký”.')
p(r'「(.+?)」今天是報名的最後一天。','“$1”: today is the last day to register.','“$1”: hôm nay là ngày cuối cùng để đăng ký.')
p(r'「(.+?)」的報名日（(.+?)）已過，確認一下有沒有報到名。','Registration for “$1” closed ($2) — check that you registered.','Hạn đăng ký “$1” ($2) đã qua — kiểm tra xem bạn đã đăng ký chưa.')
p(r'通話 (\d+) 分鐘，記下來電內容時會一起存','Call: $1 min — saved together when you note the call','Cuộc gọi $1 phút — sẽ được lưu cùng khi ghi nội dung cuộc gọi')
p(r'休息 (\d+) 分鐘，番茄鐘開始倒數','Rest $1 min — the pomodoro countdown has started','Nghỉ $1 phút, Pomodoro bắt đầu đếm ngược')
p(r'^休息 (\d+) 分鐘$','Rest $1 min','Nghỉ $1 phút')
p(r'訂正 (.+?) 分鐘，已記錄','Corrected to $1 min — logged','Đã sửa thành $1 phút, đã ghi lại')
# projects
p(r'完成 (\d+) / (\d+) (.+?)・每格一(.+?)，點一下打開','$1 / $2 done · one cell per $4 — tap to open','Xong $1 / $2 · mỗi ô là một $4, chạm để mở')
p(r'每個(.+?)：(.+?)・順序不拘，做到哪勾到哪','Each $1: $2 · any order — tick as you go','Mỗi $1: $2 · không cần theo thứ tự — làm đến đâu đánh dấu đến đó')
p(r'每個(.+?)的循環','Steps for each $1','Các bước cho mỗi $1')
p(r'個單元','unit','đơn vị')
p(r'計畫「(.+?)」(.*?)・(\d+) 個階段、(\d+) 個步驟','Plan “$1”$2 · $3 phases, $4 steps','Kế hoạch “$1”$2 · $3 giai đoạn, $4 bước')
p(r'原本是 (.+?)，會改成新的日期','Currently $1 — will change to the new date','Hiện là $1, sẽ đổi sang ngày mới')
p(r'這天已經寫了 (\d+) 件，只會補上 (\d+) 件','This day already has $1 — only $2 will be added','Ngày này đã có $1 mục, chỉ thêm $2 mục')
p(r'已匯入 (\d+) 項','Imported $1 items','Đã nhập $1 mục')
p(r'匯入 (\d+) 項','Import $1 items','Nhập $1 mục')
p(r'第 (\d+) / (\d+) 頁','Page $1 / $2','Trang $1 / $2')
# exam / training
p(r'・近 (\d+) 次平均錯 ?','· last $1: avg. wrong ','· $1 lần gần nhất: sai TB ')
p(r'^(\s*)題，目標 (.+?) 題內，還差 (.+?) 題$','$1, goal ≤ $2 — $3 to go','$1 câu, mục tiêu ≤ $2 — còn $3')
p(r'^(\s*)題，在目標（(.+?) 題）內$','$1 — within goal ($2)','$1 câu — trong mục tiêu ($2)')
p(r'最新一次（(.+?)）','Latest ($1) ','Lần gần nhất ($1) ')
p(r'，離目標 (.+?) 還差 (.+)',', $2 short of target $1',', còn thiếu $2 so với mục tiêu $1')
p(r'，已在目標（(.+?)）內',', at target ($1)',', đã đạt mục tiêu ($1)')
p(r'・練習 (\d+) 組，共 ','· $1 sets, total ','· $1 hiệp, tổng ')
p(r'・約 (\d+) 分鐘・(\d+) 組',' · about $1 min · $2 sets',' · khoảng $1 phút · $2 hiệp')
p(r'第 (\d+) ?/ ?(\d+) 組','Set $1/$2','Hiệp $1/$2')
p(r'剩 (\d+) 秒・','$1 s left · ','Còn $1 giây · ')
p(r'^(\d+) 步$','$1 steps','$1 bước')
p(r'完成「(.+?)」・(.+?) 分鐘','Completed “$1” · $2 min','Đã xong “$1” · $2 phút')
p(r'^分・(\d+) 天$','min · $1 days','phút · $1 ngày')
# sleep
p(r'^(\s*)起・睡得 (\d) 分$','$1up · sleep $2/5','$1dậy · ngủ $2/5')
p(r'^(\s*)起$','$1up','$1dậy')
p(r'^(\s*)睡、(\s*)$','$1asleep,$2','$1ngủ,$2')
p(r'小實驗・第 (\d+) 天','Mini experiment · Day $1','Thử nghiệm nhỏ · Ngày $1')
p(r'今天也在 (.+?) 左右起床了嗎？起床時間是整個節奏的錨。','Did you get up around $1 today too? Your wake time anchors the whole rhythm.','Hôm nay bạn cũng dậy khoảng $1 chứ? Giờ thức dậy là mỏ neo của cả nhịp sinh hoạt.')
p(r'今晚的目標：(.+?) 前上床。','Tonight’s goal: in bed by $1.','Mục tiêu tối nay: lên giường trước $1.')
p(r'最近起床時間的變動約 (\d+) 分鐘，先把起床時間固定下來。','Your wake time has varied by about $1 min lately — settle your wake time first.','Gần đây giờ dậy dao động khoảng $1 phút, trước hết hãy cố định giờ dậy.')
p(r'最近平均睡 (.+?) 小時，先試著早一點上床。','You’ve averaged $1 h of sleep lately — try going to bed a little earlier first.','Gần đây ngủ trung bình $1 giờ, trước hết thử lên giường sớm hơn một chút.')
p(r'已經過了你預定的睡覺時間（(.+?)），畫面先調暗了。','It’s past your planned bedtime ($1), so the screen has been dimmed.','Đã qua giờ ngủ dự định của bạn ($1), màn hình đã được làm tối.')
p(r'再 (\d+) 分鐘就是你預定的睡覺時間（(.+?)）','$1 min until your planned bedtime ($2)','Còn $1 phút nữa là đến giờ ngủ dự định ($2)')
p(r'再一小時就是你預定的睡覺時間（(.+?)），可以開始收工了。','An hour until your planned bedtime ($1) — time to start winding down.','Còn một giờ nữa là đến giờ ngủ dự định ($1), có thể bắt đầu thu xếp rồi.')
p(r'記了 (\d+) 晚，平均睡 (.+?) 小時(?:，睡眠品質 (.+?) 分)?；入睡時間的變動約 (\d+) 分鐘。','$1 nights logged: average $2 h of sleep (quality $3); bedtime varied by about $4 min. ','Đã ghi $1 đêm: ngủ trung bình $2 giờ (chất lượng $3); giờ ngủ dao động khoảng $4 phút. ')
p(r' \(quality \)','',''); p(r' \(chất lượng \)','','')
p(r'這兩週記了 (\d+) 晚，平均睡 (.+?) 小時，起床時間的變動約 (\d+) 分鐘(?:，睡得 (.+?) 分)?。實驗前的紀錄不多，下次就能比較了。','$1 nights logged these two weeks: average $2 h of sleep, wake time varying by about $3 min (sleep $4/5). There’s little data from before the experiment, so you can compare next time.','Hai tuần này đã ghi $1 đêm: ngủ trung bình $2 giờ, giờ dậy dao động khoảng $3 phút (ngủ $4/5). Dữ liệu trước thử nghiệm còn ít, lần sau sẽ so sánh được.')
p(r' \(sleep /5\)','',''); p(r' \(ngủ /5\)','','')
p(r'起床時間的變動 (.+?) → (.+?) 分鐘','wake-time variation $1 → $2 min','độ dao động giờ dậy $1 → $2 phút')
p(r'睡得如何 (.+?) → (.+?) 分','sleep quality $1 → $2','chất lượng giấc ngủ $1 → $2')
p(r'「(.+?)」的晚上 (.+?)% → (.+?)%','nights with “$1” $2% → $3%','số đêm có “$1” $2% → $3%')
p(r'和實驗前兩週相比：(.+?)。這只是兩週的觀察，不一定都是實驗帶來的，但可以當作參考。','Compared with the two weeks before: $1. This is only two weeks of observation and not all of it is down to the experiment, but it’s a useful reference.','So với hai tuần trước thử nghiệm: $1. Đây chỉ là quan sát hai tuần, không hẳn đều do thử nghiệm, nhưng có thể dùng để tham khảo.')
for zh,en,vi in [('理想狀態下','Ideally','Ở trạng thái lý tưởng'),('休假日','On days off','Vào ngày nghỉ')]:
    p(zh+r'約 (\S+) 睡著、(\S+) 起床，睡 (.+?) 小時，睡眠中點是', en+' you fall asleep around $1 and wake around $2, sleeping $3 h; your sleep midpoint is ', vi+' bạn ngủ khoảng $1, dậy khoảng $2, ngủ $3 giờ; điểm giữa giấc ngủ là ')
    p(zh+r'你大約 (\S+) 睡著、(\S+) 起床，睡眠中點在', en+' you fall asleep around $1 and wake around $2; your sleep midpoint is ', vi+' bạn ngủ khoảng $1, dậy khoảng $2; điểm giữa giấc ngủ là ')
p(r'(.+?) 早上：(\S+) 睡、(\S+) 起','$1 morning: asleep $2, up $3','Sáng $1: ngủ $2, dậy $3')
p(r'近 60 天・(\d+) 晚','Last 60 days · $1 nights','60 ngày gần đây · $1 đêm')
p(r'兩週比對：(.+?)，近 14 天已記 (\d+)／8 晚','Two-week check: $1 · $2/8 nights logged in the last 14 days','Đối chiếu hai tuần: $1 · đã ghi $2/8 đêm trong 14 ngày qua')
p(r'兩個月報告：(.+?)，近 60 天已記 (\d+)／30 晚','Two-month report: $1 · $2/30 nights logged in the last 60 days','Báo cáo hai tháng: $1 · đã ghi $2/30 đêm trong 60 ngày qua')
p(r'依最近兩週記錄的 (\d+) 晚(和專注紀錄)?：(.+?)。要照實際的作息更新嗎？更新後，提醒時間、今日小語和建議的時段都會跟著調整。','Based on the $1 nights logged in the last two weeks: $3. Update to match your actual routine? Reminders, today’s note and suggested times will adjust too.','Dựa trên $1 đêm ghi lại trong hai tuần qua: $3. Cập nhật theo nếp sinh hoạt thực tế? Giờ nhắc, lời nhắn hôm nay và khung giờ gợi ý cũng sẽ điều chỉnh theo.')
p(r'依最近兩個月記錄的 (\d+) 晚睡眠(和專注紀錄)?：(.+?)。要更新「我的節奏」報告上的數字嗎？','Based on the $1 nights of sleep logged in the last two months: $3. Update the numbers in your “My rhythm” report?','Dựa trên $1 đêm ngủ ghi lại trong hai tháng qua: $3. Cập nhật số liệu trong báo cáo “Nhịp của tôi”?')
p(r'入睡 (\S+) → (\S+)','bedtime $1 → $2','giờ ngủ $1 → $2')
p(r'起床 (\S+) → (\S+)','wake $1 → $2','giờ dậy $1 → $2')
p(r'最專注的時段 (.+?) → ([^、]+)','most focused time $1 → $2','khung giờ tập trung nhất $1 → $2')
p(r'作息類型 (.+?) → ([^、]+)','chronotype $1 → $2','kiểu nhịp sinh học $1 → $2')
p(r'高峰時段 (.+?) → ([^、]+)','peak hours $1 → $2','khung giờ cao điểm $1 → $2')
# sleep insights (cmp)
LAB={'有做睡前收工的晚上':('On nights you wound down before bed','Những đêm có thu xếp trước khi ngủ'),'沒做的晚上':('nights you didn’t','những đêm không làm'),
 '比預定晚睡半小時以上的晚上':('On nights you went to bed 30+ min late','Những đêm ngủ muộn hơn dự định từ nửa giờ'),'準時睡的晚上':('nights you were on time','những đêm ngủ đúng giờ'),
 '比預定晚睡半小時以上的隔天':('The day after going to bed 30+ min late','Ngày sau đêm ngủ muộn hơn dự định từ nửa giờ'),'準時睡的日子':('days after an on-time night','những ngày ngủ đúng giờ'),
 '白天有運動的晚上':('On nights after exercising during the day','Những đêm ban ngày có vận động'),'沒運動的晚上':('nights without exercise','những đêm không vận động'),
 '睡滿 7 小時的隔天':('The day after 7+ hours of sleep','Ngày sau khi ngủ đủ 7 giờ'),'沒睡滿的日子':('days without','những ngày ngủ không đủ')}
WHAT={'睡得如何':('sleep quality','chất lượng giấc ngủ'),'睡眠':('sleep','giấc ngủ'),'專注':('focus','sự tập trung'),'心境':('mood','tâm trạng'),'精力打卡':('energy check-ins','năng lượng'),'靜心的安住程度':('meditation settledness','độ an trú khi thiền')}
alt=lambda d:'('+'|'.join(sorted(d,key=len,reverse=True))+')'
import re
COMBO=[('dur','有做睡前收工的晚上','沒做的晚上','睡眠'),('dur','白天有運動的晚上','沒運動的晚上','睡眠'),
 ('min','比預定晚睡半小時以上的隔天','準時睡的日子','專注'),('min','睡滿 7 小時的隔天','沒睡滿的日子','專注'),
 ('pt','有做睡前收工的晚上','沒做的晚上','睡得如何'),('pt','比預定晚睡半小時以上的晚上','準時睡的晚上','睡得如何'),
 ('pt','白天有運動的晚上','沒運動的晚上','睡得如何'),('pt','睡滿 7 小時的隔天','沒睡滿的日子','心境'),
 ('pt','睡滿 7 小時的隔天','沒睡滿的日子','精力打卡'),('pt','睡滿 7 小時的隔天','沒睡滿的日子','靜心的安住程度')]
RX={'min':r'平均 (.+?)，比{B}{S} (.+?)（各 (\d+)、(\d+) 天）。','dur':r'平均 (.+?) 小時，比{B}{S} (\d+) 分鐘（各 (\d+)、(\d+) 晚）。','pt':r'平均 (.+?) 分，比{B}{S} (.+?) 分（各 (\d+)、(\d+) 天）。'}
for kind,a,b,w in COMBO:
    ae,av=LAB[a];be,bv=LAB[b];we,wv=WHAT[w]
    for sgn,se,sv in ([('多','more','nhiều hơn'),('少','less','ít hơn')] if kind!='pt' else [('高','higher','cao hơn'),('低','lower','thấp hơn')]):
        full=re.escape(a)+'，'+re.escape(w)+RX[kind].replace('{B}',re.escape(b)).replace('{S}',sgn)
        uh=' h' if kind=='dur' else ''; uhv=' giờ' if kind=='dur' else ''
        dm=' min' if kind=='dur' else ''; dmv=' phút' if kind=='dur' else ''
        n_en='nights' if kind=='dur' else 'days'; n_vi='đêm' if kind=='dur' else 'ngày'
        P.append((full,f'{ae}, {we} averaged $1{uh} — $2{dm} {se} than on {be} ($3 vs $4 {n_en}).',f'{av}, {wv} trung bình $1{uhv} — {sv} $2{dmv} so với {bv} ($3 và $4 {n_vi}).'))
p(r'上班上課日和休假日的睡眠中點差了約 (.+?) 小時。這叫「社會時差」，身體像是每週都在跨時區飛行。試著把差距縮小到一小時內，例如休假日不要比平日晚起太多。','Your sleep midpoint on workdays and days off differs by about $1 h. This is called “social jet lag” — your body flies across time zones every week. Try to keep the gap within an hour, for example by not getting up much later on days off.','Điểm giữa giấc ngủ ngày làm việc và ngày nghỉ chênh khoảng $1 giờ. Đây gọi là “lệch múi giờ xã hội” — mỗi tuần cơ thể như bay qua các múi giờ. Thử giữ chênh lệch trong vòng một giờ, chẳng hạn ngày nghỉ đừng dậy muộn hơn ngày thường quá nhiều.')
p(r'休假日比平日多睡約 (.+?) 小時，平日可能睡眠不足。','You sleep about $1 h more on days off — you may be short on sleep during the week.','Ngày nghỉ bạn ngủ nhiều hơn ngày thường khoảng $1 giờ, ngày thường có thể đang thiếu ngủ.')
p(r'假日和平日的作息差了約 (.+?) 小時，像是每週都在跨時區，週末試著別睡太晚。','Your weekend and weekday schedules differ by about $1 h — like crossing time zones every week. Try not to sleep in too late at weekends.','Lịch sinh hoạt cuối tuần và ngày thường chênh khoảng $1 giờ, như mỗi tuần đều bay qua múi giờ; cuối tuần thử đừng ngủ quá muộn.')
p(r'^收工時間$','Wind-down time','Giờ nghỉ tay')
JQ='小寒 大寒 立春 雨水 驚蟄 春分 清明 穀雨 立夏 小滿 芒種 夏至 小暑 大暑 立秋 處暑 白露 秋分 寒露 霜降 立冬 小雪 大雪 冬至'.replace(' ','|')
p(r'^今天('+JQ+')$','Today: $1','Hôm nay: $1')
p(r'今晚收工時間（(\S+)），回信會送到這裡，今日頁也會提醒你。先去忙吧，雁子會準時回來。','Your reply will arrive here at wind-down time tonight ($1), and the Today page will remind you. Go about your day — the geese will be back on time.','Tối nay đến giờ nghỉ tay ($1), thư hồi âm sẽ đến đây, trang Hôm nay cũng sẽ nhắc bạn. Cứ làm việc của mình đi, chim nhạn sẽ về đúng giờ.')
p(r'今晚收工時間（(\S+)），回信會送到這裡。先去忙吧，雁子會準時回來。','Your reply will arrive here at wind-down time tonight ($1). Go about your day — the geese will be back on time.','Tối nay đến giờ nghỉ tay ($1), thư hồi âm sẽ đến đây. Cứ làm việc của mình đi, chim nhạn sẽ về đúng giờ.')
p(r'明天 (\S+) 起床後，回信會送到這裡，今日頁也會提醒你。今晚就把心事交給雁子，安心休息吧。','Your reply will arrive here after you wake at $1 tomorrow, and the Today page will remind you. Hand your worries to the geese tonight and rest easy.','Sáng mai thức dậy lúc $1, thư hồi âm sẽ đến đây, trang Hôm nay cũng sẽ nhắc bạn. Tối nay hãy gửi nỗi lòng cho chim nhạn và yên tâm nghỉ ngơi.')
p(r'明天 (\S+) 起床後，回信會送到這裡。今晚就把心事交給雁子，安心休息吧。','Your reply will arrive here after you wake at $1 tomorrow. Hand your worries to the geese tonight and rest easy.','Sáng mai thức dậy lúc $1, thư hồi âm sẽ đến đây. Tối nay hãy gửi nỗi lòng cho chim nhạn và yên tâm nghỉ ngơi.')
p(r'^(\d+) 封信正由雁子帶往遠方$','$1 letters are being carried far away by the geese','$1 lá thư đang được chim nhạn mang đi xa')
p(r'^(\d+) 分鐘的番茄已經很穩了$','$1-minute pomodoros are steady now','Pomodoro $1 phút đã ổn định rồi')
p(r'這兩週做完了 (\d+) 顆 (\d+) 分鐘的番茄。如果時間到時還很輕鬆，可以試試 (\d+) 分鐘；一次最好不超過 30 分鐘。','You finished $1 $2-minute pomodoros in the past two weeks. If it still feels easy when time’s up, try $3 minutes; ideally no more than 30 at a time.','Hai tuần qua bạn đã làm xong $1 Pomodoro $2 phút. Nếu hết giờ vẫn còn nhẹ nhàng, hãy thử $3 phút; mỗi lần tốt nhất không quá 30 phút.')
p(r'^改成 (\d+) 分鐘$','Change to $1 min','Đổi thành $1 phút')
p(r'^番茄鐘改成 (\d+) 分鐘了$','Pomodoro set to $1 minutes','Pomodoro đã đổi thành $1 phút')
p(r'^已套用：專注 (\d+) 分、休息 (\d+) 分$','Applied: $1 min focus, $2 min break','Đã áp dụng: tập trung $1 phút, nghỉ $2 phút')
p(r'^還有 (\d+) 件記下的事沒處理，排進待辦或刪掉。$','$1 noted items still open — move them to your to-do list or delete them.','Còn $1 việc đã ghi chưa xử lý, chuyển vào việc cần làm hoặc xóa đi.')
p(r'^明天先做：(.+)$','First thing tomorrow: $1','Ngày mai làm trước: $1')
p(r'^今天 (\S+) 收工了。辛苦了。$','Wrapped up at $1 today. Well done.','Hôm nay đã khép lại lúc $1. Vất vả rồi.')
p(r'沒設的話，是睡前收工再往前兩小時（現在是 (\S+)）。','If not set, it’s two hours before your bedtime wind-down (currently $1).','Nếu chưa đặt, là hai giờ trước giờ nghỉ tay trước khi ngủ (hiện là $1).')
p(r'^專注 (\d+)・短休 (\d+)・長休 (\d+) 分鐘・每 (\d+) 個長休・分兩段・依你的節奏$','Focus $1 · short break $2 · long break $3 min · long break every $4 · split in two · from your rhythm','Tập trung $1 · nghỉ ngắn $2 · nghỉ dài $3 phút · nghỉ dài sau mỗi $4 · chia hai nửa · theo nhịp của bạn')
p(r'^專注 (\d+)・短休 (\d+)・長休 (\d+) 分鐘・每 (\d+) 個長休・分兩段$','Focus $1 · short break $2 · long break $3 min · long break every $4 · split in two','Tập trung $1 · nghỉ ngắn $2 · nghỉ dài $3 phút · nghỉ dài sau mỗi $4 · chia hai nửa')
p(r'^專注 (\d+)・短休 (\d+)・長休 (\d+) 分鐘・每 (\d+) 個長休・依你的節奏$','Focus $1 · short break $2 · long break $3 min · long break every $4 · from your rhythm','Tập trung $1 · nghỉ ngắn $2 · nghỉ dài $3 phút · nghỉ dài sau mỗi $4 · theo nhịp của bạn')
p(r'^專注 (\d+)・短休 (\d+)・長休 (\d+) 分鐘・每 (\d+) 個長休$','Focus $1 · short break $2 · long break $3 min · long break every $4','Tập trung $1 · nghỉ ngắn $2 · nghỉ dài $3 phút · nghỉ dài sau mỗi $4')
p(r'^整個畫面一起放大縮小，只套用在這台裝置；手機預設 (\d+)%$','Zooms the whole screen, on this device only; phones default to $1%','Phóng to thu nhỏ cả màn hình, chỉ áp dụng trên thiết bị này; điện thoại mặc định $1%')
p(r'^」（(.+)）。$','” ($1).','” ($1).')
# generic tail (keep last); plain units like 分鐘 live in the dictionary so longer keys win
p(r'([A-Za-z%)”À-ỹ])、','$1, ','$1, ')
for lang,fn,i in [('en','en14.tsv',1),('vi','vi15.tsv',2)]:
    open(W+fn,'w',encoding='utf-8').write(''.join('~'+x[0]+'\t'+x[i]+'\n' for x in P)+('=分鐘\tmin\n' if lang=='en' else '=分鐘\tphút\n'))
print(len(P),'patterns')
