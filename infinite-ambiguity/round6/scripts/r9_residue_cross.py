#!/usr/bin/env python3
"""r9_residue -- CROSS-LENGTH grafting (Lemma R*, the surviving variant of r8_bar4).

Lemma R (r8_bar4.md Sec.1) was stated for a COMMON site sigma = (A,a,b,c,d): the same
nonterminal AND the same four cut positions in every source word, hence the same length.
Its proof, however, only concatenates three derivations

      S  =>*  alpha A eps          (context source  w_c)
      A  =>*  beta  A delta        (loop source     w_u, once per factor)
      A  =>*  gamma               (core source     w_v)

so only the LABEL A has to agree.  The positions -- and therefore the lengths of the
source words -- are free.  That is Lemma R* below.  This script measures the closure it
generates for the grammars of r8_bar4.md Sec.4 (reused via import, not rebuilt).

For each grammar G with T subset L(G) and each T-word w of length n <= NMAX we collect
every node (A,i,j) that occurs in SOME parse tree of w, and record

   CTX[A]  = { (w[0:i], w[j:n], n) }                     contexts
   CORE[A] = { (w[i:j],          n) }                     cores
   LOOP[A] = { (w[i:i'], w[j':j], n) }  for (A,i',j') a strict descendant of (A,i,j)

and then search for a NON-PRIMITIVE

   Z = alpha . beta^m . gamma . delta^m . eps ,   m >= 0

reporting separately (a) the shortest witness with all sources from the SAME length
(this already generalises r8's same-tuple scan: positions may differ), and (b) the
shortest witness using sources of DIFFERENT lengths.

usage:  r9_residue_cross.py [NMAX] [ZMAX]
"""
import sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit('/', 1)[0])
import r8_bar4_grammars as G8                       # grammars + CYK, reused

primitive = G8.primitive
Tset = G8.Tset


def nodes_and_desc(rules, start, w):
    """Return (usable, desc) where usable is the set of (A,i,j) occurring in some
    parse tree of w, and desc[(A,i,j)] is the set of nodes below it in some tree."""
    n = len(w)
    nts = list(rules)
    binr = [(A, B, C) for A in nts for (B, C) in rules[A][0]]
    P = [[set() for _ in range(n + 1)] for _ in range(n + 1)]
    for i in range(n):
        for A in nts:
            if w[i] in rules[A][1]:
                P[i][i + 1].add(A)
    for ln in range(2, n + 1):
        for i in range(0, n - ln + 1):
            j = i + ln
            cell = P[i][j]
            for s in range(i + 1, j):
                for (A, B, C) in binr:
                    if A not in cell and B in P[i][s] and C in P[s][j]:
                        cell.add(A)
    if start not in P[0][n]:
        return None, None
    memo = {}

    def desc(node):
        if node in memo:
            return memo[node]
        A, i, j = node
        memo[node] = set()
        acc = {node}
        for (B, C) in rules[A][0]:
            for s in range(i + 1, j):
                if B in P[i][s] and C in P[s][j]:
                    acc |= desc((B, i, s)) | desc((C, s, j))
        memo[node] = acc
        return acc

    usable = desc((start, 0, n))
    return usable, memo


GR = dict(G8.GRAMMARS)
GR['PFX3'] = lambda: G8.g_pfx(3)
GR['PFX4'] = lambda: G8.g_pfx(4)


def harvest(name, NMAX):
    rules, start = GR[name]()
    CTX, CORE, LOOP = defaultdict(set), defaultdict(set), defaultdict(set)
    for n in range(4, NMAX + 1, 2):
        for w in Tset(n):
            usable, memo = nodes_and_desc(rules, start, w)
            if usable is None:          # G does not cover this (short) length
                continue
            by_nt = defaultdict(list)
            for (A, i, j) in usable:
                by_nt[A].append((i, j))
                CTX[A].add((w[:i], w[j:], n))
                CORE[A].add((w[i:j], n))
            for A, lst in by_nt.items():
                for (i, j) in lst:
                    d = memo[(A, i, j)]
                    for (ii, jj) in lst:
                        if (ii, jj) != (i, j) and (A, ii, jj) in d:
                            if (i, ii) != (jj, j):       # beta delta non-empty
                                LOOP[A].add((w[i:ii], w[jj:j], n))
    return CTX, CORE, LOOP


def search(CTX, CORE, LOOP, ZMAX, MS=(0, 1, 2, 3)):
    """shortest non-primitive graft, split by same-length / cross-length sources."""
    best = {'same': None, 'cross': None}

    def offer(Z, tag, cert):
        if not Z or primitive(Z):
            return
        cur = best[tag]
        if cur is None or len(Z) < len(cur[0]):
            best[tag] = (Z, cert)

    for A in CTX:
        ctxs = sorted(CTX[A], key=lambda t: len(t[0]) + len(t[1]))
        cores = sorted(CORE[A], key=lambda t: len(t[0]))
        loops = sorted(LOOP.get(A, ()), key=lambda t: len(t[0]) + len(t[1]))
        for (al, ep, n1) in ctxs:
            if len(al) + len(ep) > ZMAX:
                break
            # m = 0
            for (ga, n2) in cores:
                if len(al) + len(ep) + len(ga) > ZMAX:
                    break
                Z = al + ga + ep
                offer(Z, 'same' if n1 == n2 else 'cross',
                      ('m=0', A, (al, ep, n1), None, (ga, n2)))
            # m >= 1
            for (be, de, n3) in loops:
                if len(al) + len(ep) + len(be) + len(de) > ZMAX:
                    break
                for (ga, n2) in cores:
                    for m in MS:
                        if m == 0:
                            continue
                        L = len(al) + len(ep) + m * (len(be) + len(de)) + len(ga)
                        if L > ZMAX:
                            break
                        Z = al + be * m + ga + de * m + ep
                        same = (n1 == n2 == n3)
                        offer(Z, 'same' if same else 'cross',
                              ('m=%d' % m, A, (al, ep, n1), (be, de, n3), (ga, n2)))
    return best


if __name__ == '__main__':
    NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    ZMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    WHICH = sys.argv[3:] or ['ALL', 'LEN', 'PFX1', 'PFX2']
    print('cross-length graft closure, T-words of length 4..%d, |Z| <= %d' % (NMAX, ZMAX))
    for name in WHICH:
        CTX, CORE, LOOP = harvest(name, NMAX)
        sz = (sum(len(v) for v in CTX.values()), sum(len(v) for v in CORE.values()),
              sum(len(v) for v in LOOP.values()))
        best = search(CTX, CORE, LOOP, ZMAX)
        print('\n%-5s  |CTX|=%d |CORE|=%d |LOOP|=%d' % ((name,) + sz))
        for tag in ('same', 'cross'):
            b = best[tag]
            if b is None:
                print('   %-6s : none (no non-primitive graft of length <= %d)' % (tag, ZMAX))
            else:
                Z, cert = b
                print('   %-6s : %s   |Z|=%d  via %s at %s' %
                      (tag, Z, len(Z), cert[0], cert[1]))
                print('            ctx=%r (n=%d)  loop=%r  core=%r (n=%d)' %
                      (cert[2][:2], cert[2][2], None if cert[3] is None else cert[3][:2],
                       cert[4][0], cert[4][1]))
        sys.stdout.flush()
