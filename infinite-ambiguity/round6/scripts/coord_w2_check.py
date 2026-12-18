from itertools import product
def T(n):
    k=n//2-1
    return ["1"+"".join(y)+"0"+"".join(y) for y in product("01",repeat=k)]
def prim(w):
    n=len(w); return all(n%d or w!=w[:d]*(n//d) for d in range(1,n))
def root(w):
    n=len(w)
    for d in range(1,n+1):
        if n%d==0 and w==w[:d]*(n//d): return w[:d],n//d
for n in (12,18):
    ex=[]; lens=set()
    for w1 in T(n):
        for w2 in T(n):
            if w1==w2: continue
            for i in range(n):
                for j in range(i+1,n+1):
                    P=w1[:i]+w2[i:j]+w1[j:]
                    if P in (w1,w2) or prim(P): continue
                    lens.add(j-i)
                    if not (n/6 < j-i < 2*n/3): ex.append((w1,w2,i,j,P,root(P)))
    print(f"n={n}: window lengths giving a power: {sorted(lens)}")
    print(f"   Cor W2 band (n/6, 2n/3) = ({n/6:.1f}, {2*n/3:.1f}) -> violations: {len(ex)}")
    print(f"   Thm W band (n/6, 5n/6) = ({n/6:.1f}, {5*n/6:.1f}) -> violations: "
          f"{sum(1 for e in ex if not (n/6 < e[3]-e[2] < 5*n/6))}")
    for e in ex[:3]:
        w1,w2,i,j,P,(v,q)=e
        print(f"   w1={w1} w2={w2} I=[{i},{j}) |I|={j-i}  ->  P={P} = ({v})^{q}")
