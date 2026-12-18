import itertools
def primitive(w):
    n=len(w)
    return all(not(n%d==0 and w==w[:d]*(n//d)) for d in range(1,n))
def sqdels(w):
    n=len(w); out=set()
    for i in range(n):
        v=w[:i]+w[i+1:]
        if v[:len(v)//2]==v[len(v)//2:]: out.add(i)
    return out
def minperiod_ins(w):
    """smallest p such that deleting one letter of w gives a p-periodic word (p | n-1)"""
    n=len(w); best=None
    for i in range(n):
        v=w[:i]+w[i+1:]; m=len(v)
        for p in range(1,m+1):
            if m%p==0 and v==v[:p]*(m//p):
                best=p if best is None else min(best,p); break
    return best
for r in [5,6,7]:
    n=6*r+1; found=[]
    seen=set()
    for t in itertools.product('ab',repeat=2*r):
        base=''.join(t)*3
        for i in range(len(base)+1):
            for c in 'ab':
                w=base[:i]+c+base[i:]
                if w in seen: continue
                seen.add(w)
                sd=sqdels(w)
                if sd: found.append((w,sd,i))
    # aggregate per word
    agg={}
    for w,sd,i in found: agg.setdefault(w,[sd,set()])[1].add(i)
    prim={w:v for w,v in agg.items() if primitive(w)}
    far={w:v for w,v in prim.items() if min(abs(p-q) for p in v[0] for q in v[1])>0}
    pers=sorted({minperiod_ins(w) for w in far})
    print(f"n={n}: cubeIns={len(seen)} also sqIns={len(agg)} primitive={len(prim)} minsep>0: {len(far)}; "
          f"min insertion-periods of those: {pers}")
    for w in sorted(far)[:3]: print("   ",w,"sqdel",sorted(far[w][0]),"cudel",sorted(far[w][1]),"p",minperiod_ins(w))
