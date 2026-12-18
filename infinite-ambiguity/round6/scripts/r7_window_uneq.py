#!/usr/bin/env python3
"""Different-length transplants between non-primitive words (round 7, task r7_window).

For all non-primitive x in Sigma^n, y in Sigma^m (n,m <= NMAX), with
a = |lcp(x,y)|, b = |lcs(x,y)|, p = per(x), q = per(y), g = gcd(p,q):

  (C3)  a + b <= p + q - g - 1,   unless x = u^i and y = u^j for one primitive u.
  (S)   if additionally x and y are both non-squares (p <= n/3, q <= m/3) then
        7*min(n,m) <= 24*s + 18*s' is forced, where s = n-a-b, s' = m-a-b;
        checked here in the contrapositive form: list every pair with both
        non-squares and s + s' small relative to n.

Usage: python3 r7_window_uneq.py [NMAX]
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
    out = []
    for p in sorted(d for d in range(1, n) if n % d == 0):
        for u in product((0, 1), repeat=p):
            mp = minperiod(u)
            if mp != p and p % mp == 0:
                continue
            out.append((u * (n // p), p))
    return out


def main(nmax):
    allw = {n: nonprimitive_words(n) for n in range(1, nmax + 1)}
    viol3 = 0
    worst = []          # (ratio, ...) for the square-forcing corollary
    tight = []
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
                    common = (p == q and x[:p] == y[:p])
                    if a + b >= p + q - g and not common:
                        viol3 += 1
                        if viol3 < 5:
                            print("VIOLATION C3", x, y, p, q, a, b)
                    if not common and a + b == p + q - g - 1 and p == n // 2 and q == m // 2 and n != m:
                        tight.append((n, m, "".join(map(str, x)), "".join(map(str, y)), a, b))
                    # square-forcing corollary: both non-squares
                    if not common and 2 * p < n and 2 * q < m:
                        s, sp = n - a - b, m - a - b
                        if s >= 0 and sp >= 0:
                            worst.append(((24 * s + 18 * sp) / (7.0 * min(n, m)), n, m, p, q, s, sp))
    print("C3 violations:", viol3, "(0 expected)")
    worst.sort()
    print("square-forcing corollary 7*min(n,m) <= 24s+18s' : min ratio over all")
    print("  non-square pairs =", round(worst[0][0], 3) if worst else "n/a",
          "(must be >= 1); 5 smallest:")
    for w in worst[:5]:
        print("   ratio=%.3f n=%d m=%d p=%d q=%d s=%d s'=%d" % w)
    print("tight unequal-length square pairs (a+b = p+q-g-1), first 5:")
    for t in tight[:5]:
        print("  ", t)


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 16)
