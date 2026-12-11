#!/usr/bin/env python3
"""把 tools/content/batch*.py 的內容寫進 src/studydesk.html（標記區塊之間），英越翻譯寫進 tools/i18n/en15.tsv、vi16.tsv。
用法：python3 tools/content/gen-content.py   （之後照常跑 build.py 與 build-i18n.py）"""
import os, re, json, glob, importlib.util
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'
J=lambda x: json.dumps(x, ensure_ascii=False)
BAN=re.compile('卦|卜|占卜|易學|易經|玄學|吉凶|凶|吉|算命|命理|運勢|爻|乾坤')
TR=[]  # (zh,en,vi)
def tr(t):
    zh,en,vi=t; TR.append((zh,en.replace('日課','Daily Practice'),vi.replace('日課','Nhật Khóa'))); return zh
def load(n):
    sp=importlib.util.spec_from_file_location(n, R+'tools/content/'+n+'.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
mods=[load(os.path.basename(f)[:-3]) for f in sorted(glob.glob(R+'tools/content/batch*.py'))]
MZX=[];TCH=[];CALM=[];W={};ADD={};NEW=[];SOOTHE=[];GENTLE=[];STEP_IN=[];WHY_IN=[];ASK_IN=[];ASK={};STEPS={};WIS=[];UI={};AI_MODE={};TCX={}
for m in mods:
    for k,v in getattr(m,'W',{}).items():
        src,loc,zh,en,vi=(v if len(v)==5 else (getattr(m,'SRC',''),)+tuple(v))
        W[k]=[src,tr((zh,en,vi)),loc]
    for k,ids in getattr(m,'ADD',{}).items(): ADD.setdefault(k,[]).extend(i for i in ids if i not in ADD.get(k,[]))
    for t in getattr(m,'NEW',[]): NEW.append(t)
    SOOTHE+= [tr(x) for x in getattr(m,'SOOTHE',[])]; GENTLE+=[tr(x) for x in getattr(m,'GENTLE',[])]
    STEP_IN+=[tr(x) for x in getattr(m,'STEP_IN',[])]; WHY_IN+=[tr(x) for x in getattr(m,'WHY_IN',[])]; ASK_IN+=[tr(x) for x in getattr(m,'ASK_IN',[])]
    for k,v in getattr(m,'ASK',{}).items(): ASK.setdefault(k,[]).append(tr(v))
    for k,v in getattr(m,'STEPS',{}).items(): STEPS.setdefault(k,[]).append([tr(x) for x in v])
    for k,v in getattr(m,'TC_ADD',{}).items(): TCX.setdefault(k,[]).extend(tr(x) for x in v)
    WIS+=[tr(x) for x in getattr(m,'WIS',[])]
    for x in getattr(m,'UI',[]): UI[x[0]]=tr(x)
    AI_MODE.update(getattr(m,'AI_MODE',{}))
    if getattr(m,'MZ',None):
        SR=m.SRCS
        for key,sk,mt in m.MZ: MZX.append((key,tr(mt),tr(SR[sk])))
    CALM+=[tr(x) for x in getattr(m,'CALM',[])]
    if getattr(m,'TEACHER',None):
        nm,(ne,nv),hint=m.TEACHER; TCH.append((nm,tr(hint))); TR.append((nm,ne,nv))
    for k,v in getattr(m,'TC',{}).items(): TCX.setdefault(k,[]).extend(tr(x) for x in v)
themes=[]; er={}; tc={}
for t in NEW:
    themes.append({'k':t['k'],'re':t['re'],'a':[tr(x) for x in t['a']],'aw':[tr(x) for x in t['aw']],'p':t['p'],'act':[tr(x) for x in t['act']]})
    er[t['k']]={'e':[tr(x) for x in t['e']],'r':[tr(x) for x in t['r']]}
    tc[t['k']]=[tr(x) for x in t['tc']]
for k,v in TCX.items(): tc.setdefault(k,[]).extend(v)
blockA=('const LT_W='+J(W)+';\nconst LT_ADD='+J(ADD)+';\n'
 'Object.entries(LT_ADD).forEach(([k,ids])=>{const t=LT_THEMES.find(x=>x.k===k);if(t)ids.forEach(i=>{if(LT_W[i]&&!t.p.includes(LT_W[i]))t.p.push(LT_W[i])})});\n'
 +''.join("LT_THEMES.push({k:%s,re:/%s/,a:%s,aw:%s,p:%s.map(i=>LT_W[i]),act:%s});\n"%(J(t['k']),t['re'],J(t['a']),J(t['aw']),J(t['p']),J(t['act'])) for t in themes))
blockB=('Object.assign(LT_ER,'+J(er)+');\n'
 'const LT_SOOTHE='+J(SOOTHE)+',LT_GENTLE='+J(GENTLE)+',LT_STEP_IN='+J(STEP_IN)+',LT_WHY_IN='+J(WHY_IN)+',LT_ASK_IN='+J(ASK_IN)+';\n'
 'const LT_ASK='+J(ASK)+',LT_STEPS='+J(STEPS)+';\n'
 'const LT_AI_MODE='+J(AI_MODE)+';\n'
 "// 回信方向：comfort 先陪伴、act 具體做法、view 換個角度；都可以時依信的語氣判斷，判斷不出就三者兼具\n"
 "function ltMode(text){const sc=re=>(text.match(re)||[]).length,c=sc(/好累|難過|想哭|哭了|撐不下去|崩潰|受不了|委屈|心好痛|好痛苦|難受|心累|好孤單/g),a=sc(/怎麼辦|該怎麼|怎麼做|如何|有什麼方法|有沒有辦法|建議|怎樣才|求救/g),v=sc(/是不是我|為什麼我|為什麼總是|總是|永遠|都是我的錯|一定是|應該要|不得不|一直都/g);const m=Math.max(c,a,v);if(!m)return 'mix';return m===c?'comfort':m===a?'act':'view'}\n")
blockC=('Object.assign(TC_LT,'+J(tc)+');\nconst TC_WIS='+J(WIS)+';\n'+('TC_CALM.push(...'+J(CALM)+');\n' if CALM else ''))
blockU=('const LT_WANT='+J([['auto',UI['都可以'],UI['雁子會讀你的信，自己判斷最需要哪一種。']],['comfort',UI['先陪陪我'],UI['回信會多陪你一些，先接住心情。']],['act',UI['具體做法'],UI['回信會給你三個清楚的步驟。']],['view',UI['換個角度'],UI['回信會多談轉念，留一個問題給你想想。']]])+',LT_WANT_L='+J(UI['想收到什麼樣的回信'])+';\n')
src=open(R+'src/studydesk.html',encoding='utf-8').read()
def put(name,code,anchor):
    global src
    a='/* @content:%s */\n'%name; b='/* @end:%s */\n'%name
    if a in src: src=re.sub(re.escape(a)+r'[\s\S]*?'+re.escape(b), lambda m:a+code+b, src)
    else:
        assert anchor in src, anchor; src=src.replace(anchor, a+code+b+anchor,1)
put('lt-a',blockA,'const LT_ER={')
put('lt-b',blockB+blockU,'const LT_COMP=')
put('tc',blockC,'function todayCoach(')
if MZX or TCH:
    mz=''.join('MZ_M[%s].push({m:%s,s:%s});\n'%(J(k),J(mt),J(sr)) for k,mt,sr in MZX)
    mz+=''.join('if(!MZ_TEACHERS.includes(%s))MZ_TEACHERS.push(%s);MZ_T_HINT[%s]=%s;\n'%(J(n),J(n),J(n),J(h)) for n,h in TCH)
    put('mz',mz,'function mzTeacherPick(')
open(R+'src/studydesk.html','w',encoding='utf-8').write(src)
# 禁用詞檢查（只檢查會顯示給使用者的內容）
bad=[z for z,e,v in TR if BAN.search(z)]
assert not bad, bad
seen=set();L_en=[];L_vi=[]
for z,e,v in TR:
    if z in seen: continue
    seen.add(z); L_en.append('='+z+'\t'+e); L_vi.append('='+z+'\t'+v)
open(R+'tools/i18n/en15.tsv','w',encoding='utf-8').write('\n'.join(L_en)+'\n')
open(R+'tools/i18n/vi16.tsv','w',encoding='utf-8').write('\n'.join(L_vi)+'\n')
print('strings',len(seen),'points',len(W),'themes+',len(themes))
