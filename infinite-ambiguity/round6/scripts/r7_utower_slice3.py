import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r7_utower_tower import member, primitive, gapword, Phi, delta

M = int(sys.argv[1]) if len(sys.argv) > 1 else 24

# verify the claimed level-1 rule on R_3: gaps (i,j,k) all >=2  ->  (i-2,j-2,k-2)
bad = 0
for i in range(0, M):
    for j in range(0, M):
        for k in range(0, M):
            w = gapword((i, j, k))
            v = Phi(w)
            if min(i, j, k) >= 2:
                from r7_utower_tower import minrot
                exp = gapword((i - 2, j - 2, k - 2))
                if minrot(v) != minrot(exp):
                    bad += 1
                    if bad < 6:
                        print('RULE FAIL', (i, j, k), v, exp)
print('level-1 subtract-(2,2,2) rule violations (min>=2):', bad)

# membership table
miss = []
for i in range(0, M):
    for j in range(0, M):
        for k in range(0, M):
            w = gapword((i, j, k))
            p = primitive(w)
            m = member(w)
            if p and not m:
                miss.append((i, j, k))
            if m and not p:
                print('UNSOUND', (i, j, k))
print('primitive-but-missed triples with entries <', M, ':', len(miss))
for t in sorted(miss)[:60]:
    print('   ', t, ' min=', min(t), ' sorted-diffs=', tuple(x - min(t) for x in t))
