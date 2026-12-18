"""Coordinator check of r8_slice Theorem B1 on R6 = (a(ab+)+)^6. Independent enumeration."""
from itertools import product

def is_prim(w):
    n=len(w)
    for d in range(1,n):
        if n%d: continue
        if all(w[i]==w[i-d] for i in range(d,n)): return False
    return n>0

def blocks_upto(L):
    """all z in a(ab+)+ with |z| <= L ; z = a (a b^e1)...(a b^ek), k>=1, e_j>=1"""
    out=[]
    def rec(cur, k):
        if k>=1 and len(cur)<=L: out.append(cur)
        if len(cur)+2 > L: return
        for e in range(1, L-len(cur)):
            nxt = cur + 'a' + 'b'*e
            if len(nxt) <= L: rec(nxt, k+1)
    rec('a', 0)
    return sorted(set(out), key=len)

MAXN = 30
B = blocks_upto(MAXN - 5*3)           # each other block is at least 3 long
print(f"blocks a(ab+)+ of length <= {MAXN-15}: {len(B)}  e.g. {B[:5]}")

# enumerate all 6-tuples with total length <= 30
by_len = {}
for z in B: by_len.setdefault(len(z), []).append(z)
lens = sorted(by_len)
total = 0; mismatch = 0; nonprim = 0; examples = []
def rec(i, used, acc):
    global total, mismatch, nonprim
    if i == 6:
        w = ''.join(acc)
        total += 1
        p = is_prim(w)
        z = acc
        sq   = (z[0]==z[3] and z[1]==z[4] and z[2]==z[5])
        cube = (z[0]==z[2]==z[4] and z[1]==z[3]==z[5])
        pred = not (sq or cube)                     # Theorem B1 predicts primitive iff this
        if p != pred:
            mismatch += 1
            if len(examples) < 3: examples.append((w, z, p, pred))
        if not p: nonprim += 1
        return
    for L in lens:
        if used + L + 3*(5-i) > MAXN: break
        for z in by_len[L]:
            rec(i+1, used+L, acc+[z])
rec(0, 0, [])
print(f"words of R6 with |w| <= {MAXN}      : {total}")
print(f"Theorem B1 mismatches                : {mismatch}   {examples[:2]}")
print(f"non-primitive words in that set      : {nonprim}  ({100.0*nonprim/total:.3f}% ; so Q is {100-100.0*nonprim/total:.2f}% of R6)")

# cyclic 'aa' count must be exactly 6 on every word of R6 (the engine of B1)
def cyc_aa(w):
    n=len(w); ww=w+w
    return sum(1 for i in range(n) if ww[i:i+2]=='aa')
import random
random.seed(2); bad=0; checked=0
def rec2(i, used, acc):
    global bad, checked
    if i==6:
        w=''.join(acc); checked+=1
        if cyc_aa(w)!=6: bad+=1
        return
    for L in lens:
        if used+L+3*(5-i) > 24: break
        for z in by_len[L]:
            rec2(i+1, used+L, acc+[z])
rec2(0,0,[])
print(f"cyclic 'aa'-count == 6 on all {checked} words of R6 with |w| <= 24 : violations = {bad}")
