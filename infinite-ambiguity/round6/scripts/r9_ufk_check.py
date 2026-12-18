#!/usr/bin/env python3
"""r9_ufk_check.py -- verification for report r9_ufk.md  (the (UF target)).

UF_k = {w : some cyclic k-factor of w occurs exactly once}.  UF_k is rotation
invariant and UF_k subset Q (r7_unifac).  k1(n) = floor(log2 n)+1, k2(n) = ceil(2 log2 n).

Tests
  T1  Prop RUN  : every cyclic word whose maximal runs are all of length >= k and
                  which has >= 4 maximal runs lies OUTSIDE UF_k  (exhaustive, n <= 22).
                  Also: such words that are primitive exist for every n >= 4k+1,
                  so  UF_k  is a PROPER subset of Q at every length n >= 4k+2.
  T2  census    : |Q \ UF_k| for n <= 20 at k1 and k2, with the run profile of the
                  witnesses (how many of them are covered by Prop RUN).
  T3  Thm PI    : pump immunity.  For every (u,v,w,x,y) with each part of length <= 2
                  and |vx| >= 1, and every i <= IMAX: if z_i = u v^i w x^i y is
                  primitive then z_i in UF_{k(n_i)}.  Reports the largest i at which a
                  primitive z_i fails (should be bounded; the claim is "for large i").
  T4  deBruijn  : w not in UF_k  <=>  the closed walk of w in the de Bruijn graph of
                  order k-1 uses every edge it uses at least twice (consistency check).
Run: python3 r9_ufk_check.py            (about 4 min, 1 core)
"""
import math, sys
from collections import Counter
from itertools import product

# ---------- basics ----------

def k1(n):  return int(math.floor(math.log2(n))) + 1
def k2(n):  return int(math.ceil(2 * math.log2(n)))

def cyc_windows(s, k):
    n = len(s); ss = s + s
    return [ss[p:p + k] for p in range(n)]

def in_UF(s, k):
    return any(v == 1 for v in Counter(cyc_windows(s, k)).values())

def Dk(s, k):
    return len(set(cyc_windows(s, k)))

def primitive(s):
    n = len(s)
    for d in range(1, n):
        if n % d == 0 and s == s[:d] * (n // d):
            return False
    return True

def cyclic_runs(s):
    """lengths of the maximal runs of the CYCLIC word s (list, >=1 entries)."""
    n = len(s)
    if len(set(s)) == 1:
        return [n]
    # rotate so that position 0 starts a run
    r = next(i for i in range(n) if s[i] != s[(i - 1) % n])
    t = s[r:] + s[:r]
    out = []; c = 1
    for i in range(1, n):
        if t[i] == t[i - 1]: c += 1
        else: out.append(c); c = 1
    out.append(c)
    return out

# ---------- T1 : Prop RUN ----------

def T1(nmax=22):
    print("T1  Prop RUN: all cyclic runs >= k and >= 4 runs  ==>  w not in UF_k")
    print("    (exhaustive over all w of length n, for every k with 2 <= k <= n//4)")
    bad = 0; tested = 0; witnesses = {}
    for n in range(8, nmax + 1):
        for v in range(2 ** n):
            s = bin(v)[2:].zfill(n)
            runs = cyclic_runs(s)
            if len(runs) < 4:
                continue
            mn = min(runs)
            for k in range(2, mn + 1):
                tested += 1
                if in_UF(s, k):
                    bad += 1
                    if bad < 5: print("    VIOLATION", s, k)
            if primitive(s) and mn >= 2:
                witnesses.setdefault((n, mn), s)
    print("    tested %d (word,k) pairs with all runs >= k and >=4 runs; violations: %d"
          % (tested, bad))
    # existence of primitive witnesses: 0^a 1^b 0^c 1^d, all parts >= k, (a,b) != (c,d)
    print("    primitive witnesses w in Q \\ UF_k of the shape 0^a1^b0^c1^d:")
    for k in (3, 4, 5, 6, 8, 10):
        n = 4 * k + 1
        s = "0" * k + "1" * k + "0" * (k + 1) + "1" * k
        assert len(s) == n
        print("      k=%2d n=%3d  primitive=%s  in UF_k=%s  D_k=%d  (n/2=%.1f)"
              % (k, n, primitive(s), in_UF(s, k), Dk(s, k), n / 2))
    # and at the two scales of interest, with k = k1(n), k2(n)
    print("    at the certificate scales (take n = 4*k+1 with k = k1(n) resp. k2(n)):")
    for n in (33, 41, 65, 129, 257, 513, 1025, 4097):
        for name, kf in (("k1", k1), ("k2", k2)):
            k = kf(n)
            if 4 * k + 2 > n:
                print("      n=%5d %s=%2d : n < 4k+2, no 4-run witness at this scale" % (n, name, k))
                continue
            rest = n - 3 * k
            s = "0" * k + "1" * k + "0" * k + "1" * rest
            ok = primitive(s) and not in_UF(s, k)
            print("      n=%5d %s=%2d : witness 0^k1^k0^k1^(n-3k) primitive and outside UF_k: %s"
                  % (n, name, k, ok))

# ---------- T2 : census of Q \ UF_k ----------

def T2(nmax=20):
    print("\nT2  census of Q \\ UF_k  (exhaustive)")
    print("      n  k1 |Q\\UF_k1|  covered by PropRUN | k2 |Q\\UF_k2| covered")
    for n in range(6, nmax + 1):
        a = b = ca = cb = 0
        K1, K2 = k1(n), k2(n)
        for v in range(2 ** n):
            s = bin(v)[2:].zfill(n)
            if not primitive(s):
                continue
            runs = None
            if not in_UF(s, K1):
                a += 1
                runs = cyclic_runs(s)
                if len(runs) >= 4 and min(runs) >= K1: ca += 1
            if not in_UF(s, K2):
                b += 1
                if runs is None: runs = cyclic_runs(s)
                if len(runs) >= 4 and min(runs) >= K2: cb += 1
        print("    %3d  %2d  %9d  %9d        | %2d  %8d  %7d" % (n, K1, a, ca, K2, b, cb))

# ---------- T3 : Theorem PI (pump immunity) ----------

def T3(maxpart=2, imax=24, kf=k2, name="k2"):
    print("\nT3  Theorem PI (pump immunity), k = %s :" % name)
    print("    over all (u,v,w,x,y) with |part| <= %d, |vx| >= 1, i <= %d:" % (maxpart, imax))
    alph = [""] + ["".join(p) for L in range(1, maxpart + 1) for p in product("01", repeat=L)]
    fams = 0; tests = 0; fails = 0; worst = 0; worstfam = None
    prim_fail_i = Counter()
    for u in alph:
        for v in alph:
            for w in alph:
                for x in alph:
                    for y in alph:
                        if not (v or x):
                            continue
                        fams += 1
                        for i in range(1, imax + 1):
                            z = u + v * i + w + x * i + y
                            n = len(z)
                            if n < 4:
                                continue
                            k = kf(n)
                            if k >= n:
                                continue
                            if not primitive(z):
                                continue
                            tests += 1
                            if not in_UF(z, k):
                                fails += 1
                                prim_fail_i[i] += 1
                                if i > worst:
                                    worst = i; worstfam = (u, v, w, x, y, i, n, k)
    print("    families %d, primitive tests %d, violations (primitive but not in UF_k): %d"
          % (fams, tests, fails))
    print("    violations by i: %s" % dict(sorted(prim_fail_i.items())))
    print("    largest i with a primitive violation: %s  (family %s)" % (worst, worstfam))

def T3b(imax=400, kf=k2, name="k2"):
    """the same claim pushed to large i on the hardest shapes found by T3."""
    print("\nT3b Theorem PI at large i (|part| <= 3, i up to %d), k = %s" % (imax, name))
    import random
    rnd = random.Random(7)
    alph = [""] + ["".join(p) for L in range(1, 4) for p in product("01", repeat=L)]
    bad = 0; tested = 0
    for trial in range(4000):
        u, v, w, x, y = (rnd.choice(alph) for _ in range(5))
        if not (v or x):
            continue
        for i in (2, 3, 5, 9, 17, 33, 65, 129, 257, imax):
            z = u + v * i + w + x * i + y
            n = len(z)
            if n < 8: continue
            k = kf(n)
            if k >= n: continue
            if not primitive(z): continue
            tested += 1
            if not in_UF(z, k):
                bad += 1
                if bad < 6: print("    VIOLATION", (u, v, w, x, y), i, n, k)
    print("    primitive tests %d, violations %d" % (tested, bad))

# ---------- T4 : de Bruijn reformulation ----------

def T4(nmax=16):
    print("\nT4  de Bruijn consistency: w not in UF_k  <=>  every edge used by the closed")
    print("    walk of w in B(2,k-1) is used >= 2 times (exhaustive n <= %d)" % nmax)
    bad = 0
    for n in range(4, nmax + 1):
        for k in range(2, min(n, 9)):
            for v in range(2 ** n):
                s = bin(v)[2:].zfill(n)
                c = Counter(cyc_windows(s, k))
                lhs = not in_UF(s, k)
                rhs = all(m >= 2 for m in c.values())
                if lhs != rhs: bad += 1
    print("    mismatches: %d" % bad)

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "T1"): T1(nmax=int(sys.argv[2]) if len(sys.argv) > 2 else 18)
    if which in ("all", "T2"): T2(nmax=int(sys.argv[2]) if len(sys.argv) > 2 else 18)
    if which in ("all", "T3"):
        T3(kf=k2, name="k2"); T3(kf=k1, name="k1"); T3b(kf=k2, name="k2"); T3b(kf=k1, name="k1")
    if which in ("all", "T4"): T4(nmax=14)
