from pathlib import Path as P
import sys
for n in map(int,sys.argv[1:]):
 p=P(f'src/discrete/{n:02}.txt')
 if not p.exists():continue
 l=[z.split('|') for z in p.read_text().splitlines() if z]
 print('%02d'%n,l[0][1])
 for i,(a,b,c) in enumerate(zip(l[1:13:3],l[2:13:3],l[3:13:3])):
  print(i+1,a[1],b[1],b[3],b[5])
