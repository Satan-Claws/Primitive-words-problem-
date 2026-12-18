#!/usr/bin/env python3
"""r8_dk_census.py -- census of the certificate set  S_k(n) = {w in Sigma^n : D_k(w) > n/2}.

Definitions are those of reports/r7_unifac.md:
  the cyclic k-factors of w in Sigma^n are the n windows w[p..p+k-1], indices mod n;
  D_k(w) = number of DISTINCT ones (so sum of multiplicities = n);
  UF_k = {w : some cyclic k-factor occurs exactly once};  AD_k = {w : all n windows distinct}.
Soundness (r7_unifac 2.4): w = u^q => D_k(w) <= n/q, so D_k(w) > n/2 => w primitive.

Outputs:
  T1 exhaustive densities of S_k(n) for both k regimes, with a breakdown of the complement;
  T2 Monte-Carlo densities at larger n;
  T3 rotation invariance of D_k (exhaustive);
  T4 behaviour of D_k under the Lemma UF-R surgeries (bounded block rearrangement).
Run: python3 r8_dk_census.py        (about 2 min, 1 core)
"""
import math, random, sys

def k_double(n):   # the regime of r7_unifac 2.4
    return math.ceil(2 * math.log2(n))

def k_single(n):   # the regime named in the round-8 task statement
    return math.floor(math.log2(n)) + 1

def Dk_int(w, n, k):
    """D_k of the n-bit word w (bit p = letter at position p), cyclically."""
    ww = w | (w << n)
    mask = (1 << k) - 1
    return len({(ww >> p) & mask for p in range(n)})

def Dk_str(s, k):
    n = len(s)
    ss = s + s
    return len({ss[p:p + k] for p in range(n)})

def is_primitive_int(w, n):
    for d in range(1, n):
        if n % d == 0:
            # period d ?
            if all(((w >> i) & 1) == ((w >> (i % d)) & 1) for i in range(n)):
                return False
    return True

def maxrun(w, n):
    """longest cyclic run of equal letters (either letter)."""
    s = format(w, '0%db' % n)
    ss = s + s
    best = cur = 1
    for i in range(1, 2 * n):
        cur = cur + 1 if ss[i] == ss[i - 1] else 1
        best = max(best, cur)
    return min(best, n)

def exhaustive(nmax=20):
    print("T1  exhaustive census of S_k(n) = {D_k(w) > n/2}")
    print("    n   k2  dens S_k2      |comp|  comp:prim  comp:maxrun>=n/2 |"
          "  k1  dens S_k1      |comp|")
    for n in range(6, nmax + 1):
        k2, k1 = k_double(n), k_single(n)
        tot = 1 << n
        c2 = c1 = 0
        comp_prim = comp_run = 0
        half = n / 2
        for w in range(tot):
            d2 = Dk_int(w, n, k2)
            if d2 > half:
                c2 += 1
            else:
                if is_primitive_int(w, n):
                    comp_prim += 1
                if maxrun(w, n) >= n / 2:
                    comp_run += 1
            if k1 != k2:
                d1 = Dk_int(w, n, k1)
                if d1 > half:
                    c1 += 1
            elif d2 > half:
                c1 += 1
        print("  %3d  %3d  %.9f  %8d  %8d  %8d    | %3d  %.9f  %8d"
              % (n, k2, c2 / tot, tot - c2, comp_prim, comp_run, k1, c1 / tot, tot - c1))
        sys.stdout.flush()

def montecarlo(ns=(24, 32, 64, 128, 256, 512, 1024, 4096), trials=2000):
    print()
    print("T2  Monte-Carlo density of S_k(n), %d samples each" % trials)
    print("     n     k2  dens S_k2   mean D_k2/n |    k1  dens S_k1  mean D_k1/n")
    rnd = random.Random(20261218)
    for n in ns:
        k2, k1 = k_double(n), k_single(n)
        h2 = h1 = 0
        s2 = s1 = 0.0
        for _ in range(trials):
            s = ''.join(rnd.choice('01') for _ in range(n))
            d2 = Dk_str(s, k2); d1 = Dk_str(s, k1)
            s2 += d2 / n; s1 += d1 / n
            if d2 > n / 2: h2 += 1
            if d1 > n / 2: h1 += 1
        print("  %5d  %5d  %.5f     %.5f    | %5d  %.5f    %.5f"
              % (n, k2, h2 / trials, s2 / trials, k1, h1 / trials, s1 / trials))
        sys.stdout.flush()

def rotation_check(nmax=16):
    print()
    print("T3  rotation invariance of D_k (exhaustive); violations must be 0")
    for n in range(6, nmax + 1):
        k = k_double(n)
        bad = 0
        for w in range(1 << n):
            d = Dk_int(w, n, k)
            r = ((w >> 1) | (w << (n - 1))) & ((1 << n) - 1)
            if Dk_int(r, n, k) != d:
                bad += 1
        print("    n=%2d k=%2d violations=%d" % (n, k, bad))
        sys.stdout.flush()

def surgery_check(n=400, trials=400):
    """Lemma UF-R surgeries at FIXED relative size: cut w into r blocks, permute them,
    insert mu arbitrary letters.  Does D_k > n/2 survive?"""
    print()
    print("T4  UF-R style surgery (r blocks permuted + mu random letters), n=%d" % n)
    rnd = random.Random(7)
    k = k_double(n)
    for r, mu in ((2, 0), (3, 0), (5, 5), (5, int(.2 * n)), (3, int(.5 * n))):
        kept = 0
        for _ in range(trials):
            s = ''.join(rnd.choice('01') for _ in range(n))
            if Dk_str(s, k) <= n / 2:
                continue
            cuts = sorted(rnd.sample(range(1, n), r - 1))
            blocks = [s[i:j] for i, j in zip([0] + cuts, cuts + [n])]
            rnd.shuffle(blocks)
            t = ''.join(blocks) + ''.join(rnd.choice('01') for _ in range(mu))
            if Dk_str(t, k_double(len(t))) > len(t) / 2:
                kept += 1
        print("    r=%d mu=%4d : stays in S_k %d/%d" % (r, mu, kept, trials))
        sys.stdout.flush()

if __name__ == '__main__':
    exhaustive(int(sys.argv[1]) if len(sys.argv) > 1 else 20)
    montecarlo()
    rotation_check()
    surgery_check()
