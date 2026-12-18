#!/usr/bin/env python3
"""r9_residue -- (a) T subset Q, brute force; (b) length-monotonicity of the three
graft ingredient sets, which is why cross-length grafting buys nothing on the
grammars of r8_bar4.md Sec.4.

Lemma M.  If for every nonterminal A the sets Ctx_A(n), Loop_A(n), Core_A(n) are
non-decreasing in n, then every cross-length graft is already a same-length graft at
the largest source length.  This script tests the hypothesis for PFX1..PFX3 and LEN.
"""
import sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit('/', 1)[0])
import r8_bar4_grammars as G8
from r9_residue_pern import harvest_by_n, GR

primitive = G8.primitive

# ---- (a) T subset Q --------------------------------------------------------
bad = []
for hy in range(0, 14):
    for k in range(1 << hy) if hy else [0]:
        y = format(k, '0%db' % hy) if hy else ''
        w = '1' + y + '0' + y
        if not primitive(w):
            bad.append(w)
print('(a) T subset Q, all |y| <= 13 (%d words): counterexamples = %s'
      % (sum(1 << h for h in range(14)), bad or 'NONE'))

# ---- (b) monotonicity ------------------------------------------------------
print('\n(b) monotonicity of Ctx/Loop/Core in n')
for name in (sys.argv[1:] or ['LEN', 'PFX1', 'PFX2', 'PFX3']):
    per = harvest_by_n(name, int(sys.argv[0].split('=')[-1]) if False else 16)
    ns = sorted(per)
    ok = {'Ctx': True, 'Loop': True, 'Core': True}
    detail = []
    for a, b in zip(ns, ns[1:]):
        Ca, Ka, La, _ = per[a]
        Cb, Kb, Lb, _ = per[b]
        for tag, Xa, Xb in (('Ctx', Ca, Cb), ('Core', Ka, Kb), ('Loop', La, Lb)):
            for A in Xa:
                miss = Xa[A] - Xb.get(A, set())
                if miss:
                    ok[tag] = False
                    detail.append((tag, a, b, A, sorted(miss)[:2]))
    print('  %-5s  n in %s   Ctx mono=%s  Core mono=%s  Loop mono=%s'
          % (name, ns, ok['Ctx'], ok['Core'], ok['Loop']))
    for d in detail[:4]:
        print('        counterexample %s  n=%d -> %d  A=%s  lost %r' % d)
