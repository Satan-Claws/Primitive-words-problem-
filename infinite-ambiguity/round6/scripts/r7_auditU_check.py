#!/usr/bin/env python3
"""Independent audit of operator U (round6/reports/balanced.md 1).
Nothing here is copied from balanced_exc.py / balanced_cov2.c."""
import sys, itertools, random
from math import comb, gcd

# ---------- basic ----------
def delta(w):            # +1 for 'a', -1 for 'b'
    return sum(1 if c == 'a' else -1 for c in w)

def prefix(w):
    s, out = 0, [0]
    for c in w:
        s += 1 if c == 'a' else -1
        out.append(s)
    return out

def primitive(w):
    n = len(w)
    for d in range(1, n):
        if n % d == 0 and w == w[:d] * (n // d):
            return False
    return True

# ---------- U: cut at the cyclic minima ----------
def min_positions(w):
    """positions i in [0,n) at which the cyclic walk attains its minimum.
    Only meaningful for delta(w)=0."""
    S = prefix(w)[:-1]           # S_0 .. S_{n-1}
    m = min(S)
    return [i for i, v in enumerate(S) if v == m]

def excursions_from(w, i):
    """factor rot_i(w) into excursions; return the list of semilengths."""
    n = len(w)
    r = w[i:] + w[:i]
    out, lev, ln = [], 0, 0
    for c in r:
        lev += 1 if c == 'a' else -1
        ln += 1
        if lev == 0:
            out.append(ln // 2)
            ln = 0
        if lev < 0:
            return None          # not a Dyck word
    if ln != 0:
        return None
    return out

def captype(sizes, C):
    return tuple(min(s, C) for s in sizes)

def rotations(t):
    return {t[i:] + t[:i] for i in range(len(t))}

# ---------- 1. cut set well defined, factorisation start independent ----------
def check_decodability(maxlen=20):
    bad = []
    for n in range(2, maxlen + 1, 2):
        for bits in itertools.product('ab', repeat=n):
            w = ''.join(bits)
            if delta(w) != 0:
                continue
            P = min_positions(w)
            if not P:
                bad.append(('empty cut set', w)); continue
            facs = []
            for i in P:
                e = excursions_from(w, i)
                if e is None:
                    bad.append(('min rotation not Dyck', w, i)); break
                if len(e) != len(P):
                    bad.append(('r != #minima', w, i, e, P)); break
                facs.append(tuple(e))
            else:
                # all factorisations must be rotations of one another
                if any(f not in rotations(facs[0]) for f in facs):
                    bad.append(('factorisation depends on start', w, facs))
                # and the cut points must be exactly the minima
                for i in P:
                    cuts, lev = set(), 0
                    for j, c in enumerate(w[i:] + w[:i]):
                        lev += 1 if c == 'a' else -1
                        if lev == 0:
                            cuts.add((i + j + 1) % n)
                    if cuts != set(P):
                        bad.append(('cuts != minima', w, i, cuts, P))
    return bad

# ---------- 2. soundness: exhaustive over non-primitive words ----------
def nonprimitive_words(n):
    for d in range(1, n):
        if n % d:
            continue
        for bits in itertools.product('ab', repeat=d):
            x = ''.join(bits)
            if primitive(x):
                yield x * (n // d)

def check_soundness(maxlen=60, caps=(2, 3, 4, 8, 10**9)):
    """A non-primitive balanced word must never get a primitive capped type word."""
    bad = []
    stats = {'tested': 0, 'balanced': 0}
    for n in range(2, maxlen + 1, 2):
        for w in nonprimitive_words(n):
            stats['tested'] += 1
            if delta(w) != 0:
                continue
            stats['balanced'] += 1
            P = min_positions(w)
            for i in P:                       # every min rotation
                e = excursions_from(w, i)
                if e is None:
                    bad.append(('decode fail', w)); continue
                for C in caps:
                    t = captype(e, C)
                    if primitive(t):
                        bad.append(('UNSOUND', w, C, t))
    return bad, stats

# ---------- 3. count formula ----------
def check_count(maxm=10):
    rows = []
    for m in range(1, maxm + 1):
        n = 2 * m
        cnt = {}
        for bits in itertools.product('ab', repeat=n):
            w = ''.join(bits)
            if delta(w) != 0:
                continue
            r = len(min_positions(w))
            cnt[r] = cnt.get(r, 0) + 1
        for r in range(1, m + 1):
            pred = (n * comb(n - r, m)) // (n - r) if n - r else None
            assert n * comb(n - r, m) % (n - r) == 0
            rows.append((m, r, cnt.get(r, 0), pred, cnt.get(r, 0) == pred))
        assert sum(cnt.values()) == comb(n, m)
        assert max(cnt) <= m
    return rows

# ---------- 4. T_C on the n=30 residue ----------
def pieces_sizes(w):
    """walk.md first-passage pieces of the canonical rotation; returns list of
    piece lengths (odd) or None. Swap a/b first if delta<0."""
    D = delta(w)
    if D == 0:
        return None
    if D < 0:
        w = ''.join('b' if c == 'a' else 'a' for c in w)
        D = -D
    n = len(w)
    S = prefix(w)[:-1]
    # canonical rotation: start just after a position of the maximum
    mx = max(S)
    ts = S.index(mx)              # a position attaining the max
    r = w[ts:] + w[:ts]
    out, lev, ln, best = [], 0, 0, 0
    for c in r:
        lev += 1 if c == 'a' else -1
        ln += 1
        if lev > best:
            best = lev
            out.append(ln)
            ln = 0
    assert len(out) == D, (w, out, D)
    return out

def TC_accept(w, C):
    p = pieces_sizes(w)
    if p is None:
        return None
    t = tuple(min((L + 1) // 2, C) for L in p)
    return primitive(t)

if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if what in ('all', 'dec'):
        b = check_decodability(18)
        print('decodability n<=18:', 'OK' if not b else b[:5])
    if what in ('all', 'sound'):
        b, st = check_soundness(40)
        print('soundness (all non-primitive words, n<=60):', st,
              'OK' if not b else b[:5])
    if what in ('all', 'count'):
        rows = check_count(9)
        bad = [r for r in rows if not r[4]]
        print('count formula m<=9:', 'OK (%d rows)' % len(rows) if not bad else bad[:5])
    if what in ('all', 'miss30'):
        ws = [l.strip() for l in open(sys.argv[2] if len(sys.argv) > 2
                                      else 'balanced_miss_30.txt') if l.strip()]
        print('n=30 residue: %d words, lengths %s, all primitive: %s'
              % (len(ws), sorted({len(w) for w in ws}), all(map(primitive, ws))))
        from collections import Counter
        print('  Delta histogram:', dict(Counter(delta(w) for w in ws)))
        print('  balanced among them:', sum(1 for w in ws if delta(w) == 0))
        for C in (2, 3, 4, 6, 8):
            print('  T_%d closes: %d/%d' % (C, sum(1 for w in ws if TC_accept(w, C)), len(ws)))
        # level-1 binary type words
        from collections import Counter as Ct
        tw = Ct(''.join('a' if L == 1 else 'b' for L in pieces_sizes(w)) for w in ws)
        print('  binary level-1 type words:', dict(tw))
        print('  piece size multisets (first 5):',
              [sorted(pieces_sizes(w)) for w in ws[:5]])
