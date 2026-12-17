"""Search inside R_K = (a^*b)^K for a word of the tower that every
Bar-Hillel pump destroys.

Pump directions available to an adversary with pumping length p on a word
whose blocks all have > p a's: v and y lie in vxy, |vxy| <= p, so they touch
at most two blocks, and those blocks are linearly adjacent.  If v or y
contains a b the pumped word leaves R_K, so that case is automatically fatal.
Hence the surviving directions are  d = c1*e_t + c2*e_{t+1}  with
c1 + c2 <= p, c1 + c2 >= 1, 1 <= t <= K (c2 = 0 for t = K).
Pumped family: g + (k-1)*d for k >= 0.
"""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r7_utower_gapdec import good as _good

def reduce_g(g):
    m = min(g)
    t = m // 2
    return tuple(x - 2 * t for x in g)

_cache = {}
def good(g):
    if any(x < 0 for x in g): return None
    r = reduce_g(g)
    if r not in _cache:
        _cache[r] = _good(r)
    return _cache[r]

def directions(K, p):
    ds = []
    for t in range(K):
        for c1 in range(0, p + 1):
            for c2 in range(0, p + 1 - c1):
                if c1 + c2 == 0: continue
                if c2 > 0 and t == K - 1: continue     # no block to the right
                d = [0] * K
                d[t] += c1
                if c2: d[t + 1] += c2
                ds.append(tuple(d))
    return sorted(set(ds))

def all_pumps_fatal(g, ds, kmax):
    for d in ds:
        ok = False
        for k in range(0, kmax):
            h = tuple(x + (k - 1) * y for x, y in zip(g, d))
            if any(x < 0 for x in h): continue
            if good(h) is False:
                ok = True; break
        if not ok:
            return d          # this direction survives
    return None

if __name__ == '__main__':
    K = int(sys.argv[1]); p = int(sys.argv[2]); B = int(sys.argv[3])
    kmax = int(sys.argv[4]) if len(sys.argv) > 4 else 120
    ds = directions(K, p)
    print(f'K={K} p={p} box<= {B}  #directions={len(ds)}  kmax={kmax}')
    found = []
    for g in itertools.product(range(p + 1, B + 1), repeat=K):
        if not good(g): continue
        if all_pumps_fatal(g, ds, kmax) is None:
            found.append(g)
            if len(found) <= 20:
                print('  ALL PUMPS FATAL:', g)
    print('total witnesses:', len(found))
