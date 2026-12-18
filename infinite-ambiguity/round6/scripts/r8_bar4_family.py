#!/usr/bin/env python3
"""r8_bar4 -- stress one candidate universally-safe tuple family to large n and large
pump exponent.  sigma_j(n) = (0, j, j+1, n):  alpha = eps, beta = w[0,j), gamma = w[j,j+1),
delta = w[j+1,n), eps = eps.   Recombination  Z = beta_u^m gamma_v delta_u^m  (u,v in T).
j = 0 degenerates to Z = gamma_v . delta_u^m = 1 . (y 0 y)^m.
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

def Tset(n):
    h = n // 2
    return ['1' + (format(k, '0%db' % (h - 1)) if h > 1 else '') + '0' +
            (format(k, '0%db' % (h - 1)) if h > 1 else '') for k in range(1 << (h - 1))]

MMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 12
print('tuple family sigma_j(n) = (0, j, j+1, n), m = 0..%d, all u,v in T cap Sigma^n' % MMAX)
for n in range(4, 23, 2):
    T = Tset(n)
    good = []
    for j in range(0, n):
        ok = True
        for u in T:
            be, de = u[:j], u[j + 1:]
            if not be and not de:
                ok = False; break
            for v in T:
                ga = v[j:j + 1]
                for m in range(MMAX + 1):
                    z = be * m + ga + de * m
                    if z and not primitive(z):
                        ok = False; break
                if not ok: break
            if not ok: break
        if ok:
            good.append(j)
    print('n=%2d |T|=%5d  universally safe j: %s' % (n, len(T), good))
    sys.stdout.flush()
