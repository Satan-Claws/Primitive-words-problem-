from itertools import product
def T(n):                                   # T-words 1y0y of length n (n even)
    k=n//2-1
    return ["1"+"".join(y)+"0"+"".join(y) for y in product("01",repeat=k)]
def odd_counts(w): return w.count("0")%2==1 and w.count("1")%2==1
def nonprim_odd(n):
    out=[]
    for d in range(1,n):
        if n%d: continue
        for v in product("01",repeat=d):
            w="".join(v)*(n//d)
            if odd_counts(w): out.append(w)
    return set(out)
def ham(x,y): return sum(c!=d for c,d in zip(x,y))
def qmin(n):
    for q in range(3,n+1,2):
        if n%q==0 and (n//q)%2==0: return q
    return None
print("Prop D:  dist(T, NonPrim n ODD) = q_min - 1 ?")
for n in range(6,25,2):
    Ts=T(n); NP=nonprim_odd(n); q=qmin(n)
    if not NP: print(f"  n={n:2d}: no non-primitive ODD word (n=2^k)  [q_min {q}]"); continue
    d=min(ham(t,p) for t in Ts for p in NP)
    pred=q-1
    wit={p for p in NP if any(ham(t,p)==d for t in Ts)}
    cubes=set()
    if n%6==0:
        a=n//6-1
        cubes={("1"+"".join(al)+"0"+"".join(al))*3 for al in product("01",repeat=a)}
    tag="MATCHES" if d==pred else f"MISMATCH (got {d}, predicted {pred})"
    extra="" if n%6 else None
    if n%6==0: extra=f"   witnesses == cubes (1a0a)^3: {wit==cubes}"
    print(f"  n={n:2d}: distance {d}, q_min-1 = {pred}  {tag}{extra or ''}")
print("Cor W1/W2: single-window transplant of two T-words")
def prim(w):
    n=len(w)
    return all(n%d or w!=w[:d]*(n//d) for d in range(1,n))
for n in (8,12,16):
    Ts=T(n); bad=[]; viol2=[]
    for w1 in Ts:
        for w2 in Ts:
            if w1==w2: continue
            for i in range(n):
                for j in range(i+1,n+1):
                    P=w1[:i]+w2[i:j]+w1[j:]
                    if P==w1 or P==w2 or prim(P): continue
                    bad.append((n,j-i)); 
                    if not (n/6 < j-i < 2*n/3): viol2.append((w1,w2,i,j,P))
    L=sorted({b[1] for b in bad})
    print(f"  n={n:2d}: non-primitive transplants {len(bad)}, window lengths {L or '-'}"
          + (f"  [W1: none, as predicted]" if n in (8,16) and not bad else "")
          + (f"  W2 violations: {len(viol2)}"))
