import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r7_utower_tower import member, primitive, gapword, Phi, minrot

K = int(sys.argv[1]); M = int(sys.argv[2])

# (1) check the subtract-2 rule for K blocks, all gaps >= 2
bad = 0
for g in itertools.product(range(2, M), repeat=K):
    if minrot(Phi(gapword(g))) != minrot(gapword(tuple(x - 2 for x in g))):
        bad += 1
        if bad < 4: print('RULE FAIL', g)
print(f'K={K}: subtract-2 rule violations (all gaps in [2,{M-1}]):', bad)

# (2) membership, reduced to canonical cyclic form
def cyc_canon(g):
    K = len(g)
    return min(tuple(g[i:] + g[:i]) for i in range(K))

seen = {}
for g in itertools.product(range(0, M), repeat=K):
    c = cyc_canon(g)
    if c in seen: continue
    w = gapword(g)
    seen[c] = (primitive(w), member(w))

miss = sorted(c for c, (p, m) in seen.items() if p and not m)
uns  = [c for c, (p, m) in seen.items() if m and not p]
print('necklaces:', len(seen), ' misses:', len(miss), ' unsound:', len(uns))

def reduced(g):
    m = min(g); K = len(g)
    best = None
    for i in range(K):
        if g[i] == m:
            r = tuple(g[(i + j) % K] - m for j in range(K))
            if best is None or r < best: best = r
    return m, best

print('\nmiss classified by (min mod 2, reduced differences):')
from collections import defaultdict
cls = defaultdict(list)
for c in miss:
    m, r = reduced(c)
    cls[(m % 2, r)].append(m)
for key in sorted(cls, key=lambda k: (k[0], k[1])):
    ms = sorted(cls[key])
    print(f'  minpar={key[0]} diffs={key[1]}   mins={ms[:8]}{"..." if len(ms)>8 else ""}')
