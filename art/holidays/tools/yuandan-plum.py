import math, random
random.seed(11)
INK='#5a4b3e'; PAPER='#f6f3ee'
out=[]
def P(d,w=.8,fill='none'): out.append(f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
def f(v): return f'{v:.2f}'
def catmull(pts):
    d=f'M{f(pts[0][0])} {f(pts[0][1])}'
    for i in range(len(pts)-1):
        p0=pts[max(i-1,0)];p1=pts[i];p2=pts[i+1];p3=pts[min(i+2,len(pts)-1)]
        c1=(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6);c2=(p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6)
        d+=f' C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(p2[0])} {f(p2[1])}'
    return d
def branch(pts,w0,w1,hatch=True,lw=.75):
    n=len(pts);L=[];R=[];nor=[]
    for i,(x,y) in enumerate(pts):
        a=pts[max(i-1,0)];b=pts[min(i+1,n-1)];dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy) or 1
        nx,ny=-dy/l,dx/l;w=(w0+(w1-w0)*i/(n-1))/2*(1+random.uniform(-.12,.12))
        L.append((x+nx*w,y+ny*w));R.append((x-nx*w,y-ny*w));nor.append((nx,ny,w))
    P(catmull(L),lw);P(catmull(R),lw)
    P(f'M{f(L[-1][0])} {f(L[-1][1])} Q{f(pts[-1][0]+(pts[-1][0]-pts[-2][0])*.15)} {f(pts[-1][1]+(pts[-1][1]-pts[-2][1])*.15)} {f(R[-1][0])} {f(R[-1][1])}',lw)
    if hatch:
        for i in range(1,n-1):
            x,y=pts[i];nx,ny,w=nor[i]
            if w<1.1: continue
            for t in (0,.5):
                j=min(i+1,n-1);xx=x+(pts[j][0]-x)*t;yy=y+(pts[j][1]-y)*t
                P(f'M{f(xx-nx*w*.95)} {f(yy-ny*w*.95)} L{f(xx-nx*w*.25)} {f(yy-ny*w*.25)}',.45)
    return L,R
def twig(pts,lw=.7): P(catmull(pts),lw)
def flower(cx,cy,r=4.6,rot=0):
    d='';pts=[]
    for k in range(5):
        a=math.radians(rot+k*72-90);b=math.radians(rot+(k+1)*72-90)
        n0=(cx+r*.42*math.cos(a-math.radians(36)),cy+r*.42*math.sin(a-math.radians(36)))
        n1=(cx+r*.42*math.cos(a+math.radians(36)),cy+r*.42*math.sin(a+math.radians(36)))
        c1=(cx+r*1.18*math.cos(a-math.radians(30)),cy+r*1.18*math.sin(a-math.radians(30)))
        c2=(cx+r*1.18*math.cos(a+math.radians(30)),cy+r*1.18*math.sin(a+math.radians(30)))
        if k==0: d+=f'M{f(n0[0])} {f(n0[1])}'
        d+=f' C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(n1[0])} {f(n1[1])}'
    P(d+'Z',.7,PAPER)
    for k in range(7):
        a=math.radians(rot+k*51.4+10);l=r*.55
        P(f'M{f(cx)} {f(cy)} L{f(cx+l*math.cos(a))} {f(cy+l*math.sin(a))}',.4)
        out.append(f'<circle cx="{f(cx+l*math.cos(a))}" cy="{f(cy+l*math.sin(a))}" r=".42" fill="{INK}"/>')
    out.append(f'<circle cx="{f(cx)}" cy="{f(cy)}" r=".9" fill="{INK}"/>')
def side(cx,cy,r=4,rot=0):
    c,s=math.cos(math.radians(rot)),math.sin(math.radians(rot))
    T=lambda x,y:(cx+x*c-y*s,cy+x*s+y*c)
    pts=[T(-r,0),T(-r*.9,-r*.9),T(0,-r*1.05),T(r*.9,-r*.9),T(r,0)]
    a,b1,b2,b3,e=pts
    P(f'M{f(a[0])} {f(a[1])} Q{f(b1[0])} {f(b1[1])} {f(b2[0])} {f(b2[1])} Q{f(b3[0])} {f(b3[1])} {f(e[0])} {f(e[1])} Q{f(T(0,r*.8)[0])} {f(T(0,r*.8)[1])} {f(a[0])} {f(a[1])}Z',.7,PAPER)
    m1=T(-r*.35,-r*.95);m2=T(r*.35,-r*.95);P(f'M{f(T(-r*.2,-r*.1)[0])} {f(T(-r*.2,-r*.1)[1])} L{f(m1[0])} {f(m1[1])} M{f(T(r*.2,-r*.1)[0])} {f(T(r*.2,-r*.1)[1])} L{f(m2[0])} {f(m2[1])}',.45)
    k1=T(-r*.5,r*.55);k2=T(0,r*1.1);k3=T(r*.5,r*.55)
    P(f'M{f(k1[0])} {f(k1[1])} L{f(k2[0])} {f(k2[1])} L{f(k3[0])} {f(k3[1])}',.55)
def bud(cx,cy,r=1.9,rot=0):
    out.append(f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(r)}" ry="{f(r*1.2)}" transform="rotate({rot} {f(cx)} {f(cy)})" fill="{PAPER}" stroke="{INK}" stroke-width=".65"/>')
    a=math.radians(rot+90);bx,by=cx+math.cos(a)*r*1.1,cy+math.sin(a)*r*1.1
    P(f'M{f(bx-1.3)} {f(by-.5)} Q{f(bx)} {f(by+1.4)} {f(bx+1.3)} {f(by-.5)}',.55)

# ---- 瓶（膽瓶）----
cx=88
prof=[(82,5.6),(85,5.0),(90,4.7),(97,5.1),(103,6.6),(109,10),(115,15),(122,19.3),(130,22),(138,22.6),(145,21),(151,17.4),(156,13.2),(159,11.6),(161,12.2)]
Lp=[(cx-w,y) for y,w in prof];Rp=[(cx+w,y) for y,w in prof]
P(catmull(Lp),.85);P(catmull(Rp),.85)
P(f'M{cx-5.6} 82 A5.6 1.5 0 0 0 {cx+5.6} 82 A5.6 1.5 0 0 0 {cx-5.6} 82Z',.75,PAPER)
P(f'M{cx-12.2} 161 Q{cx} 163.4 {cx+12.2} 161',.8)
def ring(y,w,lw=.6): P(f'M{f(cx-w)} {y} Q{cx} {f(y+w*.16)} {f(cx+w)} {y}',lw)
def W(y):
    for i in range(len(prof)-1):
        if prof[i][0]<=y<=prof[i+1][0]:
            t=(y-prof[i][0])/(prof[i+1][0]-prof[i][0]);return prof[i][1]+(prof[i+1][1]-prof[i][1])*t
ring(86,W(86));out.append('<g clip-path="url(#vc)">');ring(116,W(116),.55);ring(124.5,W(124.5),.55)
ring(147,W(147),.55);ring(149.3,W(149.3),.4);ring(156.5,W(156.5),.45)
# 肩部回紋帶
for k in range(-3,4):
    x=cx+k*5.6;y=118.2+abs(k)*.35;u=1.15
    P(f'M{f(x-2.2*u)} {f(y+4.6*u)} L{f(x-2.2*u)} {f(y)} L{f(x+2.2*u)} {f(y)} L{f(x+2.2*u)} {f(y+3.4*u)} L{f(x-.6*u)} {f(y+3.4*u)} L{f(x-.6*u)} {f(y+1.5*u)} L{f(x+.8*u)} {f(y+1.5*u)}',.45)
# 下部蓮瓣紋
for x in [cx-16,cx-8,cx,cx+8,cx+16]:
    h=8 if abs(x-cx)<12 else 6
    P(f'M{f(x-4.3)} 146.6 C{f(x-4.3)} {f(146.6-h*.7)} {f(x-1.2)} {f(146.6-h)} {f(x)} {f(146.6-h*1.05)} C{f(x+1.2)} {f(146.6-h)} {f(x+4.3)} {f(146.6-h*.7)} {f(x+4.3)} 146.6',.55)
    P(f'M{f(x-2.2)} 146.4 C{f(x-2.2)} {f(146.6-h*.5)} {f(x-.6)} {f(146.6-h*.7)} {f(x)} {f(146.6-h*.75)} C{f(x+.6)} {f(146.6-h*.7)} {f(x+2.2)} {f(146.6-h*.5)} {f(x+2.2)} 146.4',.4)
# 瓶右側陰影排線（木刻）
for y in range(88,160,2):
    w=W(y+.0)
    if w is None: continue
    x0=cx+w*(.64 if y>104 else .5);x1=cx+w-.8
    if 116<y<125 or 138<y<150: x0=cx+w*.84
    if x1-x0>1: P(f'M{f(x0)} {y} L{f(x1)} {f(y+.5)}',.38)
out.append('</g>')
# ---- 木座 ----
P(f'M{cx-20} 162 L{cx+20} 162 C{cx+23} 162 {cx+24.5} 163.6 {cx+24.5} 165.2 L{cx-24.5} 165.2 C{cx-24.5} 163.6 {cx-23} 162 {cx-20} 162Z',.9,PAPER)
P(f'M{cx-23.5} 165.2 C{cx-22.5} 168 {cx-20.5} 169 {cx-18} 169.4 C{cx-15} 169.8 {cx-14} 168.2 {cx-11} 168.2 L{cx+11} 168.2 C{cx+14} 168.2 {cx+15} 169.8 {cx+18} 169.4 C{cx+20.5} 169 {cx+22.5} 168 {cx+23.5} 165.2',.85)
P(f'M{cx-18} 169.4 L{cx-18.6} 172.4 M{cx+18} 169.4 L{cx+18.6} 172.4 M{cx-21} 172.4 L{cx-16} 172.4 M{cx+16} 172.4 L{cx+21} 172.4',.8)
for x in range(cx+8,cx+23,2): P(f'M{x} 165.8 L{x-1} 167.8',.35)
P(f'M{cx-5} 166.8 Q{cx} 165.6 {cx+5} 166.8',.45)
# ---- 梅枝 ----
# 老幹：從瓶口出，折向左上，再一折
main=[(87.6,84),(86.2,76),(83.2,70),(78.4,65.6),(75.6,58.6),(71.4,53.6),(64.4,50.2),(59.4,43.4),(57.6,35.6),(52.6,29.6),(46,25.4),(40,19)]
branch(main,6.4,1.4)
for x,y,rx,ry,ro in [(79.6,66.2,1.6,1.1,40),(71.8,53.4,1.4,1,20),(59.6,43.8,1.3,.9,70)]:
    out.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" transform="rotate({ro} {x} {y})" fill="{INK}"/>')
# 由老幹分出、向右上伸展的長枝
b2=[(84,69),(90.4,63.4),(97.6,59.6),(101,52),(104,44.6),(110.4,39.6),(115,32),(116.6,24),(121,17)]
branch(b2,3.6,1.0)
# 向右的短枝（壓低，平衡構圖）
b3=[(89.2,82),(95.6,78.6),(103.4,77),(111.4,73.4),(118.6,68),(126,65.4),(132,60)]
branch(b3,2.8,.9)
# 細枝（梅的新枝，直挺）
for t in [[(71.4,53.6),(65,57),(58,58.6),(51,61.6)],[(57.6,35.6),(51.6,37.6),(45.6,36.6)],[(104,44.6),(110,44),(116,41),(122,37)],[(115,32),(111.6,25.6),(110.4,19)],[(111.4,73.4),(114.6,78),(120,80.6)],[(118.6,68),(121,61.6),(124.6,56.4)],[(75.6,58.6),(79.6,53.6),(80.6,47.6)],[(46,25.4),(40.6,29),(35,30)],[(97.6,59.6),(96,52.6),(93.6,47)]]:
    twig(t,.7)
for x,y,r,ro in [(40,19,4.9,8),(35,30,4.3,30),(51,61.6,4.5,-10),(65,57,4.0,40),(80.6,47.6,4.3,15),(121,17,4.8,-5),(104,44.6,4.0,20),(122,37,4.5,0),(132,60,4.7,12),(120,80.6,4.2,-20),(93.6,47,4.1,35),(57.6,35.6,3.9,5)]:
    flower(x,y,r,ro)
for x,y,r,ro in [(110.4,19,3.7,-15),(45.6,36.6,3.4,-40),(124.6,56.4,3.5,10),(75,61,3.3,-60),(113,72,3.3,80),(98,59,3.2,-80)]:
    side(x,y,r,ro)
for x,y,ro in [(48,26,-20),(58,58.6,0),(110,44,30),(114.6,78,60),(111.8,26,-10),(91,62,40),(69,51,-30),(116.6,24,10),(104,76.6,90),(62,46,-50),(100,52,20),(127,64,-30),(85,73,10)]:
    bud(x,y,1.7,ro)
clipd=catmull(Lp)+' L'+' L'.join(f'{f(x)} {f(y)}' for x,y in reversed(Rp))+'Z'
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 176 176" width="176" height="176"><defs><clipPath id="vc"><path d="{clipd}"/></clipPath><filter id="r" x="-2%" y="-2%" width="104%" height="104%"><feTurbulence type="fractalNoise" baseFrequency="1.4" numOctaves="1" seed="5"/><feDisplacementMap in="SourceGraphic" scale=".55"/></filter></defs><rect width="176" height="176" fill="{PAPER}"/><g filter="url(#r)">'+''.join(out)+'</g></svg>'
open('/tmp/claude-0/s/334020930546/scratchpad/plum2/plum.svg','w').write(svg)
