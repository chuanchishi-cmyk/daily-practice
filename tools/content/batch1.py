# 第一批內容：王思迅講座（生活智慧）、回信三種方向、三類新煩惱、今日小語。
# 每一則都是 (中文, English, Tiếng Việt)；gen-content.py 會把中文寫進 App、把英越寫進 i18n tsv。
SRC='白話講座（王思迅）'
W={}  # 觀點 id -> (loc, zh, en, vi)
W['adv3']=('第 29 講',
'王思迅說，人在長期的困境裡，最容易犯的錯是心浮氣躁、怨天尤人、亂了原則，這只會讓處境更難。比較好的做法，是先承認自己暫時打不過它，學著和它一起生活：在裡面照顧自己、累積實力，耐心等環境慢慢改變；等力量長出來，再一躍而出。',
"Wang Sixun says that in a long stretch of hardship, the easiest mistakes are growing restless, blaming everyone and everything, and dropping your principles — all of which make things harder. A better way is to admit you can't beat it head-on for now and learn to live alongside it: look after yourself inside it, build your strength, and wait patiently for things to shift. When your strength has grown, you can leap out.",
'Vương Tư Tấn nói, khi ở lâu trong nghịch cảnh, sai lầm dễ mắc nhất là nóng nảy, oán trời trách người và buông bỏ nguyên tắc — những điều đó chỉ làm mọi thứ khó hơn. Cách tốt hơn là tạm thừa nhận mình chưa thể đối đầu trực diện, học cách sống cùng nó: chăm sóc bản thân ngay trong đó, tích lũy sức lực, kiên nhẫn chờ hoàn cảnh đổi thay; khi sức đã đủ, hãy bật lên.')
W['river']=('第 64 講',
'王思迅說，一次沒渡過的河，不是白費：退回岸邊，重新準備，換個地方再渡。真正的進展，就藏在從每一次失利裡帶走的經驗；只是重複失敗、卻沒有帶走什麼，才真的可惜。',
"Wang Sixun says a river you failed to cross isn't wasted effort: go back to the bank, prepare again, and try another crossing. Real progress lies in what you carry away from each setback; the only real pity is repeating a failure without taking anything from it.",
'Vương Tư Tấn nói, một dòng sông chưa vượt qua được không phải là uổng công: lùi về bờ, chuẩn bị lại, tìm chỗ khác mà vượt. Tiến bộ thật sự nằm ở những kinh nghiệm mang theo sau mỗi lần thất bại; chỉ đáng tiếc khi lặp lại thất bại mà không rút ra được gì.')
W['fail']=('第 12 講',
'王思迅說，順的時候，人容易被好日子慣壞，落進習慣裡；跌一跤，反而讓人醒過來。失敗的好處是它壞在明處：哪裡要調整，自己心裡清清楚楚，問題只在願不願意放下舊習慣。所以失敗的經驗，是人生很重要的資產。',
"Wang Sixun says that when things go smoothly, good days spoil us and we slip into habit; a fall wakes us up. The good thing about failure is that its problems are out in the open: you know exactly what needs adjusting — the only question is whether you're willing to let go of old habits. That's why the experience of failing is one of life's real assets.",
'Vương Tư Tấn nói, khi mọi thứ thuận lợi, ngày tốt dễ làm ta sinh lười và rơi vào thói quen; vấp ngã lại khiến ta tỉnh ra. Điểm tốt của thất bại là cái dở nằm ngay chỗ sáng: cần chỉnh chỗ nào, lòng mình biết rõ, chỉ là có chịu buông thói quen cũ hay không. Vì vậy kinh nghiệm thất bại là tài sản quý của đời người.')
W['inner']=('第 47 講',
'王思迅說，外在的際遇有時順、有時無路可走；但心裡的信念與志向，是一個人內在的事業，這份事業永遠有路可走。環境再困頓，也還有一塊地方是誰都拿不走的。',
"Wang Sixun says outward circumstances are sometimes smooth and sometimes a dead end; but the beliefs and aims in your heart are your inner work, and that work always has a way forward. However hard things get, there is one place no one can take from you.",
'Vương Tư Tấn nói, hoàn cảnh bên ngoài có lúc thuận, có lúc như hết đường; nhưng niềm tin và chí hướng trong lòng là sự nghiệp bên trong của mỗi người, và sự nghiệp ấy luôn có đường đi. Hoàn cảnh khó đến đâu, vẫn có một chỗ không ai lấy được của bạn.')
W['well']=('第 48 講',
'王思迅用挖井比喻走出谷底：不靠別人，從自己腳下一點一點往下挖，調整心態、改掉舊習、確立自己在乎的價值。挖久了，會碰到心裡那口清泉；即使處境還沒完全好轉，面對苦的時候，心已經安定多了。',
"Wang Sixun compares climbing out of a low point to digging a well: without relying on others, you dig down bit by bit right where you stand — adjusting your outlook, dropping old habits, settling on the values you care about. Dig long enough and you reach the clear spring inside you; even before things fully improve, your heart is far steadier in the face of hardship.",
'Vương Tư Tấn ví việc đi lên từ đáy như đào một cái giếng: không dựa vào ai, từng chút đào xuống ngay dưới chân mình — điều chỉnh tâm thế, bỏ thói quen cũ, xác lập giá trị mình trân trọng. Đào đủ lâu sẽ chạm đến dòng suối trong vắt trong lòng; dù hoàn cảnh chưa hẳn tốt lên, lòng đã vững hơn nhiều trước khó khăn.')
W['ten']=('第 53 講',
'王思迅說，遇到翻不過去的難事，可以理性地把它分段：由低而高、由簡而難，一步一步走過去。一件困難的事，常常可以拆成十件簡單的事。',
"Wang Sixun says that when something feels impossible to get over, you can calmly break it into stages — low to high, simple to hard — and walk through it step by step. One hard thing can often be split into ten easy ones.",
'Vương Tư Tấn nói, gặp việc khó tưởng không vượt nổi, có thể bình tĩnh chia nó thành từng chặng: từ thấp lên cao, từ dễ đến khó, đi từng bước một. Một việc khó thường có thể tách thành mười việc dễ.')
W['dye']=('第 33 講',
'王思迅用染布比喻學習：古人染布要反覆浸染，讓顏色滲進纖維深處，再把顏色定住；少了這些步驟，一碰水就褪色。學任何東西都要經過一段反覆累積、慢慢內化的時間；日常的小事持續做、持續體會，就是最踏實的修練。',
"Wang Sixun uses dyeing cloth as a picture of learning: people used to dip the cloth again and again so the colour soaked deep into the fibres, then fixed it; skip those steps and it fades at the first wash. Learning anything takes a stretch of repetition and slow absorption; keeping at small daily things and reflecting on them is the most solid practice there is.",
'Vương Tư Tấn ví việc học như nhuộm vải: người xưa nhúng vải hết lần này đến lần khác cho màu thấm sâu vào sợi, rồi mới cố định màu; thiếu các bước ấy, gặp nước là phai. Học gì cũng cần một thời gian lặp lại, thấm dần; kiên trì với những việc nhỏ hằng ngày và chiêm nghiệm chúng là cách tu tập vững chắc nhất.')
W['half']=('第 40 講',
'王思迅說，走過難關的人，看困難的方式會變：困難成了學習，像回甘的苦味、提神的冷水。只要有這個轉念，原本的困難就已經消失了一半。越擔心越容易出事，把擔心放下，反而比較順。',
"Wang Sixun says people who have come through hard times see difficulty differently: it becomes learning — like a bitterness that turns sweet, or cold water that wakes you up. With that shift alone, half the difficulty is already gone. The more you worry, the more things go wrong; put the worry down and they often go better.",
'Vương Tư Tấn nói, người đã đi qua gian nan sẽ nhìn khó khăn khác đi: khó khăn trở thành bài học, như vị đắng hậu ngọt, như gáo nước lạnh làm tỉnh táo. Chỉ cần đổi cách nghĩ ấy, khó khăn đã vơi đi một nửa. Càng lo càng dễ hỏng việc; đặt nỗi lo xuống, mọi chuyện lại thường suôn sẻ hơn.')
W['real']=('第 25 講',
'王思迅說，很多時候不是你做不好，而是想太多。回到實情：不過度擔心，不一廂情願地美化，也不意氣用事。好事來了安心接受，不順的事來了就正常應對，不必驚慌。',
"Wang Sixun says that often it's not that you're doing badly — you're thinking too much. Come back to what's actually true: don't over-worry, don't paint things in wishful colours, don't act on impulse. When good things come, accept them calmly; when hard things come, deal with them as usual, without panic.",
'Vương Tư Tấn nói, nhiều khi không phải bạn làm không tốt, mà là bạn nghĩ quá nhiều. Hãy trở về với thực tế: đừng lo quá mức, đừng tô vẽ theo ý mình, đừng hành động theo cảm xúc. Điều tốt đến thì an lòng nhận; điều không thuận đến thì bình thường mà ứng phó, không cần hoảng hốt.')
W['travel']=('第 56 講',
'王思迅說，如果你不知道該為什麼努力、找不到想追的目標，就去旅行吧，一個人去更好；不一定要走很遠，換個地方走走也算。旅行是把自己放進全新的地方，然後看見原本的自己；凡是能讓你離開原有的執著、換個角度看自己的事，都是一種療癒。',
"Wang Sixun says that if you don't know what to strive for, or can't find a goal worth chasing, go travelling — alone, if you can; it needn't be far, just somewhere different. Travel puts you somewhere new so you can see who you've been; anything that loosens your old attachments and lets you see yourself from another angle is a kind of healing.",
'Vương Tư Tấn nói, nếu bạn không biết nên nỗ lực vì điều gì, chưa tìm thấy mục tiêu muốn theo đuổi, hãy đi du lịch — đi một mình càng tốt; không cần đi xa, đổi chỗ đi dạo cũng được. Du lịch đặt mình vào một nơi mới, để rồi thấy lại con người vốn có của mình; điều gì giúp bạn rời khỏi những chấp trước cũ, nhìn mình từ góc khác, đều là một cách chữa lành.')
W['home']=('第 25 講',
'王思迅說，人要走出去闖蕩，也要記得回家的路；遠行的能力，要跟回家的能力相稱。知道自己的根在哪裡，才知道要往哪裡去。',
"Wang Sixun says we need to go out and explore, but also remember the way home; your ability to travel far should match your ability to return. Only when you know where your roots are can you know where you're headed.",
'Vương Tư Tấn nói, con người cần ra ngoài trải nghiệm, nhưng cũng phải nhớ đường về nhà; khả năng đi xa phải tương xứng với khả năng trở về. Biết gốc rễ mình ở đâu, mới biết mình sẽ đi về đâu.')
W['begin']=('第 3 講',
'王思迅說，萬事起頭難；一件新的事剛開始，環境給它的往往不是呵護，而是挫折，像在試它是不是真的。撐過最初的試煉，支持才會慢慢來。別讓害怕把自己變弱，先承擔下來，再找改變的方法。',
"Wang Sixun says every beginning is hard; when something new starts out, the world often greets it not with care but with setbacks, as if testing whether it's real. Get through those first trials and support slowly follows. Don't let fear make you weaker — take it on first, then look for ways to change things.",
'Vương Tư Tấn nói, vạn sự khởi đầu nan; khi một việc mới vừa bắt đầu, hoàn cảnh thường không nâng niu mà đem đến trở ngại, như để thử xem nó có thật không. Vượt qua thử thách ban đầu, sự ủng hộ sẽ dần đến. Đừng để nỗi sợ làm mình yếu đi — hãy gánh vác trước, rồi tìm cách thay đổi.')
W['hole']=('第 3 講',
'王思迅說，先承擔，再找改變的方法，這叫創造；不承擔，只要求別人改變，這叫抱怨。抱怨像口袋裡的破洞，力量會一點一滴漏掉。',
"Wang Sixun says: taking responsibility first and then looking for a way to change things is creating; refusing responsibility and only demanding that others change is complaining. Complaining is like a hole in your pocket — your strength leaks away drop by drop.",
'Vương Tư Tấn nói: gánh vác trước rồi tìm cách thay đổi, đó là sáng tạo; không gánh vác mà chỉ đòi người khác thay đổi, đó là than phiền. Than phiền như cái lỗ trong túi áo — sức lực sẽ rò rỉ từng chút một.')
W['neigh']=('第 39 講',
'王思迅引孔子「德不孤，必有鄰」：不用害怕別人不認同、不欣賞你。心裡有真實的東西，自然會有人看見；能自己發光的人，會吸引別人主動走近。',
"Wang Sixun cites Confucius: “Virtue is never alone; it always has neighbours.” Don't be afraid that others won't agree with or appreciate you. If there's something real in you, people will see it; those who give off their own light draw others to them.",
'Vương Tư Tấn dẫn lời Khổng Tử: “Người có đức không cô độc, ắt có láng giềng.” Đừng sợ người khác không đồng tình hay không trân trọng bạn. Trong lòng có điều chân thật, tự khắc sẽ có người thấy; người tự phát sáng sẽ khiến người khác tìm đến.')
W['honest']=('第 58 講',
'王思迅說，溝通最好的樣子，不只是讓人當下高興，而是真誠、踏實：說真話，不算計。這樣做事、待人，不管結果成不成，都可以無悔；算計太深，就算事情成了，人和人之間還是會留下疙瘩。',
"Wang Sixun says the best communication isn't just pleasing people in the moment — it's sincere and grounded: speak truthfully, don't scheme. Work and treat people that way and you'll have no regrets whatever the outcome; scheme too much and even if things succeed, something sour stays between people.",
'Vương Tư Tấn nói, giao tiếp tốt nhất không chỉ là làm người ta vui lúc đó, mà là chân thành, thực tế: nói thật, không tính toán. Làm việc, đối người như vậy thì dù kết quả ra sao cũng không hối tiếc; tính toán quá sâu, dù việc thành vẫn để lại khúc mắc giữa người với người.')
W['quiet']=('第 58 講',
'王思迅說，人陷在溫吞的耽溺裡時，最好的提振方法之一，是給自己一天安靜：停下外界的刺激，一個人靜坐或散步，讓精神往內收，把氣養回來，也順手整理平常累積的習慣。',
"Wang Sixun says that when you're sunk in a comfortable rut, one of the best ways to lift yourself is a day of quiet: cut off outside stimulation, sit or walk alone, let your attention gather inward, restore your energy, and tidy up the habits that have piled up.",
'Vương Tư Tấn nói, khi bị chìm trong sự buông thả dễ chịu, một trong những cách vực dậy tốt nhất là cho mình một ngày tĩnh lặng: ngừng các kích thích bên ngoài, ngồi yên hoặc đi dạo một mình, để tinh thần thu vào bên trong, dưỡng lại sức, tiện thể dọn dẹp những thói quen tích tụ.')
W['restraint']=('第 60 講',
'王思迅說，自律不只是遵守外在規則，更是因為心裡有真實在乎的價值，所以願意自我要求。處在這種有覺察的節制裡，人不容易犯錯，就算犯錯，也多半是改得回來的小錯。節制，反而帶來安定。',
"Wang Sixun says self-discipline isn't only obeying outside rules; it comes from caring about something real, so you choose to hold yourself to it. In that kind of aware restraint you rarely go wrong, and when you do, it's usually a small, fixable mistake. Restraint brings steadiness rather than taking something away.",
'Vương Tư Tấn nói, tự kỷ luật không chỉ là tuân theo quy tắc bên ngoài, mà vì trong lòng có giá trị mình thật sự trân trọng nên tự yêu cầu bản thân. Ở trong sự tiết chế có tỉnh thức như vậy, người ta khó phạm sai lầm; có sai cũng thường là lỗi nhỏ sửa được. Tiết chế lại mang đến sự an ổn.')
W['small']=('第 62 講',
'王思迅說，不怕犯小錯；做事的人難免有小錯，而小錯都補得回來，也承擔得起。最怕的是畏首畏尾、不敢嘗試，錯過了該往前的時機。犯錯，是為了讓自己變得更好。',
"Wang Sixun says don't fear small mistakes; anyone who gets things done makes them, and small mistakes can be repaired and carried. What to fear is hesitating, not daring to try, and missing the moment to move forward. Mistakes are how we become better.",
'Vương Tư Tấn nói, đừng sợ sai lầm nhỏ; người làm việc khó tránh lỗi nhỏ, mà lỗi nhỏ thì sửa được, gánh được. Điều đáng sợ là rụt rè, không dám thử, lỡ mất lúc cần tiến lên. Sai lầm là để mình trở nên tốt hơn.')
W['unfinished']=('第 64 講',
'王思迅說，不必期望每件事都圓滿，因為真的圓滿了，人就不想再往前走。人生的美好不在成就多大的事，而在永遠有想做的事，也保有一顆希望自己和別人都更好的心。',
"Wang Sixun says you needn't expect everything to turn out perfectly — if it did, you'd stop wanting to move on. Life's beauty isn't in how much you achieve but in always having something you want to do, and keeping a heart that hopes both you and others will be better.",
'Vương Tư Tấn nói, không cần mong việc gì cũng viên mãn, vì nếu thật viên mãn, người ta sẽ không muốn đi tiếp. Cái đẹp của đời không nằm ở thành tựu lớn đến đâu, mà ở chỗ luôn có việc mình muốn làm, và giữ một trái tim mong cho mình và người khác đều tốt hơn.')
W['higher']=('第 51 講',
'王思迅說，人不能永遠只從自己出發看事情；常常退一步，站到高一點的位置、從旁人的角度看看，是智慧的開端。',
"Wang Sixun says we can't always see things only from our own point of view; regularly stepping back to look from higher ground, as a third person would, is where wisdom begins.",
'Vương Tư Tấn nói, không thể lúc nào cũng chỉ nhìn sự việc từ phía mình; thường lùi một bước, đứng ở chỗ cao hơn, nhìn từ góc người ngoài, đó là khởi đầu của trí tuệ.')
W['rebuild']=('第 36 講',
'王思迅說，人生最難的事之一，是打破自己原有的想法，重新找到真實的東西，再以它為基礎重建。那段時期很辛苦，好像四面都碰壁；但最大的困難，也可能帶來最大的蛻變。',
"Wang Sixun says one of the hardest things in life is breaking apart the way you used to see things, finding what's truly real, and rebuilding on it. That season is hard — walls on every side — but the greatest difficulty can also bring the greatest transformation.",
'Vương Tư Tấn nói, một trong những điều khó nhất đời người là phá bỏ cách nghĩ vốn có, tìm lại điều chân thật, rồi dựa vào đó mà xây lại. Giai đoạn ấy rất vất vả, như đụng tường bốn phía; nhưng khó khăn lớn nhất cũng có thể mang lại sự lột xác lớn nhất.')
W['safe']=('第 52 講',
'王思迅說，一個人有沒有安全感，是很重要的心理品質。沒有安全感時，心裡的防衛會一直高速運轉，人就很累，也很難聽進真實的訊息。先讓自己安定下來，才有力氣面對事情本身。',
"Wang Sixun says whether you feel secure is a very important inner quality. Without that sense of safety, your defences run at full speed all the time — exhausting, and it becomes hard to take in what's really going on. Let yourself settle first; then you'll have the strength to face the matter itself.",
'Vương Tư Tấn nói, có cảm giác an toàn hay không là một phẩm chất tâm lý rất quan trọng. Khi thiếu nó, cơ chế phòng vệ trong lòng chạy hết tốc lực, người rất mệt và khó tiếp nhận điều đang thật sự diễn ra. Hãy để mình yên lại trước, rồi mới có sức đối diện chính sự việc.')

# 加到既有主題的觀點
ADD={'calm':['half','real','safe'],'habit':['ten','dye','restraint'],'study':['dye','ten'],'voice':['honest'],'meaning':['quiet','unfinished'],
     'loss':['rebuild'],'love':['higher','neigh'],'doubt':['small','neigh'],'lost':['travel','home'],'anger':['hole','higher'],'work':['restraint']}

# 新主題
NEW=[
 dict(k='setback',re='低潮|卡關|不順|挫折|倒楣|困境|谷底|失利|落榜|被拒絕|搞砸|運氣不好|一直失敗',
  a=[('讀得出來，最近事情一件接一件地不順。',"I can tell things have been going wrong one after another lately.",'Đọc là thấy, dạo này mọi chuyện cứ không thuận hết chuyện này đến chuyện khác.'),
     ('卡在低處的時候，連抬頭看路都很費力。',"When you're stuck down low, even lifting your head to see the road takes effort.",'Khi kẹt ở chỗ thấp, ngay cả ngẩng đầu nhìn đường cũng thấy nặng nề.')],
  aw=[('謝謝你在這麼不順的時候，還願意寫信來。',"Thank you for still writing, even when things are this rough.",'Cảm ơn bạn vẫn viết thư, ngay cả khi mọi chuyện không thuận như thế này.')],
  p=['adv3','river','fail','inner','well'],
  act=[('今天只做一件確定做得到的小事，完成後在日課記一筆，讓自己看見「還在前進」。',"Today, do just one small thing you're sure you can do, then log it in 日課 so you can see you're still moving.",'Hôm nay chỉ làm một việc nhỏ chắc chắn làm được, xong thì ghi lại trong 日課 để thấy mình “vẫn đang tiến lên”.'),
       ('睡前寫下這段時間學到的一件事，哪怕只是「我知道自己需要休息」。',"Before bed, write down one thing this stretch has taught you — even just “I know I need rest”.",'Trước khi ngủ, viết ra một điều bạn học được trong thời gian này, dù chỉ là “mình biết mình cần nghỉ ngơi”.')],
  e=[('事情不順的時候，很容易開始懷疑，是不是自己哪裡都不對。',"When things keep going wrong, it's easy to start wondering whether everything about you is wrong.",'Khi mọi chuyện không thuận, rất dễ bắt đầu nghi ngờ có phải chỗ nào ở mình cũng sai.'),
     ('一直撞牆的日子，會讓人連下一步都不太敢踏出去。',"Days of hitting wall after wall make you hesitant to take even the next step.",'Những ngày cứ đâm vào tường khiến người ta không dám bước thêm bước nữa.')],
  r=[('低潮不是終點，比較像河中央：這時候不急著證明什麼，先站穩、保存力氣，就是最好的前進。',"A low point isn't the end — it's more like the middle of the river. There's no rush to prove anything now; standing steady and saving your strength is the best way forward.",'Lúc trầm xuống không phải điểm cuối, mà giống như giữa dòng sông: lúc này không vội chứng minh gì cả, đứng cho vững và giữ sức chính là cách tiến lên tốt nhất.'),
     ('不順的日子也在教你一些順的日子學不到的事：你在意什麼、你能撐多久、誰會陪著你。這些都會留下來。',"Rough days teach you things smooth days can't: what you care about, how long you can hold on, who stays beside you. Those stay with you.",'Những ngày không thuận cũng dạy bạn điều mà ngày thuận không dạy được: bạn trân trọng điều gì, bạn trụ được bao lâu, ai sẽ ở bên bạn. Những điều đó sẽ ở lại.')],
  tc=[('不順的日子，先照顧好自己，力氣會慢慢回來。',"On rough days, look after yourself first; your strength will come back.",'Những ngày không thuận, hãy chăm sóc mình trước, sức lực sẽ dần trở lại.'),
      ('今天只要比昨天穩一點，就夠了。',"Being a little steadier than yesterday is enough for today.",'Hôm nay chỉ cần vững hơn hôm qua một chút là đủ.')]),
 dict(k='change',re='改變|新環境|適應|轉職|換工作|搬家|畢業|離職|新工作|新學校|轉換跑道|剛到|陌生',
  a=[('讀得出來，你正站在一個轉換的路口。',"I can tell you're standing at a turning point.",'Đọc là thấy, bạn đang đứng ở một ngã rẽ.'),
     ('新的開始，總是一半期待、一半不安。',"A new beginning is always half hope, half unease.",'Một khởi đầu mới luôn nửa háo hức, nửa bất an.')],
  aw=[('謝謝你寫信來，在變動的時候，願意停下來整理自己。',"Thank you for writing — for pausing to sort yourself out in the middle of change.",'Cảm ơn bạn đã viết thư, đã chịu dừng lại sắp xếp lòng mình giữa lúc đổi thay.')],
  p=['begin','rebuild','home','hole'],
  act=[('列出新環境裡「已經熟悉的三件小事」，例如一條路、一家店、一個人，提醒自己正在慢慢落地。',"List three small things in the new place that already feel familiar — a street, a shop, a person — to remind yourself you're slowly landing.",'Liệt kê ba điều nhỏ ở môi trường mới mà bạn đã quen — một con đường, một quán, một người — để nhắc mình đang dần bén rễ.'),
       ('為自己保留一個不變的小習慣，像固定時間散步或靜心三分鐘，讓變動裡有一個錨。',"Keep one small habit unchanged — a walk at the same time, or three minutes of meditation — as an anchor amid the change.",'Giữ cho mình một thói quen nhỏ không đổi, như đi dạo vào giờ cố định hay thiền ba phút, làm chiếc neo giữa những đổi thay.')],
  e=[('剛換到新的地方，連小事都要重新摸索，一天下來特別累。',"In a new place, even small things have to be figured out again, so the days are especially tiring.",'Mới đến nơi mới, đến việc nhỏ cũng phải mò mẫm lại, một ngày trôi qua thấy mệt hơn hẳn.'),
     ('離開熟悉的一切，心裡難免有些空，好像還沒找到自己的位置。',"Leaving everything familiar leaves a bit of emptiness, as if you haven't found your place yet.",'Rời xa mọi thứ quen thuộc, lòng khó tránh trống trải, như chưa tìm thấy chỗ của mình.')],
  r=[('適應需要時間，不代表你不適合。剛開始的笨拙，是每個人在新地方都會經過的一段路。',"Adjusting takes time; it doesn't mean you don't fit. The early clumsiness is a stretch everyone walks through in a new place.",'Thích nghi cần thời gian, không có nghĩa là bạn không hợp. Sự vụng về lúc đầu là đoạn đường ai đến nơi mới cũng phải đi qua.'),
     ('改變不是要你一下子變成新的人，而是帶著原本的自己，慢慢長出新的部分。',"Change doesn't ask you to become someone new overnight; it's bringing who you are along and slowly growing new parts.",'Thay đổi không đòi bạn thành người mới ngay lập tức, mà là mang theo con người vốn có, rồi dần lớn thêm những phần mới.')],
  tc=[('新的環境，給自己多一點時間適應。',"In a new place, give yourself a little more time to adjust.",'Ở môi trường mới, hãy cho mình thêm chút thời gian thích nghi.'),
      ('在變動的日子裡，守住一個小習慣，心就有地方停靠。',"In changing days, keep one small habit so your heart has somewhere to rest.",'Trong những ngày đổi thay, giữ một thói quen nhỏ để lòng có chỗ neo đậu.')]),
 dict(k='rest',re='好累|很累|累了|疲憊|倦怠|燒光|沒力氣|心累|撐不住|喘不過氣|過勞|身心俱疲',
  a=[('讀得出來，你真的很累了。',"I can tell you're really tired.",'Đọc là thấy, bạn thật sự mệt rồi.'),
     ('字裡行間都是疲憊，辛苦你了。',"Tiredness runs through every line. You've been carrying a lot.",'Từng dòng chữ đều là mệt mỏi, bạn vất vả rồi.')],
  aw=[('謝謝你在這麼累的時候，還願意寫信來說說。',"Thank you for writing, even when you're this tired.",'Cảm ơn bạn vẫn viết thư kể chuyện, ngay cả khi đang mệt như vậy.')],
  p=['quiet','safe','unfinished'],
  act=[('今晚提早半小時關掉螢幕，什麼都不做，讓身體先休息。',"Tonight, switch off screens half an hour earlier and do nothing — let your body rest first.",'Tối nay tắt màn hình sớm nửa tiếng, không làm gì cả, để cơ thể nghỉ trước.'),
       ('今天找一段十分鐘，不滑手機、不處理事情，只是坐著喝一杯溫的飲料。',"Find ten minutes today with no phone and no tasks — just sit with a warm drink.",'Hôm nay tìm mười phút không lướt điện thoại, không xử lý việc gì, chỉ ngồi uống một cốc gì đó ấm.')],
  e=[('累到一個程度，連休息都覺得有罪惡感，好像停下來就會被落下。',"Past a certain point, even resting feels guilty, as if stopping means falling behind.",'Mệt đến một mức nào đó, ngay cả nghỉ ngơi cũng thấy có lỗi, như thể dừng lại là bị bỏ lại phía sau.'),
     ('身體在喊累的時候，腦子常常還在催自己再撐一下。',"When your body is calling out that it's tired, your mind often keeps pushing you to hold on a bit longer.",'Khi cơ thể kêu mệt, đầu óc thường vẫn thúc mình gắng thêm chút nữa.')],
  r=[('累不是你不夠努力，而是你已經努力很久了。休息不是放棄，是讓自己能走得更久。',"Being tired doesn't mean you haven't tried hard enough — it means you've been trying for a long time. Resting isn't giving up; it's what lets you keep going.",'Mệt không phải vì bạn chưa đủ cố gắng, mà vì bạn đã cố gắng rất lâu rồi. Nghỉ ngơi không phải bỏ cuộc, mà để mình đi được lâu hơn.'),
     ('也許可以把「我還沒做完」換成「我今天已經做了很多」。事情永遠做不完，但你的力氣需要被補回來。',"Maybe swap “I haven't finished” for “I've already done a lot today”. The work never ends, but your strength needs to be replenished.",'Có lẽ có thể đổi “mình vẫn chưa làm xong” thành “hôm nay mình đã làm được nhiều rồi”. Việc thì không bao giờ hết, nhưng sức lực của bạn cần được bù lại.')],
  tc=[('累了，就允許自己早點休息。',"If you're tired, let yourself rest early.",'Mệt rồi thì cho phép mình nghỉ sớm.'),
      ('今天少做一件事，也沒關係。',"It's okay to do one less thing today.",'Hôm nay bớt làm một việc cũng không sao.')]),
]

# 三種回信方向
SOOTHE=[('先不用急著想辦法。如果可以，現在把手輕輕放在胸口，慢慢吐三口長氣，感覺一下身體被椅子、被地面撐著。你不用一直撐著自己。',"No need to rush to fix anything. If you can, rest a hand on your chest now, breathe out slowly three times, and feel the chair and the floor holding you up. You don't have to hold yourself up all the time.",'Chưa cần vội tìm cách. Nếu được, bây giờ hãy đặt nhẹ tay lên ngực, chậm rãi thở ra ba hơi dài, cảm nhận cơ thể đang được chiếc ghế, mặt đất nâng đỡ. Bạn không cần lúc nào cũng tự gồng mình.'),
 ('這些感受都是真的，也都可以有。難過的時候不必馬上振作，先讓自己難過一下；情緒像浪，來了，也會退。',"These feelings are real, and they're allowed. When you're sad you don't have to pull yourself together right away — let yourself be sad for a while; feelings are like waves: they come, and they go.",'Những cảm xúc này đều là thật, và đều được phép có. Khi buồn không cần phải gượng dậy ngay, hãy cho mình buồn một chút; cảm xúc như sóng, đến rồi sẽ rút.'),
 ('你已經在很努力地過日子了。今天不需要再多證明什麼，能好好吃一頓飯、早一點睡，就是很重要的事。',"You're already working hard just to get through the days. There's nothing more to prove today — eating a proper meal and getting to bed a little earlier is what matters.",'Bạn đã rất cố gắng để sống qua từng ngày rồi. Hôm nay không cần chứng minh thêm gì, ăn một bữa tử tế, ngủ sớm một chút, đó là điều quan trọng.'),
 ('有時候最需要的不是答案，而是有人知道你正在經歷什麼。我知道了，也會記得。',"Sometimes what we need most isn't an answer but someone knowing what we're going through. I know now, and I'll remember.",'Có khi điều cần nhất không phải câu trả lời, mà là có người biết bạn đang trải qua điều gì. Mình đã biết rồi, và sẽ nhớ.'),
 ('如果心裡很亂，可以先只做一件事：喝一口溫水，看看窗外的天色。讓身體先安頓下來，心會慢慢跟上。',"If your mind is a mess, do just one thing first: take a sip of warm water and look at the sky outside. Let your body settle, and your heart will slowly follow.",'Nếu lòng đang rối, trước hết chỉ làm một việc: uống một ngụm nước ấm, nhìn sắc trời ngoài cửa sổ. Để cơ thể yên lại trước, lòng sẽ dần theo sau.'),
 ('你不必一個人把這些都消化完。願意寫出來，就已經把一部分放下了。',"You don't have to digest all of this alone. Writing it down has already set part of it down.",'Bạn không cần một mình tiêu hóa hết những điều này. Chịu viết ra là đã đặt xuống được một phần rồi.')]
STEP_IN=[('我們可以一起把它拆開，一步一步來：',"Let's take it apart together, one step at a time:",'Chúng ta cùng tách nó ra, từng bước một:'),
 ('如果想要具體一點的做法，可以這樣試試：',"If you'd like something concrete, you could try this:",'Nếu muốn cách làm cụ thể hơn, có thể thử thế này:'),
 ('先不用一次解決全部，可以照這個順序：',"No need to solve it all at once; you could go in this order:",'Không cần giải quyết hết một lần, có thể theo thứ tự này:')]
WHY_IN=[('也分享一個想法，讓這幾步走得更穩：',"Here's a thought to help those steps hold:",'Chia sẻ thêm một suy nghĩ để mấy bước này vững hơn: '),
 ('為什麼這樣做會有幫助？',"Why might this help?",'Vì sao làm vậy lại có ích?')]
ASK_IN=[('也想留一個問題給你，不用急著回答：',"I'd also like to leave you a question — no need to answer right away:",'Mình cũng muốn để lại cho bạn một câu hỏi, không cần vội trả lời:'),
 ('有個問題，也許可以放在心上幾天：',"Here's a question you might carry with you for a few days:",'Có một câu hỏi, có lẽ bạn có thể giữ trong lòng vài ngày:')]
GENTLE=[('今天只要做一件照顧自己的小事就好：好好吃一頓飯，或早一點上床。',"Today, just one small act of self-care is enough: a proper meal, or an earlier night.",'Hôm nay chỉ cần làm một việc nhỏ chăm sóc bản thân: ăn một bữa tử tế, hoặc lên giường sớm hơn.'),
 ('如果想做點什麼，可以在日課靜心三分鐘，只是陪著自己呼吸。',"If you want to do something, try three minutes of meditation in 日課 — just keeping your own breath company.",'Nếu muốn làm gì đó, có thể thiền ba phút trong 日課, chỉ là ở bên hơi thở của mình.'),
 ('今晚出門走十分鐘也好，讓身體帶著心走一走。',"A ten-minute walk tonight would be good too — let your body take your heart for a stroll.",'Tối nay ra ngoài đi bộ mười phút cũng tốt, để cơ thể đưa lòng mình đi dạo một chút.')]
ASK={'calm':('你擔心的事情裡，哪一部分是現在就能做點什麼的？哪一部分其實還沒發生？',"Of the things you're worried about, which part can you do something about now — and which part hasn't actually happened yet?",'Trong những điều bạn lo, phần nào bây giờ có thể làm gì đó? Phần nào thật ra vẫn chưa xảy ra?'),
 'habit':('如果把這件事縮到兩分鐘，它會長什麼樣子？',"If you shrank this to two minutes, what would it look like?",'Nếu thu việc này lại còn hai phút, nó sẽ trông như thế nào?'),
 'study':('如果你要把這段內容教給別人，你會從哪裡開始講？',"If you had to teach this to someone, where would you start?",'Nếu phải dạy nội dung này cho người khác, bạn sẽ bắt đầu từ đâu?'),
 'work':('如果今天只能完成一件事，哪一件做完會讓你最安心？',"If you could finish only one thing today, which would give you the most peace of mind?",'Nếu hôm nay chỉ hoàn thành được một việc, việc nào xong sẽ khiến bạn yên lòng nhất?'),
 'voice':('如果對方是你很信任的朋友，你會怎麼開口？',"If the other person were a friend you trust, how would you start?",'Nếu người kia là một người bạn mà bạn rất tin, bạn sẽ mở lời thế nào?'),
 'meaning':('最近哪一個時刻，你曾經忘了時間？那裡面藏著什麼你喜歡的東西？',"When did you last lose track of time? What did you love about that moment?",'Gần đây có lúc nào bạn quên cả thời gian không? Trong đó có điều gì bạn yêu thích?'),
 'loss':('如果那段時光能對現在的你說一句話，你覺得會是什麼？',"If that time in your life could say one thing to you now, what do you think it would be?",'Nếu khoảng thời gian ấy có thể nói với bạn bây giờ một câu, bạn nghĩ đó sẽ là gì?'),
 'love':('在這段關係裡，你最希望對方理解你的，是哪一件事？',"In this relationship, what's the one thing you most want the other person to understand about you?",'Trong mối quan hệ này, điều bạn mong người kia hiểu mình nhất là gì?'),
 'doubt':('如果你最好的朋友遇到一樣的事，你會怎麼跟他說？',"If your best friend were going through the same thing, what would you say to them?",'Nếu bạn thân nhất của bạn gặp chuyện tương tự, bạn sẽ nói gì với họ?'),
 'lost':('一年後回頭看，你會希望自己現在做了哪個選擇，即使它比較難？',"Looking back a year from now, which choice would you want to have made — even if it's the harder one?",'Một năm sau nhìn lại, bạn sẽ mong mình đã chọn điều gì lúc này, dù nó khó hơn?'),
 'anger':('這股氣在保護的，是你心裡哪一條重要的界線？',"What important boundary inside you is this anger protecting?",'Cơn giận này đang bảo vệ ranh giới quan trọng nào trong lòng bạn?'),
 'night':('晚上那段時間，你真正想要的是什麼？有沒有別的方式可以給自己？',"What do you really want from those late-night hours? Is there another way to give it to yourself?",'Khoảng thời gian buổi tối ấy, điều bạn thật sự muốn là gì? Có cách nào khác để tự cho mình điều đó không?'),
 'setback':('這段不順的日子，教會了你哪一件順的時候學不到的事？',"What has this rough stretch taught you that smooth times couldn't?",'Những ngày không thuận này đã dạy bạn điều gì mà lúc thuận không học được?'),
 'change':('新的環境裡，你希望自己保留哪一部分原本的樣子？',"In this new setting, which part of who you've been do you want to keep?",'Ở môi trường mới, bạn muốn giữ lại phần nào của con người vốn có của mình?'),
 'rest':('如果休息不需要理由，你今天最想怎麼休息？',"If rest needed no excuse, how would you most like to rest today?",'Nếu nghỉ ngơi không cần lý do, hôm nay bạn muốn nghỉ thế nào nhất?'),
 'gen':('最近有哪一件小事，讓你覺得日子還不錯？',"What small thing lately has made life feel all right?",'Gần đây có việc nhỏ nào khiến bạn thấy cuộc sống cũng không tệ?')}
STEPS={'calm':[('把擔心的事全部寫下來，一件一行。',"Write down everything you're worried about, one per line.",'Viết hết những điều đang lo ra giấy, mỗi điều một dòng.'),('在每一件旁邊標記：今天能做點什麼的畫一個圈，不能控制的畫一條線。',"Next to each, draw a circle if you can do something today, a line if it's out of your control.",'Bên cạnh mỗi điều, việc hôm nay làm được gì đó thì khoanh tròn, việc không kiểm soát được thì gạch một đường.'),('只挑一個圈，做五分鐘；畫線的，對自己說「先放著」。',"Pick just one circle and give it five minutes; for the lines, tell yourself “set it aside for now”.",'Chỉ chọn một vòng tròn, làm năm phút; những dòng bị gạch, nói với mình “tạm để đó”.')],
 'habit':[('把要做的事縮到兩分鐘就能完成的版本，例如「打開書讀一頁」。',"Shrink the task to a version you can finish in two minutes, like “open the book and read one page”.",'Thu việc cần làm lại thành phiên bản hai phút là xong, ví dụ “mở sách đọc một trang”.'),('把它接在一件每天都會做的事後面：「刷完牙，就……」。',"Attach it to something you already do every day: “After I brush my teeth, I…”.",'Gắn nó vào sau một việc ngày nào bạn cũng làm: “Đánh răng xong thì…”.'),('做完在日課打個勾，連續的勾會替你記得。',"Tick it off in 日課 when you're done; the run of ticks will remember for you.",'Làm xong thì đánh dấu trong 日課, chuỗi dấu tích sẽ nhớ giùm bạn.')],
 'study':[('先闔上書，憑記憶寫下剛讀過的重點，寫不出來的地方就是要複習的。',"Close the book and write the key points from memory; whatever you can't recall is what to review.",'Gấp sách lại, viết ra các ý chính vừa đọc theo trí nhớ; chỗ nào không viết ra được là chỗ cần ôn.'),('把錯的題目收進錯題本，隔一天、隔三天、隔一週再做一次。',"Put the questions you got wrong into your mistakes notebook and redo them after a day, three days and a week.",'Đưa các câu làm sai vào sổ lỗi sai, làm lại sau một ngày, ba ngày và một tuần.'),('每讀二十五分鐘就休息五分鐘，讓腦子有時間整理。',"Rest five minutes after every twenty-five minutes of study so your brain has time to sort things out.",'Cứ học hai mươi lăm phút thì nghỉ năm phút, để não có thời gian sắp xếp.')],
 'work':[('把手上的事全部列出來，不分大小。',"List everything on your plate, big or small.",'Liệt kê hết mọi việc đang có, không phân lớn nhỏ.'),('圈出今天最重要的三件，其他的先移到明天，或交給別人。',"Circle the three most important for today; move the rest to tomorrow or hand them to someone else.",'Khoanh ra ba việc quan trọng nhất hôm nay, còn lại dời sang mai hoặc giao cho người khác.'),('做第一件時，把手機放到看不到的地方，開一顆番茄鐘。',"When you start the first one, put your phone out of sight and start a pomodoro.",'Khi làm việc đầu tiên, để điện thoại ở chỗ không nhìn thấy và bật một Pomodoro.')],
 'voice':[('先寫下你最想讓對方知道的一句話。',"First write the one sentence you most want them to know.",'Trước tiên viết ra một câu bạn muốn người kia biết nhất.'),('再補兩個理由或例子，按順序排好。',"Add two reasons or examples and put them in order.",'Thêm hai lý do hoặc ví dụ, sắp xếp theo thứ tự.'),('找一個信任的人先講一次，或對著手機錄下來聽聽看。',"Say it once to someone you trust, or record it on your phone and listen back.",'Nói thử một lần với người bạn tin, hoặc ghi âm vào điện thoại rồi nghe lại.')],
 'meaning':[('寫下三件以前做了會覺得「時間過得好快」的事。',"Write down three things that used to make time fly.",'Viết ra ba việc trước đây làm thì thấy “thời gian trôi nhanh quá”.'),('從裡面挑一件，排進這週一個二十分鐘的空檔。',"Pick one and put it into a twenty-minute gap this week.",'Chọn một việc, xếp vào một khoảng trống hai mươi phút trong tuần này.'),('做完後記下那一刻的感覺，下週再決定要不要多一點。',"Afterwards, note how it felt, then decide next week whether to do more.",'Làm xong ghi lại cảm giác lúc đó, tuần sau mới quyết định có làm thêm không.')],
 'loss':[('允許自己每天留一小段時間想念，不必一直忍著。',"Let yourself set aside a little time each day to miss them; you don't have to keep holding it in.",'Cho phép mình mỗi ngày dành một chút thời gian để nhớ, không cần lúc nào cũng kìm nén.'),('做一件那個人或那段時光會希望你做的小事。',"Do one small thing that person, or that time, would have wanted for you.",'Làm một việc nhỏ mà người ấy, hay khoảng thời gian ấy, hẳn sẽ mong bạn làm.'),('找一個可以說說的人，或繼續寫信來，不必一個人消化。',"Find someone to talk to, or keep writing to me — you don't have to process this alone.",'Tìm một người để trò chuyện, hoặc tiếp tục viết thư, không cần một mình gánh hết.')],
 'love':[('先分清楚：你希望對方「知道」什麼，還是希望對方「做」什麼。',"First, sort out whether you want them to know something or to do something.",'Trước hết phân rõ: bạn muốn người kia “biết” điều gì, hay muốn họ “làm” điều gì.'),('用「我覺得……，因為……」開頭，說自己的感受，不評論對方。',"Start with “I feel…, because…” — talk about your feelings, not their faults.",'Mở đầu bằng “Mình thấy…, vì…”, nói về cảm xúc của mình, không phán xét người kia.'),('挑一個兩個人都不趕時間的時候說，說完先聽對方的。',"Choose a time when neither of you is rushed, and listen to them once you've spoken.",'Chọn lúc cả hai đều không vội để nói, nói xong thì nghe người kia trước.')],
 'doubt':[('寫下這週做到的三件事，再小都算。',"Write down three things you did this week, however small.",'Viết ra ba việc bạn đã làm được tuần này, nhỏ mấy cũng tính.'),('當腦中出現「我不夠好」，加上「我還在學」把句子說完。',"When “I'm not good enough” comes up, finish the sentence with “— I'm still learning”.",'Khi trong đầu hiện lên “mình chưa đủ tốt”, hãy nói nốt câu: “mình vẫn đang học”.'),('找一件一週內就看得到進步的小事，練習它。',"Pick something small where you can see progress within a week, and practise it.",'Chọn một việc nhỏ có thể thấy tiến bộ trong một tuần, và luyện tập nó.')],
 'lost':[('把選項寫下來，每一個寫一句「最好的情況」和「最壞的情況」。',"Write down your options, with one line each for the best case and the worst case.",'Viết ra các lựa chọn, mỗi cái ghi một câu “tình huống tốt nhất” và “tình huống xấu nhất”.'),('挑一個代價最小的方式試試看，例如先問人、先試一週。',"Try the option that costs least first — ask someone, or try it for a week.",'Thử cách ít tốn kém nhất trước, ví dụ hỏi người khác trước, hoặc thử một tuần.'),('試完再決定，給自己允許調整的空間。',"Decide after the trial, and give yourself room to adjust.",'Thử xong rồi mới quyết, cho mình khoảng trống để điều chỉnh.')],
 'anger':[('先離開現場，或做十次慢慢的呼吸，等身體的熱度降下來。',"Step away first, or take ten slow breaths, until the heat in your body comes down.",'Trước hết rời khỏi chỗ đó, hoặc thở chậm mười lần, chờ cơn nóng trong người hạ xuống.'),('寫下：發生了什麼、我感覺到什麼、我需要什麼。',"Write down: what happened, what I felt, what I need.",'Viết ra: chuyện gì đã xảy ra, mình cảm thấy gì, mình cần gì.'),('只針對「我需要什麼」，想一個今天能做的下一步。',"Looking only at “what I need”, think of one next step you can take today.",'Chỉ nhìn vào “mình cần gì”, nghĩ một bước tiếp theo có thể làm hôm nay.')],
 'night':[('把睡前想做的「屬於自己的事」挪到晚餐後，先給自己一段完整的時間。',"Move the “time for me” you crave at bedtime to after dinner, so you get a proper stretch of it.",'Dời “việc của riêng mình” mà bạn muốn làm trước khi ngủ lên sau bữa tối, để có một khoảng thời gian trọn vẹn.'),('設一個「收工時間」，時間到就關掉大燈和螢幕。',"Set a wind-down time, and when it comes, turn off the main lights and screens.",'Đặt một “giờ nghỉ tay”, đến giờ thì tắt đèn lớn và màn hình.'),('上床後如果還在想事情，就寫在紙上，交給明天。',"If you're still thinking once you're in bed, write it on paper and hand it to tomorrow.",'Lên giường rồi mà vẫn còn nghĩ ngợi, hãy viết ra giấy và giao cho ngày mai.')],
 'setback':[('先停下來休息一天，不急著證明什麼。',"Stop and rest for a day first; there's no rush to prove anything.",'Trước hết dừng lại nghỉ một ngày, không vội chứng minh gì.'),('寫下這次學到的一件事，和下次想調整的一件事。',"Write one thing you learned this time and one thing you'd adjust next time.",'Viết ra một điều học được lần này, và một điều muốn điều chỉnh lần sau.'),('挑一個最小、最確定做得到的下一步，今天就完成它。',"Pick the smallest next step you're sure you can do, and finish it today.",'Chọn bước tiếp theo nhỏ nhất, chắc chắn làm được, và hoàn thành nó ngay hôm nay.')],
 'change':[('先熟悉新環境裡的三件小事：一條路、一個地方、一個人。',"Get to know three small things in the new place first: a road, a spot, a person.",'Trước hết làm quen ba điều nhỏ ở nơi mới: một con đường, một chỗ, một người.'),('保留一個原本的習慣，讓變動裡有個固定的錨。',"Keep one old habit as a fixed anchor amid the change.",'Giữ một thói quen cũ làm chiếc neo cố định giữa đổi thay.'),('每週寫下一件「這週比上週順手」的事。',"Each week, write down one thing that went more smoothly than the week before.",'Mỗi tuần viết ra một việc “tuần này trôi chảy hơn tuần trước”.')],
 'rest':[('今天先刪掉一件不是非做不可的事。',"Today, cross off one thing that doesn't strictly need doing.",'Hôm nay trước hết gạch bỏ một việc không nhất thiết phải làm.'),('把休息排進行程，像對待會議一樣認真。',"Put rest in your schedule and treat it as seriously as a meeting.",'Đưa nghỉ ngơi vào lịch, nghiêm túc như với một cuộc họp.'),('今晚提早半小時上床，什麼都不做也可以。',"Go to bed half an hour earlier tonight; doing nothing is fine.",'Tối nay lên giường sớm nửa tiếng, không làm gì cũng được.')],
 'gen':[('寫下現在心裡最在意的一件事。',"Write down the one thing on your mind most right now.",'Viết ra điều bạn bận lòng nhất lúc này.'),('想一個今天能做的、最小的一步。',"Think of the smallest step you could take today.",'Nghĩ một bước nhỏ nhất có thể làm hôm nay.'),('做完後回來看看，心裡有沒有輕一點。',"Afterwards, check whether your heart feels a little lighter.",'Làm xong quay lại xem lòng có nhẹ hơn chút nào không.')]}
UI=[('想收到什麼樣的回信','What kind of reply would you like?','Bạn muốn nhận thư hồi âm thế nào?'),('都可以','Any','Sao cũng được'),('先陪陪我','Keep me company','Ở bên mình'),('具體做法','Practical steps','Cách làm cụ thể'),('換個角度','A new angle','Góc nhìn khác'),
 ('雁子會讀你的信，自己判斷最需要哪一種。',"The goose will read your letter and judge what you need most.",'Chim nhạn sẽ đọc thư và tự xem bạn cần điều gì nhất.'),
 ('回信會多陪你一些，先接住心情。',"The reply will stay with you more, holding your feelings first.",'Thư hồi âm sẽ ở bên bạn nhiều hơn, đón lấy cảm xúc trước.'),
 ('回信會給你三個清楚的步驟。',"The reply will give you three clear steps.",'Thư hồi âm sẽ đưa ra ba bước rõ ràng.'),
 ('回信會多談轉念，留一個問題給你想想。',"The reply will focus on a shift in perspective and leave you a question to think about.",'Thư hồi âm sẽ bàn nhiều về chuyển ý nghĩ và để lại một câu hỏi cho bạn suy ngẫm.')]
WIS=[('萬事起頭難，撐過開頭那一段，事情會慢慢站穩。',"Every beginning is hard; get through the start and things slowly find their feet.",'Vạn sự khởi đầu nan; qua được đoạn đầu, mọi việc sẽ dần vững lại.'),
 ('把一件難事拆成十件小事，今天先做第一件。',"Split one hard thing into ten small ones, and do the first today.",'Tách một việc khó thành mười việc nhỏ, hôm nay làm việc đầu tiên.'),
 ('先承擔，再找改變的方法；只要求別人改，力氣會漏掉。',"Take it on first, then find a way to change it; only demanding others change lets your strength leak away.",'Gánh vác trước, rồi tìm cách thay đổi; chỉ đòi người khác đổi, sức lực sẽ rò rỉ.'),
 ('跌一跤也有好處：哪裡要調整，看得清清楚楚。',"A fall has its uses: you can see clearly what needs adjusting.",'Vấp ngã cũng có cái hay: chỗ nào cần chỉnh, thấy rõ ràng.'),
 ('一次沒做成，退回來重新準備，換個方式再試。',"If it didn't work this time, step back, prepare again, and try another way.",'Lần này chưa thành, lùi lại chuẩn bị, đổi cách rồi thử lại.'),
 ('不順的時候，先照顧好自己，耐心等力量長出來。',"When things go wrong, look after yourself and wait patiently for your strength to grow.",'Khi không thuận, hãy chăm sóc mình trước, kiên nhẫn chờ sức lực lớn lên.'),
 ('不怕犯小錯，怕的是一直不敢開始。',"Small mistakes aren't the worry; never daring to start is.",'Không sợ lỗi nhỏ, chỉ sợ mãi không dám bắt đầu.'),
 ('很多時候不是做不好，而是想太多。',"Often it's not that you're doing badly — you're thinking too much.",'Nhiều khi không phải làm không tốt, mà là nghĩ quá nhiều.'),
 ('節制不是少了什麼，而是讓心有地方安定。',"Restraint doesn't take something away; it gives your heart somewhere to settle.",'Tiết chế không làm thiếu đi điều gì, mà cho lòng một chỗ để yên.'),
 ('學東西像染布，要反覆浸過，顏色才會留下來。',"Learning is like dyeing cloth: dip it again and again and the colour stays.",'Học như nhuộm vải, phải nhúng đi nhúng lại thì màu mới giữ được.'),
 ('心裡有真實在乎的事，日子就有方向。',"When there's something you truly care about, your days have direction.",'Trong lòng có điều thật sự trân trọng, ngày tháng sẽ có hướng đi.'),
 ('退一步，從旁人的角度看，事情常常沒那麼糾結。',"Step back and look as an outsider would; things are often less tangled.",'Lùi một bước, nhìn từ góc người ngoài, mọi chuyện thường không rối đến thế.'),
 ('不必每件事都圓滿，留一點未完成，明天才有想做的事。',"Not everything has to be complete; leave a little unfinished and tomorrow has something to look forward to.",'Không cần việc gì cũng trọn vẹn; để lại chút dang dở, ngày mai mới có điều muốn làm.'),
 ('走得再遠，也記得回家的路。',"However far you go, remember the way home.",'Đi xa đến đâu, cũng nhớ đường về nhà.')]
AI_MODE={'comfort':'- 這封信想先被陪伴：多花篇幅接住情緒、給安定感，方法只給一個很輕的小建議。',
 'act':'- 這封信想要具體做法：給三個清楚、今天就能開始的步驟，說明為什麼有用，篇幅可以短一些。',
 'view':'- 這封信想換個角度看：多著墨轉念與觀念上的鬆動，最後留一個可以想想的問題。',
 'auto':'- 先判斷對方此刻最需要哪一種：被陪伴、具體做法，或換個角度；以那一種為主，其他為輔。'}
