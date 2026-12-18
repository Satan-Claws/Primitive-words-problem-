#!/usr/bin/env python3
"""r9_bignocf: is BIG = {w : some canonical piece is longer than |w|/2} context-free?

INDEPENDENT re-implementation of the canonical cut set (naive O(n^2), no deque),
cross-checked against scripts/r8_density_pieces.py by `crosscheck`.

Cut rule (shift-invariant, as STOP_REPORT 6 insists):
  Delta > 0 : t is a cut  iff  S_s > S_t for every s in (t, t+n]   (bi-infinite walk,
              S_{t+n} = S_t + Delta)
  Delta = 0 : t is a cut  iff  S_t = min_u S_u        (cyclic minima)
  Delta < 0 : cuts of swap(w)

a = 1 = +1 step, b = 0 = -1 step.

Commands
  crosscheck N S   random cross-check of cuts/BIG against r8_density_pieces (N = max len)
  slice3 M J K     table of BIG on  b^m a^j (baa)^k
  slice3r M J K    table of BIG on  (baa)^k b^m a^j
  gen EXPR ...     evaluate BIG on explicit words
"""
import sys
import random


def to_word(s):
    return tuple(1 if c == 'a' else 0 for c in s)


def show(w):
    return ''.join('a' if c else 'b' for c in w)


def cuts(w):
    """Canonical cut positions (sorted list of residues mod n)."""
    n = len(w)
    st = [1 if c else -1 for c in w]
    D = sum(st)
    if D < 0:
        st = [-s for s in st]
        D = -D
    # prefix sums S[0..2n]
    S = [0] * (2 * n + 1)
    for t in range(2 * n):
        S[t + 1] = S[t] + st[t % n]
    if D == 0:
        m = min(S[:n])
        return [t for t in range(n) if S[t] == m]
    out = []
    for t in range(n):
        if all(S[s] > S[t] for s in range(t + 1, t + n + 1)):
            out.append(t)
    return out


def pieces(w):
    """Cyclic list of pieces as strings, starting at the first cut."""
    n = len(w)
    c = cuts(w)
    if len(c) == 1:
        return [show(w[c[0]:] + w[:c[0]])]
    out = []
    for i in range(len(c)):
        s, e = c[i], c[(i + 1) % len(c)]
        ln = (e - s) % n
        out.append(show(tuple(w[(s + d) % n] for d in range(ln))))
    return out


def plens(w):
    return [len(p) for p in pieces(w)]


def BIG(w):
    return 2 * max(plens(w)) > len(w)


def ULP(w):
    L = plens(w)
    return L.count(max(L)) == 1


# ---------------------------------------------------------------- crosscheck
def cmd_crosscheck(N, S):
    sys.path.insert(0, sys.path[0])
    import importlib.util
    import os
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r8_density_pieces.py')
    spec = importlib.util.spec_from_file_location('r8dp', p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    bad = 0
    random.seed(12345)
    for _ in range(S):
        n = random.randint(1, N)
        w = tuple(random.randint(0, 1) for _ in range(n))
        if sorted(plens(w)) != sorted(m.piece_lengths(w)) or BIG(w) != m.BIG(w) or ULP(w) != m.ULP(w):
            bad += 1
            if bad < 5:
                print('MISMATCH', show(w), plens(w), m.piece_lengths(w))
    # exhaustive small
    from itertools import product
    for n in range(1, min(N, 14) + 1):
        for w in product((0, 1), repeat=n):
            if sorted(plens(w)) != sorted(m.piece_lengths(w)):
                bad += 1
                if bad < 10:
                    print('EXH MISMATCH', show(w), plens(w), m.piece_lengths(w))
    print('crosscheck done, mismatches =', bad)


# ---------------------------------------------------------------- slices
def cmd_slice3(M, J, K, rev=False):
    print('word = ' + ('(baa)^k b^m a^j' if rev else 'b^m a^j (baa)^k'))
    print('m  j  k  n  Delta  BIG  maxpiece  #pieces')
    for m in range(0, M + 1):
        for j in range(0, J + 1):
            for k in range(0, K + 1):
                s = ('baa' * k + 'b' * m + 'a' * j) if rev else ('b' * m + 'a' * j + 'baa' * k)
                if not s:
                    continue
                w = to_word(s)
                L = plens(w)
                D = 2 * sum(w) - len(w)
                print('%2d %2d %2d %3d %4d  %d  %3d %3d' % (m, j, k, len(w), D, BIG(w), max(L), len(L)))


if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'crosscheck':
        cmd_crosscheck(int(sys.argv[2]), int(sys.argv[3]))
    elif c == 'slice3':
        cmd_slice3(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
    elif c == 'slice3r':
        cmd_slice3(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), rev=True)
    elif c == 'gen':
        for s in sys.argv[2:]:
            w = to_word(s)
            print(s, 'Delta=%d' % (2 * sum(w) - len(w)), 'pieces=', pieces(w), 'BIG=', BIG(w))
