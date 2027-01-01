"""Rebuild the first chapter's vector teaching plate with the Python standard library."""
from html import escape
from itertools import product
from math import cos, pi, sin
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "插图资源库" / "离散结构" / "detail01.svg"
ink, line, steel = "#132D41", "#365267", "#415F72"
teal, green, mint = "#006960", "#0F8878", "#DDF5EB"
orange, rust, peach = "#C64A25", "#9E321B", "#FFE9DE"
violet, lilac = "#5C4293", "#F0E9FF"
grey, blue, white = "#EAF0F5", "#D6ECFF", "#FFFFFF"

out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="665" viewBox="0 0 1200 665" role="img" aria-labelledby="title desc">',
       '<title id="title">从第 17 行到整份回放，怎样检验发星规则？</title>',
       '<desc id="desc">第 17 行停在第 3 格且未确认，应得和实得均为零。真值表区分且与或。得分必在青区仅在得分且在区外时被推翻。另一份四行回放中，第三行多发、第四行漏发，总数仍然相同。</desc>',
       '<g font-family="SimHei,Noto Sans CJK SC,sans-serif" stroke-linecap="round" stroke-linejoin="round">']
add = out.append


def rect(x, y, w, h, fill=white, stroke="none", radius=5, width=1.5, dashed=False):
    d = ' stroke-dasharray="5 4"' if dashed else ''
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"{d}/>')


def txt(x, y, label, size=20, color=ink, bold=False, anchor="middle"):
    """Use baselines explicitly. Text stays editable and searchable in the SVG."""
    assert size >= 19
    add(f'<text x="{x}" y="{y}" font-size="{size}px" fill="{color}" text-anchor="{anchor}" font-weight="{700 if bold else 400}">{escape(str(label))}</text>')


def path(d, color=line, width=2, fill="none"):
    add(f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="{fill}"/>')


def seg(x, y, x2, y2, color=line, width=2):
    path(f'M{x} {y} L{x2} {y2}', color, width)


def arrow(x, y, x2, color=line, thick=2.4):
    seg(x, y, x2-8, y, color, thick)
    path(f'M{x2-10} {y-5} L{x2} {y} L{x2-10} {y+5}Z', color, 1, color)


def dot(x, y, r, fill, stroke="none", width=1.6):
    add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')


def star(x, y, on):
    xy = [(x+(11 if j%2 == 0 else 5.1)*sin(j*pi/5),
           y-(11 if j%2 == 0 else 5.1)*cos(j*pi/5)) for j in range(10)]
    path("M"+" L".join(f"{a:.2f} {b:.2f}" for a,b in xy)+"Z",
         "#985C0C" if on else "#8BA0AE", 1.6, "#FFD364" if on else white)


def header(x, y, w, h, label, color, note=""):
    rect(x, y, w, h, white, "none", 10)
    path(f'M{x} {y+37} v-27 q0 -10 10 -10 h{w-20} q10 0 10 10 v27Z', "none", 0, color)
    rect(x,y,w,h,"none",ink,10,2)
    seg(x, y+37, x+w, y+37, ink, 1.5)
    txt(x+14, y+26, label, 22, ink, True, "start")
    if note:
        txt(x+w-15, y+25, note, 19, line, False, "end")


def tick(x, y, passed):
    if passed:
        path(f'M{x-7} {y} l5 5 l10 -12',teal,3)
    else:
        path(f'M{x-6} {y-6} l12 12 M{x-6} {y+6} l12 -12',rust,3)


def lamp(x, y, on):
    co = "#955907" if on else steel
    if on:
        for deg in range(-90,91,45):
            t=deg*pi/180
            seg(x+20*sin(t),y-20*cos(t),x+26*sin(t),y-26*cos(t),"#CC8308",2.3)
    path(f'M{x-7} {y+16} v-4 a15 15 0 1 1 14 0 v4Z',co,2,"#FFDF74" if on else grey)
    path(f'M{x-5} {y-3} l5 6 l5 -6 M{x} {y+3} v12',co,1.8)
    for dy,r in [(20,6),(24,4)]:
        seg(x-r,y+dy,x+r,y+dy,co,2.4)


def bit(x,y,v):
    rect(x-15, y-14, 30,28,teal if v else grey,"none",5)
    txt(x,y+7,v,21,white if v else steel,True)


# (a) A concrete, time-stamped row. The cursor is on a valid boundary-inclusive scale.
rect(0,0,1200,665,white,radius=0)
header(3,3,390,292,"(a) 命题   第 17 行记录了什么？",blue)
txt(198,66,"青区含第 2、3、4 格",19,teal,True)
path("M124 80 V73 H272 V80",teal,1.7)
for j in range(7):
    x=23+j*50
    active=2<=j<=4
    rect(x,83,48,39,teal if j==3 else mint if active else grey,teal if active else "#A9BCCA",4)
    txt(x+24,110,j,24,white if j==3 else teal if active else ink,True)
path("M188 138 L197 125 L206 138Z",orange,1,orange)
for j,(letter,label,seen,state) in enumerate([
        ("P","在青区","第 3 格",1),("C","按下确认","松开",0),("D","实际得分","零颗星",0)]):
    y=165+j*46
    rect(20,y-19,356,39,mint if state else "#F3F6F9",radius=6)
    dot(44,y,15,teal if state else line)
    txt(44,y+7,letter,21,white,True)
    txt(73,y+7,label,20,ink,True,"start")
    txt(217,y+7,seen,20,line)
    arrow(265,y,294,steel,1.7)
    txt(333,y+7,"1 真" if state else "0 假",20,teal if state else steel,True)

# (b) Reuse exactly the same two input bits, drawing two independent circuits.
header(407,3,790,292,"(b) 组合逻辑   同一行，为什么只亮一盏灯？","#FFE39D","浅绿行对应第 17 行")
for j,(name,result) in enumerate([("且",0),("或",1)]):
    cy=100+94*j
    rect(423,cy-40,351,80,"#F8FBFE" if not j else "#FFFBED","#A4B5C0",7,1.3,True)
    for val,dy,letter in [(1,-18,"P"),(0,18,"C")]:
        y=cy+dy
        co=teal if val else steel
        txt(459,y+7,f"{letter}={val}",21,co,True)
        seg(490,y,510,y,co)
        seg(510,y,543,y if val else y-14,co,3.2)
        seg(544,y,570,y,co)
        for x in (510,544):
            dot(x,y,3.7,white,co,2)
    if not j:
        path(f"M570 {cy-29} h33 a29 29 0 0 1 0 58 h-33 Z",line,2,blue)
    else:
        path(f"M562 {cy-29} Q617 {cy-29} 635 {cy} Q617 {cy+29} 562 {cy+29} Q580 {cy} 562 {cy-29} Z",line,2,"#FFEBB5")
    txt(599,cy+8,name,23,ink,True)
    arrow(636,cy,663,teal if result else steel)
    lamp(692,cy-2,result)
    txt(744,cy+8,"H=1" if j else "S=0",21,rust if j else steel,True)

rect(793,58,385,178,"#F7FAFC","#809BAC",6)
rect(793,58,385,36,"#E2EDF5",radius=5)
cols=(817,863,940,1048,1140)
for x,title in zip(cols,("P","C","S=P∧C","H=P∨C","¬S")):
    txt(x,83,title,21,ink,True)
for j,(p,c) in enumerate(product([0,1],repeat=2)):
    y=112+35*j
    s,h=p & c,p | c
    if (p,c)==(1,0):
        rect(794,y-17,383,35,mint,radius=0)
    seg(794,y-18,1177,y-18,"#9DB1BD",1)
    for x,val in zip(cols,(p,c,s,h,1-s)):
        txt(x,y+7,val,22,teal if val else steel,True)
for x in (840,886,995,1102):
    seg(x,59,x,235,"#A5BAC7",1)
txt(601,272,"成功灯 S 灭，高亮灯 H 亮",20,ink,True)
txt(985,272,"¬S 表示未成功，少过一关就为真",20,line)

# (c) Rows are truth values of the antecedent; columns are the consequent.
header(3,308,390,354,"(c) 条件命题   哪种记录能推翻它？","#FFCDBA")
rect(22,362,121,39,"#EAF1FA",line)
rect(240,362,133,39,mint,teal)
txt(82,389,"D 得分",22,ink,True)
txt(306,389,"P 在青区",22,teal,True)
arrow(151,383,233,ink,2.5)
txt(191,374,"必定",19)
txt(61,437,"D ⇒ P",22,ink,True)
for j,p in enumerate([1,0]):
    txt(171+136*j,437,f"P = {p}",21,line,True)
bad=[]
for i,d in enumerate([1,0]):
    y=472+52*i
    txt(60,y+7,f"D = {d}",21,line,True)
    for j,p in enumerate([1,0]):
        x=171+136*j
        valid=not d or bool(p)
        chosen=(d,p)==(0,1)
        if not valid: bad.append((d,p))
        rect(x-64,y-23,128,46,peach if not valid else mint if chosen else "#F1F7F7",
             rust if not valid else teal if chosen else "#ADCAC8",5,2 if not valid or chosen else 1.1)
        tick(x-47,y,valid)
        txt(x+10,y+7,"第17行" if chosen else "真" if valid else "唯一反例",20,teal if valid else rust,True)
assert bad==[(1,0)]
seg(20,562,376,562,"#B8C9D4",1.4)
txt(198,592,"得分却在青区外，才是反例。",21,rust,True)
txt(198,630,"第 17 行没得分，符合这句承诺。",20,line)

# (d) Four independent replay rows, with scores computed from P and C.
header(407,308,790,354,"(d) 充要条件   总分对得上，逐行也对吗？","#DCD3FA","操作成功 S 与实际得分 D")
x0,y0=424,363
rect(x0,y0,432,208,white,line,5)
rect(x0+1,y0+1,430,39,"#EDE9FB",radius=4)
cols=(458,515,564,627,708,796)
for x,title in zip(cols,("次序","P","C","应得 S","实得 D","检查")):
    txt(x,390,title,19,ink,True)
trials=[(1,1,1),(1,0,0),(0,1,1),(1,1,0)]
required=[p&c for p,c,_ in trials]
actual=[d for _,_,d in trials]
for i,(p,c,d) in enumerate(trials):
    y=424+i*42
    s=required[i]
    verdict="多发" if d>s else "漏发" if d<s else "相符"
    co=rust if d>s else violet if d<s else teal
    rect(425,y-20,430,40,peach if d>s else lilac if d<s else "#F4F8FA" if i%2 else white,radius=2)
    seg(425,y-21,855,y-21,"#ADC1CE",1)
    txt(cols[0],y+7,i+1,21,ink,True)
    for x,v in zip(cols[1:3],(p,c)):
        bit(x,y,v)
    for x,v in zip(cols[3:5],(s,d)):
        star(x-11,y,v)
        txt(x+12,y+7,v,21,ink,True)
    txt(cols[5],y+7,verdict,20,co,True)
for x in [490,539,587,668,749]:
    seg(x,365,x,568,"#B6C7D0",1)
for j,(title,lhs,rhs,explain,co,bg) in enumerate([
        ("必要条件","D","S","第 3 次得分，却没成功",rust,peach),
        ("充分条件","S","D","第 4 次成功，却没得分",violet,lilac)]):
    y=363+j*109
    rect(876,y,304,99,bg,co,7,1.4)
    txt(940,y+34,title,21,co,True)
    for x,letter in ((1025,lhs),(1146,rhs)):
        dot(x,y+27,18,white,co)
        txt(x,y+34,letter,22,co,True)
    arrow(1050,y+27,1121,co,2.6)
    txt(1028,y+78,explain,21,ink)
assert sum(required)==sum(actual)==2
assert [i+1 for i,(s,d) in enumerate(zip(required,actual)) if s!=d]==[3,4]
rect(424,587,756,57,"#EDF3F9",radius=7)
txt(461,623,"应得",20,line,True)
txt(620,623,"实得",20,line,True)
for x in [499,530,657,688]:
    star(x,615,True)
txt(575,624,"=",25,line,True)
seg(723,596,723,635,"#9DB3C2",1.5)
txt(953,623,"逐行核对 S ⇔ D，发现一次多发、一次漏发",20,ink,True)
add("</g></svg>")
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text("\n".join(out)+"\n",encoding="utf-8")
