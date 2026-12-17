#!/usr/bin/env python3
"""Exhaustive checks for the sharp window lemma (round 7, task r7_window).

Claims checked
  C+  (one window, equal lengths)  x != y in Sigma^n non-primitive, differing only
       inside an interval I  =>  |I| >= n - (p+q-g) + 1,  p=per(x), q=per(y), g=gcd(p,q).
       Universal form: |I| >= n/3 + 1 (sharp iff 6 | n).
  C2  (r windows, equal lengths)   every cyclic agreement gap has length <= p+q-g-1,
       hence sum|I_i| >= n - r(p+q-g-1).  r=2 total bound is vacuous: min total = 2.
  C3  (any lengths, any #windows)  lcp + lcs <= p+q-g-1 unless x,y are powers of one
       primitive word.
  M(n) = max{p+q-gcd(p,q) : p,q | n, p,q <= n/2} <= 2n/3.

Usage: python3 r7_window_check.py [NMAX_EQ] [NMAX_UNEQ]
Pure python + itertools; ~2 min for (22, 18) on one core.
"""
import sys
from math import gcd
from itertools import product


def minperiod(w):
    n = len(w)
    for p in range(1, n + 1):
        if all(w[i] == w[i - p] for i in range(p, n)):
            return p
    return n


def nonprimitive_words(n):
    """all w in {0,1}^n with minimal period p | n, p < n  (i.e. w = u^k, k>=2)."""
    out = []
    for p in sorted(d for d in range(1, n) if n % d == 0):
        for u in product((0, 1), repeat=p):
            # u must be primitive, i.e. not a proper power: minperiod(u) must not divide p
            if p % minperiod(u) == 0 and minperiod(u) != p:
                continue
            out.append((u * (n // p), p))
    return out


def Mbound(n):
    divs = [d for d in range(1, n // 2 + 1) if n % d == 0]
    return max(p + q - gcd(p, q) for p in divs for q in divs)


def windows(diff):
    """maximal blocks of True in diff, as (start,end) inclusive."""
    res = []
    i = 0
    n = len(diff)
    while i < n:
        if diff[i]:
            j = i
            while j + 1 < n and diff[j + 1]:
                j += 1
            res.append((i, j))
            i = j + 1
        else:
            i += 1
    return res


def check_equal_length(nmax):
    print("=== equal lengths, exhaustive over all pairs of distinct non-primitive words ===")
    print(" n  M(n) 2n/3  minwin  n/3+1  pred(min)  min2win  pred2  viol")
    for n in range(2, nmax + 1):
        W = nonprimitive_words(n)
        if len(W) < 2:
            continue
        M = Mbound(n)
        best1 = None
        best1w = None
        best2 = None
        viol = 0
        gapviol = 0
        for i in range(len(W)):
            xi, p = W[i]
            for j in range(i + 1, len(W)):
                yj, q = W[j]
                g = gcd(p, q)
                bound = n - (p + q - g) + 1
                diff = [a != b for a, b in zip(xi, yj)]
                bl = windows(diff)
                # one window = span
                span = bl[-1][1] - bl[0][0] + 1
                if span < bound:
                    viol += 1
                    if viol < 4:
                        print("   VIOLATION C+", n, xi, yj, p, q, span, bound)
                if best1 is None or span < best1:
                    best1, best1w = span, (xi, yj, p, q)
                # cyclic agreement gaps: gaps between consecutive blocks + wrap gap
                gaps = [bl[k + 1][0] - bl[k][1] - 1 for k in range(len(bl) - 1)]
                gaps.append(bl[0][0] + (n - 1 - bl[-1][1]))
                if max(gaps) > p + q - g - 1:
                    gapviol += 1
                    if gapviol < 4:
                        print("   VIOLATION gap", n, xi, yj, p, q, max(gaps), p + q - g - 1)
                # best cover by 2 intervals = span minus largest interior gap
                if len(bl) == 1:
                    t2 = span
                else:
                    t2 = span - max(gaps[:-1])
                if best2 is None or t2 < best2:
                    best2 = t2
        pred2 = max(2 if len(W) >= 2 else 0, n - 2 * (M - 1))
        print("%3d %4d %5.1f  %5d  %5d  %7d  %7d  %5d  %4d" %
              (n, M, 2 * n / 3, best1, n // 3 + 1, n - M + 1, best2, pred2, viol + gapviol))
        if best1 != n - M + 1:
            print("    note: min window %d != n-M(n)+1 = %d (bound not attained at this n)"
                  % (best1, n - M + 1))
        if best1 == n // 3 + 1:
            print("    sharp at n/3+1, witness:", "".join(map(str, best1w[0])),
                  "".join(map(str, best1w[1])), "periods", best1w[2], best1w[3])


def check_unequal(nmax):
    print()
    print("=== different lengths: lcp+lcs <= p+q-g-1 unless powers of a common primitive word ===")
    allw = {}
    for n in range(1, nmax + 1):
        allw[n] = nonprimitive_words(n)
    viol = 0
    tight = {}
    for n in range(2, nmax + 1):
        for m in range(n, nmax + 1):
            for (x, p) in allw[n]:
                for (y, q) in allw[m]:
                    if n == m and x == y:
                        continue
                    g = gcd(p, q)
                    a = 0
                    while a < min(n, m) and x[a] == y[a]:
                        a += 1
                    b = 0
                    while b < min(n, m) and x[n - 1 - b] == y[m - 1 - b]:
                        b += 1
                    common_power = (p == q and x[:p] == y[:p])
                    if a + b >= p + q - g:
                        if not common_power:
                            viol += 1
                            if viol < 6:
                                print("   VIOLATION C3", x, y, p, q, a, b, p + q - g - 1)
                    else:
                        if a + b == p + q - g - 1:
                            tight[(n, m, p, q)] = (x, y, a, b)
    print("  violations:", viol, " (0 expected);  tight instances:", len(tight))
    for k in sorted(tight)[:6]:
        x, y, a, b = tight[k]
        print("   tight n,m,p,q=%s lcp=%d lcs=%d  %s | %s" %
              (k, a, b, "".join(map(str, x)), "".join(map(str, y))))


def check_two_window_family(nmax):
    print()
    print("=== explicit 2-window family: x = 0^n, y = (0^{n/2-1}1)^2  ===")
    for n in range(4, nmax + 1, 2):
        x = (0,) * n
        y = ((0,) * (n // 2 - 1) + (1,)) * 2
        p, q = minperiod(x), minperiod(y)
        d = [a != b for a, b in zip(x, y)]
        bl = windows(d)
        tot = sum(e - s + 1 for s, e in bl)
        g = gcd(p, q)
        print("  n=%3d p=%d q=%d blocks=%s total=%d  per-gap bound=%d  gaps=%s" %
              (n, p, q, bl, tot,
               p + q - g - 1,
               [bl[k + 1][0] - bl[k][1] - 1 for k in range(len(bl) - 1)] +
               [bl[0][0] + (n - 1 - bl[-1][1])]))


def check_M():
    print()
    print("=== M(n) = max{p+q-gcd(p,q): p,q|n, p,q<=n/2} vs 2n/3 ===")
    bad = [n for n in range(2, 400) if Mbound(n) > 2 * n / 3 + 1e-9]
    print("  n<400 with M(n) > 2n/3:", bad, "(expected [])")
    eq = [n for n in range(2, 100) if abs(Mbound(n) - 2 * n / 3) < 1e-9]
    print("  n<100 with M(n) = 2n/3:", eq, "(expected multiples of 6)")


if __name__ == "__main__":
    nmax_eq = int(sys.argv[1]) if len(sys.argv) > 1 else 22
    nmax_un = int(sys.argv[2]) if len(sys.argv) > 2 else 18
    check_M()
    check_two_window_family(24)
    check_equal_length(nmax_eq)
    check_unequal(nmax_un)
