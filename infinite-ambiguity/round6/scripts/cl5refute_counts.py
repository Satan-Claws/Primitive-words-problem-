"""CL5 construction side: reflection-mismatch counts.

For a cyclic word w of length n and an axis c in Z_n, let
    M_c(w) = { j : w_j != w_{c-j} },  t_c(w) = |M_c(w)|/2,  m = n/2.

Lemma D: if w = v^q then q | |M_c(w)| for every c  (M_c is a union of
residue classes mod |v|).  Hence, inside ODD (both letter counts odd, so
q is odd >= 3), the test

    C*  :  exists c with gcd(m, t_c(w)) a power of 2

is SOUND, i.e. C* contains no non-primitive word.

This script checks (1) Lemma D, (2) soundness of C*, (3) coverage of
T = {1y0y} by C* and by weaker variants.  Pure stdlib, < 2 min.
"""
from math import gcd

def is_pow2(x): return x > 0 and (x & (x - 1)) == 0

def exponent(w):
    n = len(w)
    for d in range(1, n + 1):
        if n % d == 0 and w == w[:d] * (n // d):
            return n // d

def spectrum(w):
    n = len(w)
    return [sum(1 for j in range(n) if w[j] != w[(c - j) % n]) for c in range(n)]

def in_Cstar(w):
    n = len(w); m = n // 2
    return any(is_pow2(gcd(m, s // 2)) for s in spectrum(w))

# ---- 1,2: Lemma D and soundness of C* on all words, n <= 18 ----
print("[1,2] Lemma D + soundness of C* (all binary words, n even)")
for n in range(2, 19, 2):
    for bits in range(1 << n):
        w = tuple((bits >> i) & 1 for i in range(n))
        q = exponent(w)
        if q == 1:
            continue
        sp = spectrum(w)
        assert all(s % 2 == 0 and s % q == 0 for s in sp), (w, q, sp)
        if w.count(0) % 2 == 1 and w.count(1) % 2 == 1:      # in ODD
            assert not in_Cstar(w), ("UNSOUND", w)
    print("   n=%2d ok" % n)

# ---- 3: coverage of T ----
print("[3] coverage of T = {1y0y}")
print("  l    n     |T|   C*    exists t_c=1   exists t_c pow2  gap-axis gcd=1")
for l in range(1, 17):
    n = 2 * l + 2; m = n // 2
    tot = c0 = c1 = c2 = c3 = 0
    for bits in range(1 << l):
        y = [(bits >> i) & 1 for i in range(l)]
        w = tuple([1] + y + [0] + y)
        sp = spectrum(w); tot += 1
        ts = [s // 2 for s in sp]
        if any(is_pow2(gcd(m, t)) for t in ts): c0 += 1
        if any(t == 1 for t in ts): c1 += 1
        if any(is_pow2(t) for t in ts): c2 += 1
        if any(gcd(m - ts[c], ts[c]) == 1 for c in range(1, n, 2)): c3 += 1
    print(f"{l:3d} {n:4d} {tot:7d} {c0:7d} {c1:12d} {c2:14d} {c3:12d}")
