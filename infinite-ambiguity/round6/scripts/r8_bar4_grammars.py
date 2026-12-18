#!/usr/bin/env python3
"""r8_bar4 -- how do the pumpable (nonterminal, position-tuple) sites of a small CFG
covering T = {1y0y} distribute?

For a CNF grammar G with T subset L(G) and each w in T cap Sigma^n we enumerate every
pump site: a pair of same-labelled nodes (A,[a,d)) ancestor of (A,[b,c)), with (A,[a,d))
reachable from the root.  Pumping that site gives alpha beta^i gamma delta^i eps.
We measure how many distinct sites exist, how concentrated they are over T, and how
many of them are power-producing (some i != 1 gives a non-primitive word).
"""
import sys
from collections import defaultdict

# ---------------- grammars in CNF ----------------
# rules: dict NT -> (list of (B,C), set of terminals)

def chain(rules, pre, s, tail):
    """add rules so that NT `pre` derives the fixed string s followed by L(tail)."""
    cur = pre
    for idx, ch in enumerate(s):
        t = 'T%s' % ch
        rules.setdefault(t, ([], set()))[1].add(ch)
        nxt = tail if idx == len(s) - 1 else '%s_%d' % (pre, idx + 1)
        rules.setdefault(cur, ([], set()))[0].append((t, nxt))
        cur = nxt

def g_all():
    r = {'Z': ([], {'0'}), 'O': ([], {'1'}),
         'S': ([('Z', 'S'), ('O', 'S')], {'0', '1'})}
    return r, 'S'

def _lin(r, M, core):
    """L(M) = { u . core . v : |u| = |v| }, core a fixed non-empty string."""
    r.setdefault(M, ([], set()))
    chain(r, M + '_c', core, None) if False else None
    # core as a right chain ending in a terminal
    if len(core) == 1:
        r[M][1].add(core)
    else:
        cur = M
        for idx, ch in enumerate(core[:-1]):
            t = 'T' + ch
            r.setdefault(t, ([], set()))[1].add(ch)
            nxt = '%s_c%d' % (M, idx + 1)
            r.setdefault(cur, ([], set()))[0].append((t, nxt))
            r.setdefault(nxt, ([], set()))
            cur = nxt
        r[cur][1].add(core[-1])
    r.setdefault('Z', ([], set()))[1].add('0')
    r.setdefault('O', ([], set()))[1].add('1')
    for X in ('Z', 'O'):
        for Y in ('Z', 'O'):
            P = '%sP%s' % (M, Y)
            r.setdefault(P, ([], set()))[0].append((M, Y))
            r[M][0].append((X, P))

def g_len():
    r = {}
    _lin(r, 'M', '0')
    r['S'] = ([('O', 'M')], set())
    return r, 'S'

def g_pfx(j):
    """{ 1 p u' 0 p v' : |u'| = |v'| }, p ranging over Sigma^j  (T is inside)."""
    r = {}
    r['S'] = ([], set())
    for k in range(1 << j):
        p = format(k, '0%db' % j)
        M = 'M%s' % p
        _lin(r, M, '0' + p)
        chain(r, 'S%s' % p, '1' + p, M)
        r['S'][0].extend(r['S%s' % p][0])
        del r['S%s' % p]
    return r, 'S'

GRAMMARS = {'ALL': g_all, 'LEN': g_len, 'PFX1': lambda: g_pfx(1),
            'PFX2': lambda: g_pfx(2)}

# ---------------- machinery ----------------

def primitive(s):
    n = len(s)
    if n <= 1:
        return n == 1
    for p in range(1, n // 2 + 1):
        if n % p == 0 and s[:p] * (n // p) == s:
            return False
    return True

def Tset(n):
    h = n // 2
    return ['1' + (format(m, '0%db' % (h - 1)) if h > 1 else '') + '0' +
            (format(m, '0%db' % (h - 1)) if h > 1 else '') for m in range(1 << (h - 1))]

def sites(rules, start, w):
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
        return None
    idx, nodes = {}, []
    for i in range(n + 1):
        for j in range(i + 1, n + 1):
            for A in P[i][j]:
                idx[(A, i, j)] = len(nodes)
                nodes.append((A, i, j))
    memo = {}

    def desc(node):
        if node in memo:
            return memo[node]
        A, i, j = node
        memo[node] = 0                       # guard (DAG, so never hit)
        acc = 1 << idx[node]
        for (B, C) in rules[A][0]:
            for s in range(i + 1, j):
                if B in P[i][s] and C in P[s][j]:
                    acc |= desc((B, i, s)) | desc((C, s, j))
        memo[node] = acc
        return acc

    usable = desc((start, 0, n))
    out = set()
    for nd in nodes:
        if not (usable >> idx[nd]) & 1:
            continue
        A, i, j = nd
        d = desc(nd)
        for (B, b, c) in nodes:
            if B == A and (b, c) != (i, j) and (d >> idx[(B, b, c)]) & 1:
                out.add((A, i, b, c, j))
    return out

def power_producing(w, site, MS=(0, 2, 3, 4)):
    A, a, b, c, dd = site
    al, be, ga, de, ep = w[:a], w[a:b], w[b:c], w[c:dd], w[dd:]
    for m in MS:
        z = al + be * m + ga + de * m + ep
        if z and not primitive(z):
            return True
    return False

def recomb_witness(T_sigma, site, cap=14, MS=(0, 1, 2, 3)):
    """any non-primitive 3-source recombination inside one class?"""
    A, a, b, c, d = site
    Y = sorted(T_sigma)
    Y = Y[::max(1, len(Y) // cap)]
    for cw in Y:
        al, ep = cw[:a], cw[d:]
        for u in Y:
            be, de = u[a:b], u[c:d]
            for v in Y:
                ga = v[b:c]
                for m in MS:
                    z = al + be * m + ga + de * m + ep
                    if z and not primitive(z):
                        return (cw, u, v, m, z)
    return None


if __name__ == '__main__':
    if sys.argv[1:2] == ['recomb']:
        ns = [int(x) for x in sys.argv[2:]]
        print('%-6s %3s %8s %9s %9s %9s' %
              ('gram', 'n', 'distinct', 'maxclass', 'pp-sites', 'rec-sites'))
        for name in ('ALL', 'LEN', 'PFX1', 'PFX2'):
            rules, start = GRAMMARS[name]()
            for n in ns:
                T = Tset(n)
                allsites = defaultdict(set)
                pps = set()
                for w in T:
                    S = sites(rules, start, w)
                    for st in S:
                        allsites[st].add(w)
                        if power_producing(w, st):
                            pps.add(st)
                rec = 0
                ex = None
                for st, cls in allsites.items():
                    r = recomb_witness(cls, st)
                    if r:
                        rec += 1
                        if ex is None:
                            ex = (st, r[3], r[4])
                mx = max(len(v) for v in allsites.values())
                print('%-6s %3d %8d %9d %9d %9d   %s' %
                      (name, n, len(allsites), mx, len(pps), rec, ex))
                sys.stdout.flush()
        sys.exit(0)
    ns = [int(x) for x in (sys.argv[1:] or ['8', '10', '12', '14'])]
    print('%-6s %3s %6s %8s %8s %9s %9s %7s %7s' %
          ('gram', 'n', '|T|', 'sites/w', 'distinct', 'maxclass', 'pp-sites',
           'pp/word', 'cover'))
    for name in ('ALL', 'LEN', 'PFX1', 'PFX2'):
        rules, start = GRAMMARS[name]()
        for n in ns:
            T = Tset(n)
            allsites = defaultdict(set)      # site -> words having it
            pps = defaultdict(set)           # power-producing site -> words
            per = []
            bad = 0
            for w in T:
                S = sites(rules, start, w)
                if S is None:
                    bad += 1
                    continue
                per.append(len(S))
                good = 0
                for st in S:
                    allsites[st].add(w)
                    if power_producing(w, st):
                        pps[st].add(w)
                        good += 1
                per[-1] = (len(S), good)
            if bad:
                print('%-6s %3d  NOT COVERED (%d words outside L(G))' % (name, n, bad))
                continue
            tot = [x[0] for x in per]
            gp = [x[1] for x in per]
            maxclass = max((len(v) for v in allsites.values()), default=0)
            # greedy cover of T by power-producing sites
            rem, cov = set(T), 0
            while rem:
                best = max(pps.values(), key=lambda v: len(v & rem), default=set())
                if not (best & rem):
                    cov = -1
                    break
                rem -= best
                cov += 1
            print('%-6s %3d %6d %8.1f %8d %9d %9d %7.1f %7s' %
                  (name, n, len(T), sum(tot) / len(tot), len(allsites), maxclass,
                   len(pps), sum(gp) / len(gp), cov))
            sys.stdout.flush()
