"""r9_bigpda_slice4.py -- the exact closed form of BIG on a*b*a*b*, and the
stratification analysis of its exponent set.  Uses r9_bigpda_core for the
brute-force side only.

  form M      check the closed form of Theorem S4 against brute force, i,j,k,l <= M
  dirs M      all primitive <=2-nonzero g in [0..3]^4 that are directions of E
"""
import sys
from itertools import product
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from r9_bigpda_core import BIG, word4


def pred_pos(i, j, k, l):
    """predicted BIG for Delta > 0."""
    n = i + j + k + l
    D = i - j + k - l
    A = (2 * D - 2 < n) and (k <= l or i <= j)
    B = (i > j) and (k > l) and (4 * max(j, l) + 2 > n)
    return A or B


def pred(i, j, k, l):
    n = i + j + k + l
    if n == 0:
        return False
    D = i - j + k - l
    if D > 0:
        return pred_pos(i, j, k, l)
    if D < 0:
        # swap(a^i b^j a^k b^l) = b^i a^j b^k a^l ~ rotation of a^j b^k a^l b^i
        return pred_pos(j, k, l, i)
    return (i != j) or (i != k)


def cmd_form(M):
    bad = []
    cnt = 0
    for i, j, k, l in product(range(M + 1), repeat=4):
        if i + j + k + l == 0:
            continue
        b = BIG(word4(i, j, k, l))
        if b:
            cnt += 1
        if b != pred(i, j, k, l):
            bad.append((i, j, k, l))
    print('form M=%d : |E|=%d  mismatches=%d  %s' % (M, cnt, len(bad), bad[:4]))


def gens(G=3):
    out = []
    for g in product(range(G + 1), repeat=4):
        s = [c for c in g if c]
        if len(s) == 0 or len(s) > 2:
            continue
        from math import gcd
        d = 0
        for c in g:
            d = gcd(d, c)
        if d != 1:
            continue
        out.append(g)
    return out


TS = list(range(0, 61)) + [100, 300, 1000, 10 ** 4, 10 ** 5, 10 ** 6, 10 ** 9]


def ray_ok(x, g):
    """x + t g in E for every t in TS (the predicate is piecewise linear in t,
    so this is a faithful test of 'for all t >= 0')."""
    for t in TS:
        y = tuple(x[c] + t * g[c] for c in range(4))
        if not pred(*y):
            return False
    return True


def cmd_dirs(M, G=3):
    """g is a *direction* of E if some x in E has x + t g in E for every t >= 0."""
    res = []
    for g in gens(G):
        wit = None
        for x in product(range(M + 1), repeat=4):
            if sum(x) and pred(*x) and ray_ok(x, g):
                wit = x
                break
        if wit:
            res.append((g, wit))
    sup = sorted(set(tuple(c for c in range(4) if g[c]) for g, _ in res))
    print('dirs M=%d : %d directions, supports %s' % (M, len(res), sup))
    print('   list: %s' % (sorted(g for g, _ in res),))
    return [g for g, _ in res]


if __name__ == '__main__':
    c = sys.argv[1]
    M = int(sys.argv[2])
    if c == 'form':
        cmd_form(M)
    elif c == 'dirs':
        cmd_dirs(M)
