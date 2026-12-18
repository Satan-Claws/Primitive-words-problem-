#!/usr/bin/env python3
"""r9_ufk_shape.py -- Conjecture J (report r9_ufk.md Section 3.2).
Collects every primitive pumped word z_i = u v^i w x^i y (|parts| <= 2, 4 <= i <= 12)
that is NOT in UF_{k2(n)}, and checks that its cyclic word has the Prop-D shape
rho^a C rho^c C with rho primitive and a != c.  Run: python3 r9_ufk_shape.py (~4 min).
"""
import math
from collections import Counter
from itertools import product
def k2(n): return int(math.ceil(2*math.log2(n)))
def inUF(s,k):
    n=len(s); ss=s+s
    return any(v==1 for v in Counter(ss[p:p+k] for p in range(n)).values())
def prim(s):
    n=len(s)
    return all(not(n%d==0 and s==s[:d]*(n//d)) for d in range(1,n))
def canon(s):   # lexicographically least rotation
    return min(s[i:]+s[:i] for i in range(len(s)))
def is_PropD_shape(s):
    """cyclic w = rho^a C rho^c C with rho primitive, a != c, |rho^a|,|rho^c| long.
       Test the weaker, checkable form: there are two disjoint equal cyclic factors
       F1,F2 whose lengths sum to >= n - 2, i.e. the cyclic word is X C X' C with
       X,X' powers of a common primitive root.  We test directly: exists d (0<d<n)
       and a rotation r such that s rotated is  A C B C with A,B powers of one root."""
    n=len(s)
    for r in range(n):
        t=s[r:]+s[:r]
        for L in range(1,n//2+1):          # |C|
            for a in range(1,n-2*L):
                c=n-2*L-a
                if c<1 or a==c: continue
                A=t[:a]; C1=t[a:a+L]; B=t[a+L:a+L+c]; C2=t[a+L+c:]
                if C1!=C2: continue
                # A and B powers of a common primitive root rho
                for d in range(1,min(a,c)+1):
                    if a%d or c%d: continue
                    rho=A[:d]
                    if A==rho*(a//d) and B==rho*(c//d):
                        return True
    return False
alph=[""]+["".join(p) for L in range(1,3) for p in product("01",repeat=L)]
viol=set()
for u in alph:
 for v in alph:
  for w in alph:
   for x in alph:
    for y in alph:
     if not(v or x): continue
     for i in range(4,13):
        z=u+v*i+w+x*i+y; n=len(z)
        if n<8: continue
        k=k2(n)
        if k>=n: continue
        if prim(z) and not inUF(z,k): viol.add((canon(z),k))
print("distinct violating cyclic words (|part|<=2, 4<=i<=12):",len(viol))
bad=[ (s,k) for s,k in viol if not is_PropD_shape(s) ]
print("not of Prop-D shape rho^a C rho^c C (a!=c):",len(bad))
for s,k in sorted(bad)[:8]: print("   ",s,k)
