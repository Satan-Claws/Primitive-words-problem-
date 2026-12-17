from math import gcd
def minper(w):
    n=len(w)
    for d in range(1,n+1):
        if n%d==0 and w==w[:d]*(n//d): return d
def nonprim(n):
    out=[]
    for d in range(1,n):
        if n%d: continue
        for v in range(1<<d):
            w="".join("01"[(v>>i)&1] for i in range(d))*(n//d)
            out.append(w)
    return sorted(set(out))
def M(n):                        # max over proper divisors p,q of p+q-gcd(p,q)
    D=[d for d in range(1,n) if n%d==0]
    return max(p+q-gcd(p,q) for p in D for q in D)
print("arithmetic: is max{p+q-gcd} = 2n/3, attained only at {n/2, n/3}?")
for n in (6,12,18,24,30,36,48,60,20,28,  8,16):
    D=[d for d in range(1,n) if n%d==0]
    best=M(n); arg=[(p,q) for p in D for q in D if p+q-gcd(p,q)==best]
    print(f"  n={n:3d}: max {best:3d}  2n/3 = {2*n/3:5.1f}  {'EQUAL' if best==2*n//3 and n%3==0 else 'below'}   argmax {sorted(set(map(frozenset,arg)))[:2]}")
print("C+ : every pair of distinct non-primitive words of length n differs over a window of length >= n - (p+q-g) + 1,")
print("     and the global minimum equals n - M(n) + 1")
for n in range(4,21,2):
    NP=nonprim(n); worst=10**9; viol=0
    for i,x in enumerate(NP):
        px=minper(x)
        for y in NP[i+1:]:
            d=[k for k in range(n) if x[k]!=y[k]]
            w=d[-1]-d[0]+1
            q=minper(y); g=gcd(px,q)
            if w < n-(px+q-g)+1: viol+=1
            worst=min(worst,w)
    print(f"  n={n:2d}: non-prim {len(NP):5d}, min window {worst:3d}, n-M(n)+1 = {n-M(n)+1:3d}"
          f"  -> {'MATCHES' if worst==n-M(n)+1 else 'DIFFERS'}, per-pair violations {viol}")
print("two-window claim: x = 0^n vs y = (0^{n/2-1}1)^2 differ in exactly 2 positions?")
for n in (8,12,16,20):
    x="0"*n; y=("0"*(n//2-1)+"1")*2
    print(f"  n={n:2d}: x nonprim {minper(x)<n}, y nonprim {minper(y)<n}, differences {sum(a!=b for a,b in zip(x,y))}")
