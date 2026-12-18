"""Coordinator check of r9_ulp Theorem U1 (non-injectivity, not finiteness) and the ULP miss table."""
exec(open('coord_density2.py').read().split('# F2 check')[0])   # is_prim, pieces
from itertools import product
from collections import Counter

def piece_list(w):
    """pieces as STRINGS, in order, using the same shift-invariant cut rule"""
    n=len(w)
    ww=w
    flip = ww.count('a') < ww.count('b')
    if flip: ww=''.join('a' if c=='b' else 'b' for c in ww)
    D=ww.count('a')-ww.count('b')
    step=[1 if c=='a' else -1 for c in ww]
    S=[0]*(2*n+1)
    for i in range(2*n): S[i+1]=S[i]+step[i%n]
    cuts=[t for t in range(n)
          if (all(S[s]>S[t] for s in range(t+1,t+n+1)) if D>0
              else all(S[s]>=S[t] for s in range(t+1,t+n+1)))]
    out=[]
    dd=ww+ww
    for i,t in enumerate(cuts):
        nxt=cuts[i+1] if i+1<len(cuts) else cuts[0]+n
        out.append(dd[t:nxt])
    return out

def ULP(w):
    L=[len(p) for p in piece_list(w)]
    return bool(L) and L.count(max(L))==1
def BIG(w):
    L=[len(p) for p in piece_list(w)]
    return bool(L) and max(L)>len(w)/2

print("--- Theorem U1 witness: f = aaabb, f' = aabab, w = f f' ---")
f,g="aaabb","aabab"; w=f+g
print(f"    w = {w}  primitive = {is_prim(w)}")
print(f"    canonical pieces = {piece_list(w)}   lengths = {[len(p) for p in piece_list(w)]}")
print(f"    in ULP = {ULP(w)}      in BIG = {BIG(w)}")
print(f"    f != g = {f!=g}, same length = {len(f)==len(g)}  -> pi_len collides")

print("\n--- U1 in general: every pair of distinct equal-length pieces gives a missed primitive class ---")
bad=0; pairs=0
for n in range(4,13):
    # all words that are a single canonical piece of length n
    P=[u for u in (''.join(c) for c in product('ab',repeat=n)) if len(piece_list(u*2))==2 and piece_list(u*2)[0]==u]
    for i in range(len(P)):
        for j in range(len(P)):
            if i==j: continue
            pairs+=1
            z=P[i]+P[j]
            if not is_prim(z) or ULP(z) or BIG(z): bad+=1
print(f"    ordered pairs tested = {pairs}   failures (non-primitive, or accepted by ULP/BIG) = {bad}")

print("\n--- ULP miss table: primitive classes whose piece-length multiset has a repeated maximum ---")
def necklaces(n):
    seen=set(); out=[]
    for bits in product('ab',repeat=n):
        u=''.join(bits)
        if not is_prim(u): continue
        r=min(u[i:]+u[:i] for i in range(n))
        if r not in seen: seen.add(r); out.append(r)
    return out
print("      n   primitive classes   missed by ULP   share")
for n in range(4,19):
    N=necklaces(n); miss=[u for u in N if not ULP(u)]
    print(f"     {n:3d}   {len(N):15d}   {len(miss):12d}   {len(miss)/len(N):.3f}")
    if n==7 and miss: print(f"           smallest misses at n=7: {sorted(miss)[:4]}")
