"""Corrected: cut points must be shift-invariant, so that Fac(x^p) = Fac(x)^p (hypothesis F2)."""
import random
from itertools import product

def is_prim(w):
    n=len(w)
    for d in range(1,n):
        if n%d: continue
        if all(w[i]==w[i-d] for i in range(d,n)): return False
    return n>0

def pieces(w):
    """Cyclic canonical decomposition, cut points defined shift-invariantly:
       t is a cut iff S_s > S_t for every s in (t, t+n]  (Delta>0, cycle lemma),
       or S_t is a cyclic minimum (Delta=0, excursions)."""
    n=len(w)
    if n==0: return []
    if w.count('a') < w.count('b'):
        w=''.join('a' if c=='b' else 'b' for c in w)
    D=w.count('a')-w.count('b')
    step=[1 if c=='a' else -1 for c in w]
    S=[0]*(2*n+1)
    for i in range(2*n): S[i+1]=S[i]+step[i%n]
    cuts=[]
    for t in range(n):
        if D>0:
            if all(S[s]>S[t] for s in range(t+1,t+n+1)): cuts.append(t)
        else:
            if all(S[s]>=S[t] for s in range(t+1,t+n+1)): cuts.append(t)
    if not cuts: return None
    out=[]
    for i,t in enumerate(cuts):
        nxt=cuts[i+1] if i+1<len(cuts) else cuts[0]+n
        out.append(nxt-t)
    return out

# F2 check: does the decomposition commute with powers?
random.seed(1); f2bad=0
for _ in range(1500):
    n=random.randint(1,9); u=''.join(random.choice('ab') for _ in range(n))
    for q in (2,3):
        pu,puq=pieces(u),pieces(u*q)
        if pu is None or puq is None: continue
        if sorted(puq)!=sorted(pu*q): f2bad+=1
print(f"[F2] Fac(x^q) = Fac(x)^q  violations in 1500 words x q in {{2,3}} : {f2bad}")

def ULP(w):
    p=pieces(w)
    if not p: return False
    m=max(p); return p.count(m)==1
def BIG(w):
    p=pieces(w)
    return bool(p) and max(p)>len(w)/2

nonprim=[]
for n in range(2,22):
    for d in range(1,n):
        if n%d: continue
        for u in product('ab',repeat=d): nonprim.append(''.join(u)*(n//d))
nonprim=sorted(set(nonprim))
print(f"[sound] non-primitive words of length <= 21 : {len(nonprim)}")
print(f"[sound] ULP fires on a non-primitive word   : {sum(1 for w in nonprim if ULP(w))}")
print(f"[sound] BIG fires on a non-primitive word   : {sum(1 for w in nonprim if BIG(w))}")

print("\n[density]   n   BIG      ULP   (exhaustive)")
for n in range(6,19,2):
    cb=cu=0
    for bits in range(1<<n):
        w=''.join('ab'[(bits>>j)&1] for j in range(n))
        if BIG(w): cb+=1
        if ULP(w): cu+=1
    print(f"           {n:3d}  {cb/2**n:.4f}   {cu/2**n:.4f}")
random.seed(7)
print("\n[density]   n      BIG      ULP   (Monte Carlo)")
for n,N in ((50,8000),(100,8000),(400,3000),(1500,800)):
    cb=cu=0
    for _ in range(N):
        w=''.join(random.choice('ab') for _ in range(n))
        if BIG(w): cb+=1
        if ULP(w): cu+=1
    print(f"           {n:5d}   {cb/N:.4f}   {cu/N:.4f}")
