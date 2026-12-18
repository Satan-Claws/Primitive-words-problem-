#!/usr/bin/env python3
"""r7_unifac: checks for the unique-factor / UMR_cyc report.

All detail goes to r7_unifac_out.txt; stdout is a <=20 line summary.
Tests
  T1  densities: UMR_cyc, tie-at-second-level (the ET-cyc hypothesis), LeadMax_b
  T2  densities of UF_k (some cyclic k-factor unique) and AD_k (all distinct)
  T3  Lemma UF-R' (block survival): random k-distinct words, random r-block
      surgeries (pump-down and interchange); check 2|P| > n'  =>  w' in UF_k
  T4  exhaustive soundness at n=16: UF_k subset Q, and D_k > n/2 => primitive
"""
import random, sys
from itertools import product

OUT = open(__file__.replace('_check.py', '_out.txt'), 'w')
def log(s): OUT.write(str(s) + "\n")

def cyc_runs(w, c='1'):
    n = len(w)
    if all(x == c for x in w): return [n]
    # rotate so that position 0 starts a run
    s = next(i for i in range(n) if w[i] == c and w[(i-1) % n] != c) if c in w else None
    if s is None: return []
    r, runs, i = 0, [], 0
    v = w[s:] + w[:s]
    while i < n:
        if v[i] == c:
            j = i
            while j < n and v[j] == c: j += 1
            runs.append(j - i); i = j
        else: i += 1
    return runs

def umr_cyc(w, c='1'):
    r = cyc_runs(w, c)
    return len(r) > 0 and r.count(max(r)) == 1

def tie_second(w, c='1'):
    """unique champion AND max of the rest attained >= 2 times (ET-cyc hypothesis)"""
    r = sorted(cyc_runs(w, c), reverse=True)
    if len(r) < 3 or r[0] == r[1]: return False
    return r[1] == r[2]

def leadmax(w, c='1'):
    r = cyc_runs(w, c)
    if not r or w[0] != c or w[-1] == c: return False
    j = 0
    while j < len(w) and w[j] == c: j += 1
    return j == max(r)

def cyc_factors(w, k):
    n = len(w); d = {}
    for p in range(n):
        f = (w + w)[p:p+k]
        d.setdefault(f, []).append(p)
    return d

def uf(w, k):   return any(len(v) == 1 for v in cyc_factors(w, k).values())
def ad(w, k):   return all(len(v) == 1 for v in cyc_factors(w, k).values())
def ndist(w,k): return len(cyc_factors(w, k))

def primitive(w):
    n = len(w)
    for q in range(2, n + 1):
        if n % q == 0 and w == w[:n//q] * q: return False
    return True

random.seed(7)
S = []

# ---- T1 run statistics -------------------------------------------------
for n in (512, 4096):
    N = 4000 if n == 512 else 1500
    ws = [''.join(random.choice('01') for _ in range(n)) for _ in range(N)]
    a = sum(umr_cyc(w) for w in ws) / N
    b = sum(tie_second(w) for w in ws) / N
    c = sum(leadmax(w) for w in ws) / N
    S.append(f"T1 n={n:5d}: dens UMR_cyc={a:.3f}  tie-at-2nd={b:.3f}  LeadMax_b={c:.4f} (n*LM={c*n:.2f})")
    log(f"T1 n={n} N={N} umr={a} tie2={b} leadmax={c}")

# ---- T2 unique-factor densities ---------------------------------------
import math
for n in (256, 1024):
    N = 400
    ws = [''.join(random.choice('01') for _ in range(n)) for _ in range(N)]
    k1 = int(math.log2(n))                 # ~ log2 n
    k2 = 2 * int(math.log2(n)) + 2         # ~ 2 log2 n + 2
    u1 = sum(uf(w, k1) for w in ws) / N
    u2 = sum(uf(w, k2) for w in ws) / N
    a2 = sum(ad(w, k2) for w in ws) / N
    S.append(f"T2 n={n:5d}: UF_k dens k={k1}: {u1:.3f}   k={k2}: {u2:.3f}   AD_k k={k2}: {a2:.3f}")
    log(f"T2 n={n} k1={k1} u1={u1} k2={k2} u2={u2} ad={a2}")

# ---- T3 Lemma UF-R' : block-survival criterion -------------------------
def surgery(w, k, mode):
    """returns (w', P) ; P = start positions whose k-window sits inside one block"""
    n = len(w)
    if mode == 'pumpdown':            # delete two disjoint intervals
        cuts = sorted(random.sample(range(n), 4))
        i1, j1, i2, j2 = cuts
        j1 = min(j1, i1 + 6); j2 = min(j2, i2 + 6)
        if j1 >= i2: return None
        keep = list(range(0, i1)) + list(range(j1, i2)) + list(range(j2, n))
        src = [('w', p) for p in keep]
    else:                             # interchange: replace a window by foreign material
        i = random.randrange(n); L = random.randrange(1, 8)
        j = min(n, i + L)
        new = [('x', None)] * (j - i)
        src = [('w', p) for p in range(i)] + new + [('w', p) for p in range(j, n)]
    wp = ''.join(w[p] if t == 'w' else random.choice('01') for t, p in src)
    m = len(wp)
    # blocks = maximal stretches of consecutive original positions
    P = []
    for p in range(m):
        win = [src[(p + t) % m] for t in range(k)]
        ok = all(win[t][0] == 'w' for t in range(k)) and \
             all(win[t][1] == (win[0][1] + t) % n for t in range(k))
        if ok: P.append(p)
    return wp, P

bad = 0; tested = 0; hypo = 0
for n, k in ((40, 12), (64, 14)):
    for _ in range(3000):
        w = ''.join(random.choice('01') for _ in range(n))
        if not ad(w, k): continue
        for mode in ('pumpdown', 'interchange'):
            r = surgery(w, k, mode)
            if r is None: continue
            wp, P = r
            tested += 1
            if 2 * len(P) > len(wp):
                hypo += 1
                if not (uf(wp, k) and primitive(wp)):
                    bad += 1; log(f"T3 VIOLATION {mode} {w} -> {wp}")
S.append(f"T3 block-survival: {tested} surgeries, {hypo} met 2|P|>n', violations={bad}")

# ---- T4 exhaustive soundness + criterion at n=16 -----------------------
n, k = 16, 8
bad1 = bad2 = cnt_uf = cnt_d = 0
for bits in product('01', repeat=n):
    w = ''.join(bits)
    p = primitive(w)
    if uf(w, k):
        cnt_uf += 1
        if not p: bad1 += 1
    if ndist(w, k) > n // 2:
        cnt_d += 1
        if not p: bad2 += 1
S.append(f"T4 n=16,k=8 exhaustive: UF_k {cnt_uf}/65536 (bad {bad1}); D_k>n/2 {cnt_d}/65536 (bad {bad2})")

# ---- T5 seam: can the staircase (p decreasing, q increasing) occur? ----
S.append("T5 see report S4: seam needs p_i<=p_j or q_j<=q_i; adversarial staircase not excluded")

for line in S: print(line)
OUT.close()
