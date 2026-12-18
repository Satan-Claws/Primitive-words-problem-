#!/usr/bin/env python3
"""r8_tower: exact counts of the primitive necklaces that NO sound size-typed
T_C / U_C operator can reach (level-1 unreachable), for every length up to N.

Structure used (proved in the report, verified by r8_tower_barrier.py canon):
  * a necklace with Delta = 0 is a cyclic sequence of r >= 1 excursions E_j,
    |Exc_s| = Catalan(s-1), |E_j| = 2 s_j, n = 2 sum s_j;
  * a necklace with Delta = d > 0 is a cyclic sequence of d first-passage pieces,
    |P_s| = Catalan(s-1), |f_j| = 2 s_j - 1, n = 2 sum s_j - d;  Delta < 0 by swap.
  * primitive  <=>  the cyclic piece sequence is primitive;
  * reachable by some sound T_C/U_C  =>  the cyclic SIZE sequence is primitive.

So, writing  Eprim(r,m) = #{linear piece sequences of length r, total size m, primitive}
and         Sprim(r,m) = #{same, but with primitive SIZE sequence},
the number of primitive necklaces with r pieces and total size m is Eprim(r,m)/r,
and the number of those that are level-1 unreachable is (Eprim(r,m) - Sprim(r,m))/r
(E-imprimitive implies size-imprimitive, so the two Moebius sums subtract cleanly).

Usage:  python3 -I r8_tower_count.py N        (N = largest word length)
        python3 -I r8_tower_count.py N check  (also cross-check the necklace totals)
"""
import sys
from math import comb


def catalan(k):
    return comb(2 * k, k) // (k + 1)


def mobius_table(n):
    mu = [1] * (n + 1)
    primes = []
    is_c = [False] * (n + 1)
    for i in range(2, n + 1):
        if not is_c[i]:
            primes.append(i)
            mu[i] = -1
        for p in primes:
            if i * p > n:
                break
            is_c[i * p] = True
            if i % p == 0:
                mu[i * p] = 0
                break
            mu[i * p] = -mu[i]
    return mu


def polmul(a, b, M):
    out = [0] * (M + 1)
    for i, ai in enumerate(a):
        if not ai:
            continue
        if i > M:
            break
        for j, bj in enumerate(b):
            if i + j > M:
                break
            if bj:
                out[i + j] += ai * bj
    return out


def polpow(a, e, M):
    r = [0] * (M + 1)
    r[0] = 1
    base = a[:M + 1] + [0] * max(0, M + 1 - len(a))
    while e:
        if e & 1:
            r = polmul(r, base, M)
        base = polmul(base, base, M)
        e >>= 1
    return r


def main():
    N = int(sys.argv[1])
    docheck = len(sys.argv) > 2 and sys.argv[2] == "check"
    M = N  # max total size m we ever need (n = 2m - r <= 2m, and m <= N)
    MU = mobius_table(N + 1)

    # f(x) = sum_s Catalan(s-1) x^s ; g_k(x) = sum_s Catalan(s-1)^k x^s
    cat = [0] + [catalan(s - 1) for s in range(1, M + 1)]

    gcache = {}

    def g(k):
        if k not in gcache:
            gcache[k] = [0] + [cat[s] ** k for s in range(1, M + 1)]
        return gcache[k]

    fpow = {}

    def fp(d):
        if d not in fpow:
            fpow[d] = polpow(g(1), d, M)
        return fpow[d]

    gpow = {}

    def gp(k, d):
        if (k, d) not in gpow:
            gpow[(k, d)] = polpow(g(k), d, M)
        return gpow[(k, d)]

    def Eprim(r, m):
        t = 0
        for d in range(1, r + 1):
            if r % d:
                continue
            if (m * d) % r:
                continue
            t += MU[r // d] * fp(d)[(m * d) // r]
        return t

    def Sprim(r, m):
        t = 0
        for d in range(1, r + 1):
            if r % d:
                continue
            if (m * d) % r:
                continue
            t += MU[r // d] * gp(r // d, d)[(m * d) // r]
        return t

    # accumulate per length n
    tot = [0] * (N + 1)      # primitive necklaces
    bad = [0] * (N + 1)      # level-1 unreachable
    btot = [0] * (N + 1)     # balanced primitive necklaces
    bbad = [0] * (N + 1)

    # Delta = 0 : n = 2m, r >= 1 pieces, each size >= 1 so r <= m
    for m in range(1, N // 2 + 1):
        n = 2 * m
        for r in range(1, m + 1):
            e = Eprim(r, m)
            if e == 0:
                continue
            s = Sprim(r, m)
            assert e % r == 0 and (e - s) % r == 0, (r, m, e, s)
            tot[n] += e // r
            bad[n] += (e - s) // r
            btot[n] += e // r
            bbad[n] += (e - s) // r

    # Delta = d > 0 (and its swap): r = d pieces, n = 2m - d
    for m in range(1, N + 1):
        for r in range(1, m + 1):
            n = 2 * m - r
            if n > N or n < 1:
                continue
            e = Eprim(r, m)
            if e == 0:
                continue
            s = Sprim(r, m)
            assert e % r == 0 and (e - s) % r == 0, (r, m, e, s)
            tot[n] += 2 * (e // r)
            bad[n] += 2 * ((e - s) // r)

    if docheck:
        print("cross-check against the exact primitive-necklace count (1/n) sum mu(e) 2^(n/e):")
        ok = True
        for n in range(1, N + 1):
            t = 0
            for e in range(1, n + 1):
                if n % e == 0:
                    t += MU[e] * 2 ** (n // e)
            t //= n
            if t != tot[n]:
                ok = False
                print(f"  MISMATCH n={n}: formula {t} vs structure {tot[n]}")
        print("  all lengths agree" if ok else "  MISMATCHES ABOVE")
        print()

    print("  n |  primitive necklaces |  level-1 unreachable | share   ||"
          "  balanced prim |  bal unreachable | bal share")
    for n in range(2, N + 1):
        sh = bad[n] / tot[n] if tot[n] else 0.0
        bsh = bbad[n] / btot[n] if btot[n] else 0.0
        print(f"{n:3d} | {tot[n]:20d} | {bad[n]:20d} | {sh:.5f} ||"
              f" {btot[n]:14d} | {bbad[n]:16d} | {bsh:.5f}")


if __name__ == "__main__":
    main()
