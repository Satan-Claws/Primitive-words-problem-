"""Coordinator check of r8_bar4: is a constant fraction of position tuples SAFE for all of T?
Independent reimplementation of Lemma R's recombination."""
from itertools import product

def is_prim(w):
    n=len(w)
    for d in range(1,n):
        if n%d: continue
        if all(w[i]==w[i-d] for i in range(d,n)): return False
    return n>0

def T_of(n):                       # T = {1y0y}
    h=n//2
    return ['1'+y[:h-1]+'0'+y[:h-1] for y in product('01',repeat=h-1)] if False else \
           ['1'+''.join(y)+'0'+''.join(y) for y in product('01',repeat=h-1)]

def Z(sig, p, u_list, v):
    a,b,c,d = sig
    n = len(p)
    out = p[0:a]
    for u in u_list: out += u[a:b]
    out += v[b:c]
    for u in reversed(u_list): out += u[c:d]
    out += p[d:n]
    return out

for n, mmax in ((8,2), (10,2), (12,1)):
    Tn = T_of(n); N = len(Tn)
    tuples = [(a,b,c,d) for a in range(n+1) for b in range(a,n+1)
                        for c in range(b,n+1) for d in range(c,n+1)
              if (b-a) + (d-c) >= 1]                     # non-empty pumped part
    safe = 0; hit_example = None
    for sig in tuples:
        ok = True
        for m in range(0, mmax+1):
            if not ok: break
            for p in Tn:
                if not ok: break
                for v in Tn:
                    if not ok: break
                    for us in product(Tn, repeat=m):
                        z = Z(sig, p, us, v)
                        if len(z) >= 2 and not is_prim(z):
                            ok = False
                            if hit_example is None: hit_example = (sig, p, us, v, z)
                            break
        if ok: safe += 1
    pct = 100.0*safe/len(tuples)
    print(f"n={n:2d}  |T|={N:3d}  tuples={len(tuples):5d}  safe for ALL of T (m<={mmax}): {safe:5d}  ({pct:.1f}%)")
    if hit_example:
        sig,p,us,v,z = hit_example
        print(f"        e.g. UNsafe {sig}: p={p} u={us} v={v} -> Z={z}")
