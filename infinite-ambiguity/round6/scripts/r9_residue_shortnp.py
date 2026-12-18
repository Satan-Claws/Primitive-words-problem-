#!/usr/bin/env python3
"""r9_residue -- shortest non-primitive member of PFX_j = {1 p u 0 p v : |p|=j, |u|=|v|}.
Enumerates proper powers v^e (e >= 2) of each even length and tests membership
structurally.  Exhaustive for lengths <= LMAX.
"""
import sys

def primitive(s):
    n = len(s)
    if n <= 1:
        return n == 1
    for p in range(1, n // 2 + 1):
        if n % p == 0 and s[:p] * (n // p) == s:
            return False
    return True

def in_pfx(w, j):
    n = len(w)
    if n % 2 or n < 2 * j + 2:
        return False
    t = (n - 2 * j - 2) // 2                    # |u| = |v| = t
    return w[0] == '1' and w[1 + j + t:2 + 2 * j + t] == '0' + w[1:j + 1]

LMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 32
for j in (1, 2, 3, 4):
    hit = None
    for L in range(2, LMAX + 1, 2):
        for d in range(1, L):
            if L % d or L // d < 2:
                continue
            for k in range(1 << d):
                w = format(k, '0%db' % d) * (L // d)
                if in_pfx(w, j):
                    hit = (w, format(k, '0%db' % d), L // d)
                    break
            if hit:
                break
        if hit:
            break
    w, v, e = hit
    assert not primitive(w) and primitive(v) and v * e == w
    print('PFX%d: shortest non-primitive member %s = (%s)^%d, |w| = %d = 6*%d+6'
          % (j, w, v, e, len(w), j))
