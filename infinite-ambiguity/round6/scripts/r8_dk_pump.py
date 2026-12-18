#!/usr/bin/env python3
"""r8_dk_pump.py -- verification of Theorem DK (report r8_dk.md).

Theorem DK says: for z = u v w x y with |vx| >= 1 and z_i = u v^i w x^i y,
    D_k(z_i)  <=  |z| + 2k - 2            for every i with i|v| >= k and i|x| >= k,
hence D_k(z_i) <= n_i/2 for all large i, whatever the fixed z and the decomposition.
Since an infinite CF language contains such a family (Bar-Hillel), no infinite CF L
can satisfy D_k(w) > |w|/2 for all w in L.

T5 tests the bound on random decompositions and reports the crossover i* = least i
   with D_k(z_i) <= n_i/2.
T6 checks that the WEAKER certificate UF_k ("some cyclic k-factor occurs exactly once")
   does survive the same pumping -- i.e. that the collapse is special to the count.
Run: python3 r8_dk_pump.py            (about 1 min, 1 core)
"""
import math, random, sys

def k_of(n):
    return math.ceil(2 * math.log2(n))

def windows(s):
    return s

def Dk(s, k):
    n = len(s); ss = s + s
    return len({ss[p:p + k] for p in range(n)})

def has_unique_factor(s, k):
    n = len(s); ss = s + s
    from collections import Counter
    c = Counter(ss[p:p + k] for p in range(n))
    return any(v == 1 for v in c.values())

def pump(u, v, w, x, y, i):
    return u + v * i + w + x * i + y

def T5(trials=60, seed=11):
    rnd = random.Random(seed)
    print("T5  bound  D_k(z_i) <= |z| + 2k - 2  and crossover i* (D_k <= n/2)")
    print("    |z| |u||v||w||x||y|   i*   n(i*)  k   D_k(z_i*)   n/2   max slack over i<=120")
    viol = 0
    for t in range(trials):
        while True:
            lu, lv, lw, lx, ly = [rnd.randint(0, 6) for _ in range(5)]
            if lv + lx >= 1:
                break
        u, v, w, x, y = (''.join(rnd.choice('01') for _ in range(L))
                         for L in (lu, lv, lw, lx, ly))
        z = u + v + w + x + y
        if len(z) == 0:
            continue
        istar = None
        worst = -10**9
        for i in range(1, 121):
            s = pump(u, v, w, x, y, i)
            n = len(s)
            if n < 4:
                continue
            k = k_of(n)
            d = Dk(s, k)
            # the structural bound, valid once the periodic blocks are at least k long
            if (lv == 0 or i * lv >= k) and (lx == 0 or i * lx >= k):
                slack = d - (len(z) + 2 * k - 2)
                worst = max(worst, slack)
                if slack > 0:
                    viol += 1
            if istar is None and d <= n / 2:
                istar = i
                ni, ki, di = n, k, d
        if istar is None:
            print("    NO CROSSOVER for z=%r decomposition (%r,%r,%r,%r,%r)" % (z, u, v, w, x, y))
        elif t < 20:
            print("    %3d  %2d %2d %2d %2d %2d  %4d  %5d %3d  %6d   %6.1f   %+d"
                  % (len(z), lu, lv, lw, lx, ly, istar, ni, ki, di, ni / 2, worst))
    print("    violations of the bound  D_k <= |z|+2k-2 : %d   (must be 0)" % viol)

def T6(seed=5):
    print()
    print("T6  same pumped words: does the WEAKER certificate UF_k survive?")
    print("     i      n    k   D_k   n/2   D_k>n/2   UF_k")
    u, v, w, x, y = '1', '01', '1100', '10', '0'
    for i in (1, 2, 4, 8, 16, 32, 64, 128, 256):
        s = pump(u, v, w, x, y, i)
        n = len(s); k = k_of(n); d = Dk(s, k)
        print("  %5d  %5d  %3d  %4d  %5.1f    %-5s     %s"
              % (i, n, k, d, n / 2, d > n / 2, has_unique_factor(s, k)))

def T7(seed=3, trials=200):
    """How far above n/2 does a random word sit, and how fast does one pumped block
    drag it below?  w = (random prefix) + 0^m, i.e. a single pumped block v = '0'."""
    print()
    print("T7  one pumped block of relative length rho inside an otherwise random word")
    print("    n=1024, k=20:  rho   mean D_k/n   frac with D_k>n/2")
    rnd = random.Random(seed)
    n = 1024; k = k_of(n)
    for rho in (0.0, 0.1, 0.25, 0.4, 0.5, 0.6, 0.75, 0.9):
        m = int(rho * n)
        hits = 0; tot = 0.0
        for _ in range(60):
            s = ''.join(rnd.choice('01') for _ in range(n - m)) + '0' * m
            d = Dk(s, k); tot += d / n
            if d > n / 2:
                hits += 1
        print("                   %.2f   %.4f       %.3f" % (rho, tot / 60, hits / 60))

def T8(maxlen=2, imax=32):
    """Adversarial EXHAUSTIVE check of Lemma PC: all (u,v,w,x,y) with |.| <= maxlen,
    |vx| >= 1, all i <= imax with i|v| >= k and i|x| >= k."""
    print()
    print("T8  exhaustive check of Lemma PC over all |u|,|v|,|w|,|x|,|y| <= %d, i <= %d" % (maxlen, imax))
    alpha = ['']
    for L in range(1, maxlen + 1):
        alpha += [format(j, '0%db' % L) for j in range(1 << L)]
    tested = viol = nocross = 0
    fams = 0
    for u in alpha:
        for v in alpha:
            for w in alpha:
                for x in alpha:
                    for y in alpha:
                        if len(v) + len(x) == 0:
                            continue
                        z = u + v + w + x + y
                        fams += 1
                        cross = False
                        for i in range(1, imax + 1):
                            s = pump(u, v, w, x, y, i)
                            n = len(s)
                            if n < 4:
                                continue
                            k = k_of(n)
                            if (len(v) and i * len(v) < k) or (len(x) and i * len(x) < k):
                                continue
                            d = Dk(s, k)
                            tested += 1
                            if d > len(z) + 2 * k - 2:
                                viol += 1
                                print("    VIOLATION", (u, v, w, x, y), i, d, len(z) + 2 * k - 2)
                            if d <= n / 2:
                                cross = True
                        if not cross:
                            nocross += 1
                            if nocross < 5:
                                print("    no crossover up to i=%d for %r" % (imax, (u, v, w, x, y)))
    print("    families=%d  (i,family) pairs tested=%d  bound violations=%d  families with no crossover=%d"
          % (fams, tested, viol, nocross))

if __name__ == '__main__':
    T5(); T6(); T7(); T8()
