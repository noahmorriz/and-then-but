"""Decode the blind rankings and score them. Exact two-sided sign test, no packages needed."""
import json,re,pathlib
from math import comb
B=pathlib.Path(__file__).parent
KEY=json.loads((B/'judges/key.json').read_text())
ARMS=['skill','placebo','line','none']
def sign(w,l):
    n=w+l; k=max(w,l)
    return min(1.0,2*sum(comb(n,i) for i in range(k,n+1))/2**n)
R={}
for j in KEY:
    ids={t[:3]:t for t in KEY[j]}
    R[j]={}
    for line in (B/f'judges/{j}.txt').read_text().splitlines():
        m=re.match(r'(t\d\d): (\w) > (\w) > (\w) > (\w)',line)
        k=KEY[j][ids[m[1]]]
        order=[k[m[i]] for i in range(2,6)]
        assert sorted(order)==sorted(ARMS)
        R[j][ids[m[1]]]=order
for j in R:
    print('\n==',j)
    for t,o in R[j].items(): print(f'{t:18}',' > '.join(o))
    n=len(R[j])
    print('mean rank  ',{a:round(sum(o.index(a)+1 for o in R[j].values())/n,2) for a in ARMS})
    print('first place',{a:sum(o[0]==a for o in R[j].values()) for a in ARMS})
    for b in ARMS[1:]:
        w=sum(o.index('skill')<o.index(b) for o in R[j].values())
        print(f'skill beats {b:8}{w}/{n}  p={sign(w,n-w):.4f}  lost on',[t[:3] for t,o in R[j].items() if o.index('skill')>o.index(b)])
    w=sum(o.index('none')<o.index('line') for o in R[j].values()); print('none beats line',w,'/',n,'p=%.4f'%sign(w,n-w))
    w=sum(o.index('placebo')<o.index('none') for o in R[j].values()); print('placebo beats none',w,'/',n,'p=%.4f'%sign(w,n-w))
a,b=R['opus'],R['sonnet']
print('\njudges agree on pairs: ',sum((a[t].index(x)<a[t].index(y))==(b[t].index(x)<b[t].index(y)) for t in a for i,x in enumerate(ARMS) for y in ARMS[i+1:]),'/',len(a)*6)
(B/'rankings.json').write_text(json.dumps(R,indent=1))
