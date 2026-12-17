import itertools, sys
def primitive(w):
    n=len(w)
    for d in range(1,n):
        if n%d==0 and w==w[:d]*(n//d): return False
    return True
def insertions(base):
    out={}
    for i in range(len(base)+1):
        for c in 'ab':
            w=base[:i]+c+base[i:]
            out.setdefault(w,set()).add(i)   # deletion position i (w[i] removed gives base)
    return out
for r in range(1,5):
    n=6*r+1
    sq={}; cu={}; si={}
    for s in itertools.product('ab',repeat=3*r):
        s=''.join(s)
        for w,ps in insertions(s+s).items(): sq.setdefault(w,set()).update(ps)
    for t in itertools.product('ab',repeat=2*r):
        t=''.join(t)
        for w,ps in insertions(t*3).items(): cu.setdefault(w,set()).update(ps)
    for u in itertools.product('ab',repeat=r):
        u=''.join(u)
        for w,ps in insertions(u*6).items(): si.setdefault(w,set()).update(ps)
    inter=set(sq)&set(cu)
    prim=[w for w in inter if primitive(w)]
    notsix=[w for w in prim if w not in si]
    # max separation of deletion positions over all rep pairs
    def sep(w): return max(abs(p-q) for p in sq[w] for q in cu[w])
    def minsep(w): return min(abs(p-q) for p in sq[w] for q in cu[w])
    print(f"n={n}: |SqIns|={len(sq)} |CuIns|={len(cu)} |inter|={len(inter)} primitive={len(prim)} "
          f"not-in-SixthIns={len(notsix)}  maxsep_over_prim={max([sep(w) for w in prim],default=0)} "
          f"max_minsep={max([minsep(w) for w in prim],default=0)}")
    if notsix: print("   examples not 6th-ins:", sorted(notsix)[:5])
    ex=sorted(prim,key=lambda w:-minsep(w))[:3]
    for w in ex: print("   ",w,"sqdel",sorted(sq[w]),"cudel",sorted(cu[w]),"minsep",minsep(w))
