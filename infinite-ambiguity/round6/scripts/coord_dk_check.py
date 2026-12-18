"""Coordinator check of r8_dk's Theorem DK / Lemma PC. Independent of the agent's scripts."""
import random, math, itertools

def dk(w, k):
    n = len(w)
    if n == 0: return 0
    ww = w + w
    return len({ww[p:p+k] for p in range(n)})          # distinct cyclic k-factors

def is_prim(w):
    n = len(w)
    for d in range(1, n):
        if n % d: continue
        if all(w[i] == w[i-d] for i in range(d, n)): return False
    return n > 0

# ---- Check 1: Lemma PC.  D_k(u v^i w x^i y) <= |z| + 2k - 2, uniformly in i.
random.seed(11)
worst = -10**9; viol = 0; trials = 0
for _ in range(4000):
    parts = []
    for L in (random.randint(0,4), random.randint(1,4), random.randint(0,4),
              random.randint(1,4), random.randint(0,4)):
        parts.append(''.join(random.choice('ab') for _ in range(L)))
    u, v, w_, x, y = parts
    z = u+v+w_+x+y
    for i in (0,1,2,3,5,8,13,21,40):
        zi = u + v*i + w_ + x*i + y
        if not zi: continue
        n = len(zi)
        for k in (2, 3, 5, max(1, math.ceil(2*math.log2(n))) if n>1 else 1):
            if k > n: continue
            trials += 1
            bound = len(z) + 2*k - 2
            d = dk(zi, k)
            worst = max(worst, d - bound)
            if d > bound: viol += 1
print(f"[1] Lemma PC  trials={trials}  violations={viol}  max(D_k - (|z|+2k-2)) = {worst}")

# ---- Check 2: the theorem's punchline. For a FIXED pumping family, does D_k(z_i) fall below n_i/2?
random.seed(5)
fams = 0; never_falls = 0; max_i_star = 0
for _ in range(3000):
    u  = ''.join(random.choice('ab') for _ in range(random.randint(0,3)))
    v  = ''.join(random.choice('ab') for _ in range(random.randint(1,3)))
    w_ = ''.join(random.choice('ab') for _ in range(random.randint(0,3)))
    x  = ''.join(random.choice('ab') for _ in range(random.randint(1,3)))
    y  = ''.join(random.choice('ab') for _ in range(random.randint(0,3)))
    fams += 1
    fell = False; i_star = None
    for i in range(1, 200):
        zi = u + v*i + w_ + x*i + y
        n = len(zi)
        k = max(1, math.ceil(2*math.log2(n)))
        if dk(zi, k) <= n/2:
            fell = True; i_star = i; break
    if not fell: never_falls += 1
    else: max_i_star = max(max_i_star, i_star)
print(f"[2] pumping families={fams}  never cross below n/2: {never_falls}  max i* = {max_i_star}")

# ---- Check 3: soundness direction used by both reports: D_k(w) > n/2  =>  w primitive.
bad = 0; tested = 0
for n in range(2, 19):
    k = max(1, math.ceil(2*math.log2(n)))
    for bits in range(1 << n):
        w = ''.join('ab'[(bits >> j) & 1] for j in range(n))
        tested += 1
        if dk(w, k) > n/2 and not is_prim(w): bad += 1
print(f"[3] soundness  words tested={tested}  (D_k>n/2 and non-primitive) = {bad}")

# ---- Check 4: the agent's census claim: {D_k > n/2} == Q exactly up to n<=19, strict at n=20.
for n in range(2, 21):
    k = max(1, math.ceil(2*math.log2(n)))
    missing = 0; q = 0
    for bits in range(1 << n):
        w = ''.join('ab'[(bits >> j) & 1] for j in range(n))
        p = is_prim(w)
        if p:
            q += 1
            if dk(w, k) <= n/2: missing += 1
    print(f"[4] n={n:2d} k={k:2d}  |Q_n|={q:7d}  primitive words with D_k<=n/2: {missing}")
