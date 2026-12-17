"""Is the core.md residue geometric (fan radii too short) or finite-state
(Psi_C only reads SIGNS of o_k)?

 Psi_sign  = core's Psi with C=inf  (signs and zeros of o_k only)
 Psi_exact = Lemma M violated by the EXACT o-sequence (unbounded memory)
 Psi_mod M = signs/zeros PLUS o_k mod M       (finite state when imbalance <= C:
             keep t mod M and a queue of <=C pending residues)
 Kmax      = max over mismatch j and both fans of min(#left a, #right a)
"""
import sys
from itertools import combinations

def divisors(n): return [d for d in range(1, n) if n % d == 0]
def gen(N, n):
    for S in combinations(range(n), N):
        w = 0
        for i in S: w |= 1 << i
        yield w
def make_prim(n):
    masks = [(d, (1 << (n - d)) - 1) for d in divisors(n)]
    def primitive(w):
        for d, mk in masks:
            if (w >> d) == (w & mk): return False
        return True
    return primitive

def fan(w, c, r):
    L = []; R = []
    for t in range(1, r + 1):
        if (w >> (c - t)) & 1: L.append(t)
        if (w >> (c + t)) & 1: R.append(t)
    return L, R

def imbalance_ok(L, R, C):
    for t in sorted(set(L + R)):
        if abs(sum(1 for x in L if x <= t) - sum(1 for x in R if x <= t)) > C:
            return False
    return True

def violates(o, centre_is_a, key):
    """Lemma M violated, as seen through the abstraction `key` applied to o_k."""
    K = len(o)
    if K < 1: return False
    v = [key(x) for x in o]
    z = [x == 0 for x in o]
    if not centre_is_a:
        return any(x != v[0] for x in v)            # o_k must be constant
    else:
        if any(not z[k] for k in range(1, K, 2)): return True   # o_2,o_4,.. must be 0
        odd = [v[k] for k in range(0, K, 2)]
        return any(x != odd[0] for x in odd)        # o_1,o_3,.. constant

SIGN = lambda x: (x > 0) - (x < 0)

def covered(w, n, C, key):
    m = n // 2
    for j in range(m):
        if ((w >> j) & 1) == ((w >> (j + m)) & 1): continue
        for (c, r) in ((j, j), (j + m, m - 1 - j)):
            L, R = fan(w, c, r)
            K = min(len(L), len(R))
            if K < 1: continue
            if not imbalance_ok(L, R, C): continue
            o = [L[k] - R[k] for k in range(K)]
            if violates(o, bool((w >> c) & 1), key): return True
    return False

def kmax(w, n):
    m = n // 2; best = -1
    for j in range(m):
        if ((w >> j) & 1) == ((w >> (j + m)) & 1): continue
        for (c, r) in ((j, j), (j + m, m - 1 - j)):
            L, R = fan(w, c, r)
            best = max(best, min(len(L), len(R)))
    return best

MODS = [2, 3, 4, 6, 12]
def run(N, ns):
    print(f"### N={N}")
    for n in ns:
        prim = make_prim(n)
        tot = 0
        unc_sign = 0; unc_exact = 0
        unc_mod = {M: 0 for M in MODS}
        unc_mod_C2 = {M: 0 for M in MODS}
        khist = {}
        for w in gen(N, n):
            if not prim(w): continue
            tot += 1
            s = covered(w, n, 10**9, SIGN)
            if s: continue
            unc_sign += 1
            # only words missed by the sign test need the finer tests
            if not covered(w, n, 10**9, lambda x: x):
                unc_exact += 1
                k = kmax(w, n); khist[k] = khist.get(k, 0) + 1
            for M in MODS:
                if not covered(w, n, 10**9, lambda x, M=M: (SIGN(x), x % M)):
                    unc_mod[M] += 1
                if not covered(w, n, 2, lambda x, M=M: (SIGN(x), x % M)):
                    unc_mod_C2[M] += 1
        print(f"  n={n}: prim={tot} uncovered[sign,C=inf]={unc_sign} ({unc_sign/tot:.4f})"
              f"  uncovered[exact o]={unc_exact} ({unc_exact/tot:.4f})")
        print(f"      uncovered[sign+mod M, C=inf]: " +
              "  ".join(f"M={M}:{unc_mod[M]}" for M in MODS))
        print(f"      uncovered[sign+mod M, C=2  ]: " +
              "  ".join(f"M={M}:{unc_mod_C2[M]}" for M in MODS))
        print(f"      Kmax histogram on the exact-o residue: {sorted(khist.items())}")
        sys.stdout.flush()

if __name__ == "__main__":
    run(6, [12, 16, 20, 24])
    run(10, [16, 20])
