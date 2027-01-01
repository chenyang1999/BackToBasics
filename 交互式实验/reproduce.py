"""Run with Python 3.9+; no third-party packages required."""
from math import comb, sqrt, erfc
from itertools import combinations, product
from collections import Counter
from random import Random
from statistics import pstdev

def rules():
    return [(x, key, int(2 <= x <= 4 and key)) for x, key in product(range(7), (0,1))]

def posterior(p=.1, good=.8, novice=.2):
    wins = p*good+(1-p)*novice
    return p*good/wins if wins else None

def replays():
    r=Random(2301)
    for n in (4,9,16,25,49,100,225,400):
        xs=[sum(r.random()<.4 for _ in range(n)) for _ in range(5000)]
        if n==100:
            hits=sum(35<=x<=45 for x in xs)
            assert hits==3720
            print('100 局的命中批数',hits)
        print('局数与批胜率标准差',n,round(100*pstdev(xs)/n,4))

def allocation():
    # 0,...,3 correspond to the four winners. Choose B from all eight.
    return Counter(sum(i<4 for i in b) for b in combinations(range(8),4))

def snapshot():
    events=Counter()
    for path in product((0,1),repeat=8):
        first=sum(path[:5])==5
        final=sum(path)>=7
        events['early']+=first
        events['late']+=final
        events['both']+=first and final
        events['any']+=first or final
    return events

def ab(a=200,b=240,n=400):
    p,q=a/n,b/n
    delta=q-p
    se=sqrt((p*(1-p)+q*(1-q))/n)
    pooled=(p+q)/2
    under_null=sqrt(2*pooled*(1-pooled)/n)
    return (delta, delta-1.96*se, delta+1.96*se,
            erfc(abs(delta)/(under_null*sqrt(2))) if under_null else None)

if __name__=='__main__':
    assert sum(s for x,k,s in rules())==3
    assert abs(posterior()-4/13)<1e-12 and posterior(.5,0,0) is None
    assert [allocation()[i] for i in range(5)]==[1,16,36,16,1]
    assert snapshot()['any']==13
    assert [round(v,4) for v in ab()]==[.1,.0314,.1686,.0045]
    print('第 1 章',rules())
    print('第 16 章',posterior())
    replays()
    print('第 29 章',allocation())
    print('第 35 章',snapshot())
    print('第 36 章',ab())
