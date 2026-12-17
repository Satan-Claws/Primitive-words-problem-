from math import comb
from itertools import combinations
def cyc_min_count(w):                 # number of positions where the cyclic walk hits its minimum
    s=0; vals=[]
    for c in w:
        s+= 1 if c=='a' else -1
        vals.append(s)
    m=min(vals); return sum(1 for v in vals if v==m)
def primitive(w):
    n=len(w)
    return all(n%d or w!=w[:d]*(n//d) for d in range(1,n))
print("counting identity #{balanced, r cyclic minima} = (2m/(2m-r))*C(2m-r,m)")
for m in range(1,9):
    n=2*m; cnt={}
    for pos in combinations(range(n),m):
        w=['b']*n
        for i in pos: w[i]='a'
        r=cyc_min_count(w); cnt[r]=cnt.get(r,0)+1
    bad=[(r,c,comb(n-r,m)*n//(n-r)) for r,c in sorted(cnt.items()) if c!=comb(n-r,m)*n//(n-r)]
    print(f"  m={m}: r-profile {dict(sorted(cnt.items()))} -> {'MATCHES' if not bad else 'MISMATCH '+str(bad)}")
print("soundness: every balanced word with exactly 1 cyclic minimum is primitive?")
for m in range(1,10):
    n=2*m; tot=bad=0
    for pos in combinations(range(n),m):
        w=['b']*n
        for i in pos: w[i]='a'
        if cyc_min_count(w)==1:
            tot+=1
            if not primitive("".join(w)): bad+=1
    print(f"  n={n:2d}: r=1 words {tot:5d}, non-primitive among them {bad}")
