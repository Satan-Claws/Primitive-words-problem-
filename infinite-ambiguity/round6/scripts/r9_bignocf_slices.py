#!/usr/bin/env python3
"""r9_bignocf: exact identities for bounded slices of BIG, and the shielding obstruction.

Uses r9_bignocf_core.cuts (forward rule, as the round-9 brief prescribes:
t is a cut iff S_s > S_t for all s in (t, t+n]).  `--bwd` switches to the
backward/first-passage rule actually implemented in r8_density_pieces.py
(t is a cut iff S_t > S_s for all s in [t-n, t)); for Delta != 0 the two are
exact reversals of each other (checked in `rev`).

Commands
  rev N              for Delta != 0, plens_fwd(w) = plens_bwd(reverse w), exhaustive n <= N
  id3 M              BIG on a^i b^j a^k  ==  (i+k <= 3j+1  and  j <= 3(i+k)+1)   for i,j,k <= M
  id3f M             BIG on a^i b^j (aab)^k : three-region identity, i,j,k <= M
  strat M            the shielding: the stratified linear set v0 + N(3,1,0) + N(0,1,1)
                     lies inside the (aab)-slice exponent set, with unbounded i and k
  pump M             margin 2*maxpiece - n is invariant under (a^3 into block 1, b into block 2)
"""
import sys
import os
import importlib.util

_d = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('r9core', os.path.join(_d, 'r9_bignocf_core.py'))
core = importlib.util.module_from_spec(spec)
spec.loader.exec_module(core)

BWD = '--bwd' in sys.argv
if BWD:
    spec8 = importlib.util.spec_from_file_location('r8dp', os.path.join(_d, 'r8_density_pieces.py'))
    r8 = importlib.util.module_from_spec(spec8)
    spec8.loader.exec_module(r8)

    def plens(w):
        return r8.piece_lengths(w)
else:
    plens = core.plens


def BIGs(s):
    w = core.to_word(s)
    return 2 * max(plens(w)) > len(w)


def cmd_rev(N):
    from itertools import product
    bad = tot = 0
    for n in range(1, N + 1):
        for w in product((0, 1), repeat=n):
            if 2 * sum(w) - n == 0:
                continue
            tot += 1
            if sorted(core.plens(w)) != sorted(r8.piece_lengths(tuple(reversed(w)))):
                bad += 1
    print('Delta != 0 words n <= %d: %d, reversal violations %d' % (N, tot, bad))


def cmd_id3(M):
    bad = 0
    for i in range(M + 1):
        for j in range(M + 1):
            for k in range(M + 1):
                if i + j + k == 0:
                    continue
                s = 'a' * i + 'b' * j + 'a' * k
                pred = (i + k <= 3 * j + 1) and (j <= 3 * (i + k) + 1)
                if BIGs(s) != pred:
                    bad += 1
                    if bad < 10:
                        print('  MISMATCH i=%d j=%d k=%d  BIG=%s pred=%s pieces=%s'
                              % (i, j, k, BIGs(s), pred, sorted(plens(core.to_word(s)), reverse=True)[:3]))
    print('a^i b^j a^k, i,j,k <= %d : mismatches with (i+k<=3j+1 and j<=3(i+k)+1) = %d' % (M, bad))


def cmd_id3f(M):
    """a^i b^j (aab)^k.  Claimed:
         i > j >= 1 : BIG <=> i + 3k <= 3j+1
         i < j, k > j-i (Delta>0) : BIG <=> 5i + 3k <= 7j+5
         k = j-i, i<j (Delta=0, unique cyclic min) : BIG always
    """
    bad = [0, 0, 0]
    for i in range(M + 1):
        for j in range(1, M + 1):
            for k in range(M + 1):
                s = 'a' * i + 'b' * j + 'aab' * k
                if not s:
                    continue
                b = BIGs(s)
                if i > j:
                    if b != (i + 3 * k <= 3 * j + 1):
                        bad[0] += 1
                elif i < j and k > j - i:
                    if b != (5 * i + 3 * k <= 7 * j + 5):
                        bad[1] += 1
                elif i < j and k == j - i:
                    if not b:
                        bad[2] += 1
    print('a^i b^j (aab)^k, i,j,k <= %d : mismatches  [i>j]=%d  [i<j,Delta>0]=%d  [Delta=0]=%d'
          % (M, bad[0], bad[1], bad[2]))


def cmd_strat(M):
    """v0 + N(3,1,0) + N(0,1,1) inside E for the (aab)-slice: unbounded i AND unbounded k,
    all generators with <= 2 nonzero coordinates (hence stratified: 3 blocks admit no
    interleaving).  v0 = (0,1,0) -> word b (i.e. a^0 b^1 (aab)^0)."""
    v0 = (0, 1, 0)
    bad = 0
    pts = 0
    for x in range(M + 1):
        for y in range(M + 1):
            i, j, k = v0[0] + 3 * x, v0[1] + x + y, v0[2] + y
            s = 'a' * i + 'b' * j + 'aab' * k
            pts += 1
            if not BIGs(s):
                bad += 1
                if bad < 6:
                    print('  OUTSIDE at x=%d y=%d -> (i,j,k)=(%d,%d,%d)' % (x, y, i, j, k))
    print('stratified set (0,1,0)+N(3,1,0)+N(0,1,1): %d points tested, %d outside BIG' % (pts, bad))
    print('  it contains (3,3,2)-direction points, e.g. x=s,y=2s -> (3s, 3s+1, 2s)')


def cmd_pump(M):
    """margin(w) = 2*max piece - |w|.  Surgery: i -> i+3, j -> j+1 on a^i b^j (aab)^k
    (and i -> i+3, j -> j+1 on a^i b^j a^k).  Claim: margin unchanged whenever i > j."""
    bad = 0
    tot = 0
    for fam in ('aab', 'a'):
        for i in range(1, M + 1):
            for j in range(1, M + 1):
                for k in range(M + 1):
                    if i <= j:
                        continue
                    s0 = 'a' * i + 'b' * j + (fam * k if fam == 'aab' else 'a' * k)
                    s1 = 'a' * (i + 3) + 'b' * (j + 1) + (fam * k if fam == 'aab' else 'a' * k)
                    w0, w1 = core.to_word(s0), core.to_word(s1)
                    m0 = 2 * max(plens(w0)) - len(w0)
                    m1 = 2 * max(plens(w1)) - len(w1)
                    tot += 1
                    if m0 != m1:
                        bad += 1
                        if bad < 6:
                            print('  margin changed fam=%s i=%d j=%d k=%d : %d -> %d' % (fam, i, j, k, m0, m1))
    print('margin-invariance of (a^3, b) surgery on i>j: %d cases, %d failures' % (tot, bad))


if __name__ == '__main__':
    c = sys.argv[1]
    a = [x for x in sys.argv[2:] if not x.startswith('--')]
    {'rev': cmd_rev, 'id3': cmd_id3, 'id3f': cmd_id3f, 'strat': cmd_strat, 'pump': cmd_pump}[c](int(a[0]))
