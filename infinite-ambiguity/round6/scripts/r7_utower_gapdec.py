"""Gap-level decoder for the slice R_K = (a^* b)^K.

A necklace with K b's is the cyclic gap vector g = (i_1,...,i_K):
word = a^{i_1} b a^{i_2} b ... a^{i_K} b.   Delta = sum(g) - K.

Proved rule (Lemma S in the report): if Delta > 0, all b's are matched; with
used_j = number of a's of block j consumed matching pending b's and
m_j = i_j - used_j, the T-type word is the cyclic gap word with gaps
(m_j - 1) over the j with m_j >= 1.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r7_utower_tower import member, gapword, minrot, primitive

def gap_phi(g):
    """type word as a gap vector, for Delta(g) > 0."""
    K = len(g)
    assert sum(g) - K > 0
    # cyclic stack simulation: find the steady-state pending count
    s = 0
    for _ in range(3):                 # 3 passes converge (monotone, Delta>0)
        for j in range(K):
            u = min(s, g[j]); s = s - u + 1
    out = []
    for j in range(K):
        u = min(s, g[j]); s = s - u + 1
        m = g[j] - u
        if m >= 1:
            out.append(m - 1)
    return tuple(out)

def canon(g):
    K = len(g)
    return min(tuple(g[i:] + g[:i]) for i in range(K))

_memo = {}
def good(g):
    """membership of gapword(g) in the mixed tower, g a cyclic gap vector."""
    g = canon(g)
    if g in _memo: return _memo[g]
    K = len(g); n = sum(g) + K
    if n == 1: return True
    if K == 0: return False                      # a^n, n>=2
    if all(x == 0 for x in g):                   # b^K
        r = (K == 1)
        _memo[g] = r; return r
    d = sum(g) - K
    if d > 0:
        r = good(gap_phi(g))
    else:
        # small / balanced / negative-Delta: fall back to the word decoder
        r = member(gapword(g))
    _memo[g] = r
    return r

if __name__ == '__main__':
    import itertools
    # cross-check gap decoder against the word decoder
    bad = 0; tot = 0
    for K in range(1, 5):
        for g in itertools.product(range(0, 9 if K < 4 else 7), repeat=K):
            tot += 1
            if good(g) != member(gapword(g)):
                bad += 1
                if bad < 6: print('MISMATCH', g, good(g), member(gapword(g)))
    print('cross-check gap vs word decoder:', tot, 'cases,', bad, 'mismatches')
