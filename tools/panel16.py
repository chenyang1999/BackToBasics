"""Chapter 16. Run this file with Python 3 to regenerate the self-contained SVG."""
from fractions import Fraction
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "插图资源库" / "离散结构" / "detail16.svg"
INK = "#112D43"
STEEL = "#486478"
GRID = "#9AB0BB"
GREEN = "#08786F"
MINT = "#E0F5ED"
RUST = "#B84422"
PEACH = "#FFEBE1"
BLUE = "#275D88"
ICE = "#EAF4FC"
PLUM = "#57468E"
VIOLET = "#F1EEFF"
WHITE = "#FFFFFF"

HH, NN = 10, 90
PH, PN = Fraction(4, 5), Fraction(1, 5)
HW, NW = HH * PH, NN * PN
WIN = HW + NW
ONE = HW / WIN
TWO = HW * PH / (HW * PH + NW * PN)
TP, FP = 100 * Fraction(90, 100), 9900 * Fraction(2, 100)
FLAG = TP + FP
PRECISION = TP / FLAG
assert (HW, NW, WIN, ONE, TWO) == (8, 18, 26, Fraction(4, 13), Fraction(16, 25))
assert (TP, FP, FLAG, PRECISION) == (90, 198, 288, Fraction(5, 16))

doc = [
    '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="665" viewBox="0 0 1200 665" role="img" aria-labelledby="title desc">',
    '<title id="title">同一份证据，怎样改变判断？</title>',
    '<desc id="desc">十名熟练玩家中八人赢，九十名新手中十八人赢。只看胜局，熟练者占二十六分之八。固定玩家、给定类型后独立连胜两局，熟练者占二十五分之十六。另一个例子中，二百八十八段标记录像只有九十段正中。</desc>',
    '<rect width="1200" height="665" fill="#fff"/>',
    '<g font-family="SimHei,Noto Sans CJK SC,sans-serif" fill="#112D43" stroke-linejoin="round" stroke-linecap="round">',
]
add = doc.append


def box(x, y, w, h, fill, stroke="none", r=5, sw=1.4, dash=""):
    dashed = f' stroke-dasharray="{dash}"' if dash else ''
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{dashed}/>')


def path(d, stroke=INK, sw=1.6, fill="none", dash=""):
    dashed = f' stroke-dasharray="{dash}"' if dash else ''
    add(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{dashed}/>')


def label(x, y, val, size=20, color=INK, weight=400, anchor="middle"):
    assert size >= 19
    add(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{color}">{escape(str(val))}</text>')


def arrow(x, y, X, color=INK, sw=1.9):
    path(f'M{x} {y} H{X-9}', color, sw)
    path(f'M{X-10} {y-5} L{X} {y} L{X-10} {y+5} Z', "none", 0, color)


def panel(key, x, y, w, h, header, hue, title, note=""):
    add(f'<g id="panel-{key}">')
    box(x, y, w, h, WHITE, INK, 9, 2)
    path(f'M{x+1} {y+9} Q{x+1} {y+1} {x+9} {y+1} H{x+w-9} Q{x+w-1} {y+1} {x+w-1} {y+9} V{y+38} H{x+1} Z', "none", 0, header)
    path(f'M{x} {y+38} H{x+w}', INK, 1.4)
    label(x+12, y+27, f'({key})', 22, hue, 700, "start")
    label(x+53, y+27, title, 22, INK, 700, "start")
    if note:
        label(x+w-13, y+26, note, 19, hue, 500, "end")


def end_panel():
    add('</g>')


def splitbar(x, y, w, h, share, left=GREEN, right=RUST):
    cut = round(float(share) * w, 3)
    box(x, y, cut, h, left, r=0)
    box(x+cut, y, w-cut, h, right, r=0)
    path(f'M{x+cut} {y} v{h}', WHITE, 2)


# The dot count and the hollow symbols encode the exact 2-by-2 table.
panel("a", 7, 7, 304, 398, "#CDE8FA", BLUE, "先抽到哪类玩家？")
label(159, 72, "100 人，每人各玩一局", 20, INK, 600)
box(35, 85, 249, 25, MINT, r=5)
box(35, 115, 249, 188, "#FFF6EF", r=5)
for j in range(100):
    is_h = j < HH
    won = j < HW if is_h else j-HH < NW
    color = GREEN if is_h else RUST
    x = 52 + (j % 10)*23.75
    y = 97.5 if is_h else 126+(j//10-1)*20.75
    fill = color if won else WHITE
    add(f'<circle cx="{x}" cy="{y}" r="7.35" fill="{fill}" stroke="{color}" stroke-width="1.9"/>')
for y, bot, co in [(86,109,GREEN),(116,302,RUST)]:
    path(f'M30 {y} H24 V{bot} H30',co,2.4)
for y, co, txt in [(326, GREEN, "熟练 10 人"), (326, RUST, "新手 90 人")]:
    x = 25 if co == GREEN else 168
    box(x,y-14,13,13,co,r=2)
    label(x+20,y,txt,19,co,600,"start")
path('M23 339 H295',GRID,1.2,'none','5 4')
label(159,364,'实心为胜，空心为负',19,STEEL)
label(159,391,'熟练占比  10 / 100 = 10%',19,BLUE,700)
end_panel()

panel("b",324,7,869,197,"#FFDCCB",RUST,"只看胜局，熟练玩家占几成？","先算各组胜局数，再换分母")
for y, who, rate, score, lose, co, bg in [
        (80,"熟练  10",80,HW,2,GREEN,MINT),
        (151,"新手  90",20,NW,72,RUST,PEACH)]:
    box(343,y-20,115,40,bg,co,5)
    label(400,y+7,who,21,co,700)
    arrow(459,y,561,co)
    label(509,y-8,f'× {rate}%',19,co,600)
    box(564,y-18,88,36,co,r=5)
    label(608,y+8,f'{score} 胜',22,WHITE,700)
    path(f'M608 {y+18} v5',GRID,1.3)
    label(608,y+40,f'{lose} 负',19,STEEL)
    path(f'M652 {y} H677 Q689 {y} 689 {y+(-12 if y>120 else 12)} V123',co,2)
arrow(689,123,719)
box(722,68,172,112,ICE,BLUE,6,1.6,'6 3')
label(808,94,'全部胜局',20,BLUE,600)
label(808,127,f'{HW} + {NW} = {WIN}',22,INK,700)
splitbar(739,143,138,16,ONE)
arrow(895,123,920)
box(923,58,252,132,'#F4FAFB','#8FB3C1',6)
label(1049,87,'P(熟练｜赢)',21,INK,600)
label(1049,123,'8 / 26 = 4 / 13',26,GREEN,700)
label(1049,170,f'≈ {100*float(ONE):.2f}%',34,GREEN,700)
end_panel()

panel("c",324,214,869,191,"#BCEBDD",GREEN,"同一位玩家又赢了一局","给定类型后两局独立。胜算倍率 80% ÷ 20% = 4")
for i,(title, hw, nw, share, pct) in enumerate([
        ("开局前",1,9,Fraction(1,10),'10%'),
        ("一胜后",4,9,ONE,'30.77%'),
        ("两胜后",16,9,TWO,'64%')]):
    x=343+301*i
    box(x,263,229,130,'#F8FAFB' if i<2 else MINT,GRID if i<2 else GREEN,6)
    label(x+114.5,288,title,20,INK,700)
    label(x+114.5,318,f'熟练 {hw}  比  新手 {nw}',20,INK)
    splitbar(x+14,330,201,13,share)
    approx = '≈' if i==1 else '='
    label(x+114.5,376,f'{hw} / {hw+nw} {approx} {pct}',22,GREEN,700)
    if i<2:
        arrow(x+233,329,x+297,BLUE,2.1)
        label(x+265,317,'× 4',21,BLUE,700)
        label(x+265,360,'胜算',19,STEEL)
end_panel()

panel("d",7,415,1186,243,"#E0DAF9",PLUM,"换成录像检测，为什么误报反而更多？","正中片段只占 1%。先分两组，再汇总各自被标记的数量")
# A film frame stands for the whole library. Branches are counts rather than scales.
box(25,480,145,152,VIOLET,'#A49ACA',6)
box(61,495,73,49,INK,r=3)
box(66,504,63,31,WHITE,r=1)
for j in range(6):
    for y in [498,538]:
        box(66+11*j,y,7,3,WHITE,r=0)
path('M91 509 L108 519.5 L91 530 Z','none',0,PLUM)
label(97,578,'10 000',28,PLUM,700)
label(97,610,'段录像',21,INK)
path('M170 556 H189 V509 H199 M189 556 V601 H199',INK,1.8)
for y,name,count,rate,res,detail,co,bg in [
        (509,'正中片段','100 段','检出 90%',TP,'正确标记',GREEN,MINT),
        (601,'普通片段','9 900 段','误标 2%',FP,'错误标记',RUST,PEACH)]:
    arrow(199,y,215)
    box(218,y-35,135,70,bg,co,6)
    label(286,y-7,name,20,co,700)
    label(286,y+21,count,21,INK,600)
    label(422,y-9,rate,20,co,600)
    arrow(354,y,490,co)
    box(493,y-35,140,70,bg,co,6)
    label(563,y-8,detail,19,co)
    label(563,y+22,f'{res} 段',24,co,700)
    path(f'M633 {y} H650 Q666 {y} 666 {y+(-16 if y>550 else 16)} V556',co,2)
arrow(666,556,697)
box(700,474,216,163,"#F9F8FE","#A798D1",6,1.6,'6 4')
label(808,503,'全部标记',20,PLUM,700)
label(808,537,'90 + 198 = 288',23,INK,700)
splitbar(717,553,182,20,PRECISION)
label(808,606,'只在标记里找正中',19,PLUM)
arrow(917,556,940)
label(1063,501,'标记的精确率',21,PLUM,700)
label(1063,543,'90 / 288',30,GREEN,700)
label(1063,585,'= 31.25%',33,GREEN,700)
label(1063,624,'召回率为 90 / 100',19,STEEL)
end_panel()
add('</g></svg>')
if __name__=='__main__':
    OUT.parent.mkdir(exist_ok=True, parents=True)
    OUT.write_text('\n'.join(doc)+'\n',encoding='utf-8')
