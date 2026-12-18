"""r7_nested: measurements around the mirror-fan certificate of round6 reports/core.md.

 (1) reproduce the C=inf uncovered counts, extend in n;
 (2) classify the residue (why the fan sees nothing);
 (3) the "nested shape" grammar  S -> xSy | M ,  M -> c N d (c!=d),  N -> uNv | eps
     generates exactly the even-length NON-palindromes: measure what it would cover
     and how badly it breaks soundness;
 (4) a new sound signal outside Lemma M: "no match in either fan".
"""
import sys
from itertools import combinations

def divisors(n):
    return [d for d in range(1, n) if n % d == 0]

def gen(N, n):
    for S in combinations(range(n), N):
        w = 0
        for i in S:
            w |= 1 << i
        yield w

def make_prim(n):
    ds = divisors(n)
    masks = [(d, (1 << (n - d)) - 1) for d in ds]
    def primitive(w):
        for d, mk in masks:
            if (w >> d) == (w & mk):
                return False
        return True
    return primitive

def gapsN(w, n, N):
    pos = [i for i in range(n) if (w >> i) & 1]
    return [(pos[(i + 1) % N] - pos[i] - 1) % n for i in range(N)]

def two_periodic_gaps(g):
    N = len(g)
    return N % 2 == 0 and all(g[i] == g[(i + 2) % N] for i in range(N))

# ---------- core's Psi_C on a mirror fan ----------
def psi(w, n, c, r, C):
    L = []; R = []
    for t in range(1, r + 1):
        if (w >> (c - t)) & 1: L.append(t)
        if (w >> (c + t)) & 1: R.append(t)
    K = min(len(L), len(R))
    if K < 1: return False
    # bounded imbalance
    i = j = 0; li = len(L); rj = len(R)
    for t in sorted(set(L + R)):
        a = sum(1 for x in L if x <= t); b = sum(1 for x in R if x <= t)
        if abs(a - b) > C: return False
    o = [L[k] - R[k] for k in range(K)]
    s = [(x > 0) - (x < 0) for x in o]
    if not ((w >> c) & 1):          # centre b
        return any(x != s[0] for x in s)
    else:                            # centre a
        if any(o[k] != 0 for k in range(1, K, 2)): return True
        odd = [s[k] for k in range(0, K, 2)]
        return any(x != odd[0] for x in odd)

def accept(w, n, C):
    m = n // 2
    for j in range(m):
        if ((w >> j) & 1) == ((w >> (j + m)) & 1): continue
        if psi(w, n, j, j, C) or psi(w, n, j + m, m - 1 - j, C): return True
    return False

def fan_blind(w, n):
    """True iff for EVERY mismatch j, both fans have min(#L,#R)=0 (no paired a-event)."""
    m = n // 2
    for j in range(m):
        if ((w >> j) & 1) == ((w >> (j + m)) & 1): continue
        for (c, r) in ((j, j), (j + m, m - 1 - j)):
            nl = sum(1 for t in range(1, r + 1) if (w >> (c - t)) & 1)
            nr = sum(1 for t in range(1, r + 1) if (w >> (c + t)) & 1)
            if min(nl, nr) >= 1: return False
    return True

# ---------- nested shape = even-length non-palindrome ----------
def nonpal(w, n):
    for j in range(n // 2):
        if ((w >> j) & 1) != ((w >> (n - 1 - j)) & 1): return True
    return False

# ---------- new sound test: no match in either fan ----------
def zero_match(w, n):
    m = n // 2
    for j in range(m):
        if ((w >> j) & 1) == ((w >> (j + m)) & 1): continue
        ok = True
        for (c, r) in ((j, j), (j + m, m - 1 - j)):
            for t in range(1, r + 1):
                if ((w >> (c - t)) & 1) == ((w >> (c + t)) & 1):
                    ok = False; break
            if not ok: break
        if ok: return True
    return False

def run(N, nmax, do_extra_at):
    print(f"### N={N}")
    for n in range(N, nmax + 1, 2):
        prim = make_prim(n)
        tot = 0; unc = 0; blind = 0; unc_nonpal = 0; zm_new = 0
        bad_nested = 0; nonprim = 0
        for w in gen(N, n):
            p = prim(w)
            if p:
                tot += 1
                if not accept(w, n, 100):
                    unc += 1
                    if n in do_extra_at:
                        if fan_blind(w, n): blind += 1
                        if nonpal(w, n): unc_nonpal += 1
                        if zero_match(w, n): zm_new += 1
            else:
                nonprim += 1
                if n in do_extra_at and nonpal(w, n): bad_nested += 1
        frac = unc / tot if tot else 0.0
        extra = ""
        if n in do_extra_at:
            extra = (f"  | fan-blind={blind} nonpal(unc)={unc_nonpal} zero-match-new={zm_new}"
                     f" | nonprim={nonprim} of which nonpal={bad_nested}")
        print(f"  n={n:3d} prim={tot:8d} uncovered(C=inf)={unc:8d} frac={frac:.4f}{extra}")
        sys.stdout.flush()

if __name__ == "__main__":
    run(6, 28, {12, 16, 20})
    run(10, 20, {20})
