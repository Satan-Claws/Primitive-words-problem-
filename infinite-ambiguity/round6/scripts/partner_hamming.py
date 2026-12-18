import itertools
def ham(x,y): return sum(1 for a,b in zip(x,y) if a!=b)
for r in (1,2,3):
    n=6*r
    sq={''.join(s)*2 for s in itertools.product('ab',repeat=3*r)}
    cu={''.join(t)*3 for t in itertools.product('ab',repeat=2*r)}
    six=[''.join(u)*6 for u in itertools.product('ab',repeat=r)]
    worst=0; cnt=0; prim=0
    for w in map(''.join,itertools.product('ab',repeat=n)):
        if min(ham(w,s) for s in sq)<=1 and min(ham(w,c) for c in cu)<=1:
            cnt+=1
            d=min(ham(w,z) for z in six); worst=max(worst,d)
            if all(not(n%k==0 and w==w[:k]*(n//k)) for k in range(1,n)): prim+=1
    print(f"n={n}: words within Hamming 1 of a square AND of a cube: {cnt} (primitive {prim}); "
          f"max distance to nearest 6th power u^6,|u|={r}: {worst}  (Lemma A bound 3(d1+2d2)=9)")
