# Independent check of partner.md Lemma A (d1=d2=1): if w (n=6r) is Hamming distance
# exactly 1 from a square AND exactly 1 from a cube, is it distance 1 from a 6th power?
def powers(n,p):                      # all p-th powers of length n, as bitmasks
    u=n//p; out=set()
    for root in range(1<<u):
        w=0
        for _ in range(p): w=(w<<u)|root
        out.add(w)
    return out
def dist1(n,P):                       # words at Hamming distance exactly 1 from the set P
    nb=set()
    for w in P:
        for i in range(n): nb.add(w^(1<<i))
    return nb-P
for n in (6,12,18,24,30):
    P2,P3,P6=powers(n,2),powers(n,3),powers(n,6)
    A=dist1(n,P2)&dist1(n,P3)
    off=[w for w in A if w not in dist1(n,P6)]
    print(f"n={n:3d}  dist-1 from square and cube: {len(A):6d}   NOT dist-1 from a 6th power: {len(off)}"
          + ("" if not off else f"   example {format(off[0],'0%db'%n)}"))
