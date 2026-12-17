import sys
from itertools import combinations
def divisors(n): return [d for d in range(1,n) if n%d==0]
def gen(N,n):
    for S in combinations(range(n),N):
        w=0
        for i in S: w|=1<<i
        yield w
def make_prim(n):
    masks=[(d,(1<<(n-d))-1) for d in divisors(n)]
    def p(w):
        for d,mk in masks:
            if (w>>d)==(w&mk): return False
        return True
    return p
def scan(w,n):
    """returns (coveredByExactLemmaM, Kmax)"""
    m=n//2; best=-1; cov=False
    for j in range(m):
        if ((w>>j)&1)==((w>>(j+m))&1): continue
        for (c,r) in ((j,j),(j+m,m-1-j)):
            L=[];R=[]
            for t in range(1,r+1):
                if (w>>(c-t))&1: L.append(t)
                if (w>>(c+t))&1: R.append(t)
            K=min(len(L),len(R))
            if K>best: best=K
            if K<1 or cov: continue
            o=[L[k]-R[k] for k in range(K)]
            if (w>>c)&1:
                if any(o[k]!=0 for k in range(1,K,2)) or any(x!=o[0] for x in o[0::2]): cov=True
            else:
                if any(x!=o[0] for x in o): cov=True
    return cov,best
for n in [26,28,30]:
    N=6; prim=make_prim(n); tot=0; unc=0; k1=0
    for w in gen(N,n):
        if not prim(w): continue
        tot+=1
        cov,K=scan(w,n)
        if not cov: unc+=1
        if K<=1: k1+=1
    print(f"N=6 n={n}: prim={tot} uncovered[exact Lemma M]={unc} ({unc/tot:.4f})  Kmax<=1: {k1} ({k1/tot:.4f})")
    sys.stdout.flush()
