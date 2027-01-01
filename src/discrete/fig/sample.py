start('11b','数字 3 是格号，下面两个 1 是判断结果。它们记录的是两件不同的事。')
for x,t,lab in [(15,'2 ≤ 3','到达左边界'),(167,'3 ≤ 4','没有越过右边界'),(319,'P = 1','两项都通过')]:
 rect(x,27,126,96,white)
 txt(x+63,53,lab,11,dim)
 txt(x+63,85,t,17,teal)
 txt(x+63,109,'真　1' if x!=319 else '在青区',11,amber)
for x in [154,306]:txt(x,82,'且' if x==154 else '得',12,ink)
end()
start('12b','拿同样的两个输入接两种开关。上面两处都接通才亮，下面只需通一路。')
for y,t in [(40,'与'),(110,'或')]:
 txt(33,y+5,t,15,ink);ln(62,y,123,y,teal,2)
 if y==40:
  ln(123,y,179,y,teal,2);ln(179,y,260,y,teal,2);ln(260,y,313,y-18,amber,2);ln(313,y,373,y,gray,2)
  for x in (123,179,260,313):dot(x,y,3,ink)
  txt(150,23,'P = 1',11,teal);txt(282,65,'C = 0',11,amber)
 else:
  for a in (y-17,y+17):
   ln(123,a,182,a,teal,2);ln(182,a,264,a-(14 if a>y else 0),amber if a>y else teal,2)
   ln(264,a,313,a,teal if a<y else gray,2)
   dot(182,a,3,ink);dot(264,a,3,ink)
  ln(123,93,123,127,teal,2);ln(313,93,313,127,teal,2);ln(313,y,373,y,teal,2)
  txt(224,85,'P = 1',10,teal);txt(224,143,'C = 0',10,amber)
 dot(383,y,12,gray if y==40 else gold);txt(422,y+4,'灭 0' if y==40 else '亮 1',12,ink)
end()
tree('13b','检查承诺时先问有没有发星。沿上边那条路走，才需要再检查位置。','查看 D',['已发星','未发星'],'P 真　守约','P 假　违约','P 真　未触发','P 假　未触发')
start('14b','相同的总分，两份不同的获奖名单。上排橙圈是漏发，下排橙圈是多发。')
for y,t,v in [(39,'应发',[1,0,0,1]),(108,'实发',[1,0,1,0])]:
 txt(42,y+4,t,13,dim)
 for i,b in enumerate(v):
  x=110+i*74;dot(x,y,21,teal if b else '#DCE5E5');txt(x,y+4,str(i+1),13,white if b else dim)
  if i>=2 and b:
   c.setStrokeColor(HexColor(amber));c.setLineWidth(2.2);c.circle(x,150-y,24,fill=0,stroke=1)
 txt(405,y+5,'共 2 颗',12,ink)
for i,t in enumerate(['一致','一致','多发','漏发']):txt(110+i*74,78,t,11,teal if i<2 else amber)
end()
