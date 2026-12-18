from itertools import product
def M(w,c):
    n=len(w); return [j for j in range(n) if w[j]!=w[(c-j)%n]]
print("Lemma D:  w = v^q  =>  q divides |M_c|  for every axis c")
for n in range(4,17,2):
    bad=0; tot=0
    for bits in product("01",repeat=n):
        w="".join(bits)
        for d in range(1,n):
            if n%d or w!=w[:d]*(n//d): continue
            q=n//d; tot+=1
            if any(len(M(w,c))%q for c in range(n)): bad+=1
    print(f"  n={n:2d}: (word,exponent) pairs {tot:5d}, violations {bad}")
print("Theorem C:  for w = 1y0y and every odd prime p | m, some axis has p not dividing t_c")
for k in range(2,11):
    n=2*(k+1); m=n//2
    ps=[p for p in range(3,m+1,2) if m%p==0 and all(p%d for d in range(2,int(p**.5)+1))]
    if not ps: print(f"  |y|={k:2d} n={n:2d} m={m:2d}: no odd prime factor of m, nothing to check"); continue
    bad=0
    for y in product("01",repeat=k):
        w="1"+"".join(y)+"0"+"".join(y)
        for p in ps:
            if all((len(M(w,c))//2)%p==0 for c in range(n)): bad+=1
    print(f"  |y|={k:2d} n={n:2d} m={m:2d}: odd primes {ps}, T-words {2**k:5d}, failures {bad}")
