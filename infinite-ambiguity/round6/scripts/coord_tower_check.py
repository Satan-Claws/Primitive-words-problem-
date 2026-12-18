"""Coordinator check of r8_tower Theorem B, on S = Exc (operator U's factors). Independent code."""
from itertools import product
def is_prim(w):
    n=len(w)
    for d in range(1,n):
        if n%d: continue
        if all(w[i]==w[i-d] for i in range(d,n)): return False
    return n>0
def dyck(n):                       # balanced words, prefix sums >= 0, a=+1
    out=[]
    for bits in product('ab',repeat=n):
        w=''.join(bits); h=0; ok=True
        for c in w:
            h+= 1 if c=='a' else -1
            if h<0: ok=False;break
        if ok and h==0: out.append(w)
    return out
def excursions(semi):              # a . Dyck(2(semi-1)) . b , length 2*semi
    return ['a'+d+'b' for d in dyck(2*(semi-1))]
def exc_decomp(w):                 # factor a balanced word at its cyclic minima -> list of excursions
    n=len(w); h=0; hs=[]
    for c in w:
        h+= 1 if c=='a' else -1; hs.append(h)
    if h!=0: return None
    mn=min(hs); cuts=[i for i,v in enumerate(hs) if v==mn]   # positions AFTER which height is minimal
    # rotate so the word starts just after a minimum
    s=(cuts[-1]+1)%n
    r=w[s:]+w[:s]
    # re-split at minima of the rotated word
    h=0; hs=[]
    for c in r:
        h+= 1 if c=='a' else -1; hs.append(h)
    mn=min(hs); cuts=[i for i,v in enumerate(hs) if v==mn]
    parts=[]; prev=-1
    for c in cuts:
        parts.append(r[prev+1:c+1]); prev=c
    return r, parts

print("--- Theorem B on S = Exc, size partition: f != f' of equal length => w = f f' ---")
bad=0; shown=0
for semi in (3,4,5):
    E=excursions(semi)
    for i in range(len(E)):
        for j in range(len(E)):
            if i==j: continue
            f,g=E[i],E[j]; w=f+g
            r,parts=exc_decomp(w)
            prim=is_prim(w)
            same_type = (len(parts)==2 and len(parts[0])==len(parts[1])==2*semi)
            if not (prim and same_type): bad+=1
            if shown<3 and semi==3:
                print(f"   f={f} g={g}  w={w}  primitive={prim}  excursion parts={parts}  -> type=(c,c)")
                shown+=1
    print(f"   semilength {semi}: |Exc|={len(E)}  pairs tested={len(E)*(len(E)-1)}  failures={bad}")

print("\n--- the agent's explicit witnesses ---")
for w,label in [("babaabbaaa","n=10, T"),("babaababaabbaaa","n=15, T"),
                ("aaabbbaababb","n=12, U")]:
    print(f"   {w:16} ({label:9}) primitive={is_prim(w)}  len={len(w)}  #a-#b={w.count('a')-w.count('b')}")

print("\n--- the family (a^s b^s)(a^{s-1} b a b^{s-1}) at n = 4s ---")
for s in range(2,9):
    f='a'*s+'b'*s; g='a'*(s-1)+'b'+'a'+'b'*(s-1)
    w=f+g
    print(f"   s={s}  n={len(w):2d}  w={w:20} primitive={is_prim(w)}  f!=g={f!=g}  |f|=|g|={len(f)==len(g)}")

print("\n--- necklace totals cross-check: (1/n) sum_{e|n} mu(e) 2^{n/e} must be an integer ---")
from sympy import mobius, divisors
for n in (10,12,16,20,28,40,60,72):
    t=sum(mobius(e)*2**(n//e) for e in divisors(n))
    print(f"   n={n:2d}  primitive necklaces = {t//n}   exact divisibility: {t % n == 0}")
