# Brute-force: the nested-shape grammar
#   S -> x S y (x,y in Sigma) | M ;  M -> c N d  (c != d) ;  N -> u N v | eps
# generates exactly the even-length non-palindromes.
from itertools import product
def nested_lang(n):
    out=set()
    # w = alpha c beta gamma d delta, |alpha|=|delta|=p, |beta|=|gamma|=s, c!=d
    for w in product('ab',repeat=n):
        w=''.join(w); ok=False
        for p in range(0,n//2):
            s=n//2-1-p
            if s<0: continue
            c=w[p]; d=w[n-1-p]
            if c!=d and len(w[p+1:p+1+s])==s and len(w[p+1+s:p+1+2*s])==s:
                ok=True; break
        if ok: out.add(w)
    return out
def nonpal(n):
    return {''.join(w) for w in product('ab',repeat=n) if ''.join(w)!=''.join(w)[::-1]}
for n in [2,4,6,8,10]:
    A=nested_lang(n); B=nonpal(n)
    print(n, "equal" if A==B else f"DIFFER  A\\B={len(A-B)} B\\A={len(B-A)}", "| size",len(A))
# squares accepted by the nested shape (unsoundness as a non-square certificate)
for n in [4,6,8,10,12]:
    A=nested_lang(n)
    sq={w for w in A if w[:n//2]==w[n//2:]}
    print(f"n={n}: squares accepted by nested shape = {len(sq)} of {2**(n//2)}; e.g. {sorted(sq)[:3]}")
