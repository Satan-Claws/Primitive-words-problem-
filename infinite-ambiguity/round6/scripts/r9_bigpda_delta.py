"""r9_bigpda_delta.py -- Lemma D (2|Delta| <= n+1 on BIG) and the 5-block search
for an interleaving generator pair on a*b*a*b*a*.

  dcap N        exhaustive n <= N: does w in BIG imply 2|Delta(w)| <= n+1 ?
  five S B      search bases u in [0..B]^5 and generators g on {1,4}, h on {2,5}
                for a 2-dimensional grid u + s g + t h inside BIG, s,t <= S.
"""
import sys
from itertools import product
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from r9_bigpda_core import BIG, pref, words

RAT = [(1, 1), (1, 2), (2, 1), (1, 3), (3, 1), (2, 3), (3, 2)]   # |x-y| <= (x+y)/2


def cmd_dcap(N):
    bad = []
    for n in range(1, N + 1):
        for w in words(n):
            if BIG(w) and 2 * abs(pref(w)[n]) > n + 1:
                bad.append(w)
    print('dcap n<=%d : %d violations of 2|Delta| <= n+1 on BIG %s' % (N, len(bad), bad[:3]))


def w5(x):
    return 'a' * x[0] + 'b' * x[1] + 'a' * x[2] + 'b' * x[3] + 'a' * x[4]


def cmd_five(S, B):
    G = [(p, 0, 0, q, 0) for p, q in RAT]        # support {1,4}
    H = [(0, p, 0, 0, q) for p, q in RAT]        # support {2,5}
    hits = []
    nray = 0
    for u in product(range(B + 1), repeat=5):
        if sum(u) == 0 or not BIG(w5(u)):
            continue
        gok = [g for g in G if all(BIG(w5(tuple(u[c] + s * g[c] for c in range(5))))
                                   for s in range(1, S + 1))]
        if not gok:
            continue
        hok = [h for h in H if all(BIG(w5(tuple(u[c] + t * h[c] for c in range(5))))
                                   for t in range(1, S + 1))]
        if not hok:
            continue
        nray += 1
        for g in gok:
            for h in hok:
                if all(BIG(w5(tuple(u[c] + s * g[c] + t * h[c] for c in range(5))))
                       for s in range(1, S + 1) for t in range(1, S + 1)):
                    hits.append((u, g, h))
    print('five S=%d B=%d : %d bases with both 1-d rays, %d full grids %s'
          % (S, B, nray, len(hits), hits[:3]))


if __name__ == '__main__':
    if sys.argv[1] == 'dcap':
        cmd_dcap(int(sys.argv[2]))
    else:
        cmd_five(int(sys.argv[2]), int(sys.argv[3]))
