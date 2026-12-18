#!/usr/bin/env python3
"""r9_residue -- separate the two hypotheses that r8's Lemma R bundled together.

r8's Lemma R required a COMMON SITE sigma = (A,a,b,c,d): same nonterminal, same four
positions, hence same source length.  Lemma R* needs only the same nonterminal.  So
there are three nested closures of T inside a grammar G:

  (tuple)  all three sources are the same word-length n AND the same position tuple   [r8]
  (same-n) all three sources are the same word-length n, positions free               [new]
  (cross)  sources may have different lengths                                         [new]

This script reports, per grammar and per n, the shortest non-primitive word in the
(same-n) closure, and then the shortest in the (cross) closure over lengths <= NMAX,
printing the multiset of source lengths actually used.

usage:  r9_residue_pern.py [NMAX] [ZMAX] [grammar ...]
"""
import sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit('/', 1)[0])
import r8_bar4_grammars as G8
from r9_residue_cross import nodes_and_desc

primitive = G8.primitive
Tset = G8.Tset

GR = dict(G8.GRAMMARS)
GR['PFX3'] = lambda: G8.g_pfx(3)
GR['PFX4'] = lambda: G8.g_pfx(4)


def harvest_by_n(name, NMAX):
    """ {n: (CTX, CORE, LOOP)} with sources restricted to length n."""
    rules, start = GR[name]()
    out = {}
    for n in range(4, NMAX + 1, 2):
        CTX, CORE, LOOP = defaultdict(set), defaultdict(set), defaultdict(set)
        cov = 0
        for w in Tset(n):
            usable, memo = nodes_and_desc(rules, start, w)
            if usable is None:
                continue
            cov += 1
            by_nt = defaultdict(list)
            for (A, i, j) in usable:
                by_nt[A].append((i, j))
                CTX[A].add((w[:i], w[j:]))
                CORE[A].add(w[i:j])
            for A, lst in by_nt.items():
                for (i, j) in lst:
                    d = memo[(A, i, j)]
                    for (ii, jj) in lst:
                        if (ii, jj) != (i, j) and (A, ii, jj) in d and (i, ii) != (jj, j):
                            LOOP[A].add((w[i:ii], w[jj:j]))
        if cov:
            out[n] = (CTX, CORE, LOOP, cov)
    return out


def shortest(CTX, CORE, LOOP, ZMAX, MS=(0, 1, 2, 3, 4)):
    best = None
    for A in CTX:
        ctxs = sorted(CTX[A], key=lambda t: len(t[0]) + len(t[1]))
        cores = sorted(CORE[A], key=len)
        loops = sorted(LOOP.get(A, ()), key=lambda t: len(t[0]) + len(t[1]))
        for (al, ep) in ctxs:
            if len(al) + len(ep) > ZMAX:
                break
            for (ga) in cores:
                if len(al) + len(ep) + len(ga) > ZMAX:
                    break
                Z = al + ga + ep
                if Z and not primitive(Z) and (best is None or len(Z) < len(best[0])):
                    best = (Z, A, (al, ep), None, ga, 0)
            for (be, de) in loops:
                if len(al) + len(ep) + len(be) + len(de) > ZMAX:
                    break
                for ga in cores:
                    for m in MS:
                        if m == 0:
                            continue
                        if len(al) + len(ep) + m * (len(be) + len(de)) + len(ga) > ZMAX:
                            break
                        Z = al + be * m + ga + de * m + ep
                        if Z and not primitive(Z) and (best is None or len(Z) < len(best[0])):
                            best = (Z, A, (al, ep), (be, de), ga, m)
    return best


if __name__ == '__main__':
    NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    ZMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    WHICH = sys.argv[3:] or ['LEN', 'PFX1', 'PFX2', 'PFX3', 'PFX4']
    for name in WHICH:
        per = harvest_by_n(name, NMAX)
        print('\n=== %s  (same-n closure, |Z| <= %d) ===' % (name, ZMAX))
        merged = (defaultdict(set), defaultdict(set), defaultdict(set))
        src = {}
        for n, (C, K, L, cov) in sorted(per.items()):
            b = shortest(C, K, L, ZMAX)
            print(' n=%2d  |T_n|=%4d covered=%4d  shortest non-prim same-n graft: %s'
                  % (n, len(Tset(n)), cov,
                     'NONE' if b is None else '%s (A=%s, m=%d)' % (b[0], b[1], b[5])))
            for A in C:
                merged[0][A] |= {(a, e, n) for (a, e) in C[A]}
            for A in K:
                merged[1][A] |= {(g, n) for g in K[A]}
            for A in L:
                merged[2][A] |= {(b1, d1, n) for (b1, d1) in L[A]}
            sys.stdout.flush()
