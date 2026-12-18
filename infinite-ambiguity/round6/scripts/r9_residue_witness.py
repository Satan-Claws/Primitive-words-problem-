#!/usr/bin/env python3
"""r9_residue -- independent end-to-end verification of the PFX2 graft witness, and of
the "no residue constraint on site positions" claim.

Witness:  G = PFX2 (r8_bar4.md Sec.4), A = M00, all three sources are T-words of
length 12 but at THREE DIFFERENT nodes:

   context  w1 = 1 y1 0 y1, y1 = 00000      node (M00, 3,12)  -> alpha="100", eps=""
   loop     w2 = w1                         (M00,3,12) > (M00,4,11) -> beta="0", delta="0"
   core     w3 = 1 y3 0 y3, y3 = 00100      node (M00, 3,12)  -> gamma="100000100"

   Z = alpha . beta^3 . gamma . delta^3 . eps = (100000)^3,  non-primitive.

Everything below is re-derived from the grammar by CYK, not asserted.
"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import r8_bar4_grammars as G8
from r9_residue_cross import nodes_and_desc

primitive = G8.primitive


def cyk(rules, w):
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
            for s in range(i + 1, j):
                for (A, B, C) in binr:
                    if A not in P[i][j] and B in P[i][s] and C in P[s][j]:
                        P[i][j].add(A)
    return P


def tword(y):
    return '1' + y + '0' + y


rules, start = G8.GRAMMARS['PFX2']()
A = 'M00'
w1, w3 = tword('00000'), tword('00100')
print('source words (both in T, both of length 12):', w1, w3, len(w1), len(w3))

u1, m1 = nodes_and_desc(rules, start, w1)
u3, m3 = nodes_and_desc(rules, start, w3)
assert u1 and u3, 'T-words not covered by PFX2'

ctx_node, core_node, inner = (A, 3, 12), (A, 3, 12), (A, 4, 11)
print('(1) context  node', ctx_node, 'in a parse tree of w1 :', ctx_node in u1)
print('    => S =>* alpha . %s . eps with alpha=%r eps=%r' % (A, w1[:3], w1[12:]))
print('(2) loop     node', inner, 'is a strict descendant of', ctx_node, ':',
      inner in m1[ctx_node] and inner in u1)
print('    => %s =>* beta . %s . delta with beta=%r delta=%r' % (A, A, w1[3:4], w1[11:12]))
print('(3) core     node', core_node, 'in a parse tree of w3 :', core_node in u3)
print('    => %s =>* gamma with gamma=%r' % (A, w3[3:12]))

alpha, eps = w1[:3], w1[12:]
beta, delta = w1[3:4], w1[11:12]
gamma = w3[3:12]
m = 3
Z = alpha + beta * m + gamma + delta * m + eps
print('\nZ = alpha.beta^%d.gamma.delta^%d.eps = %s  (|Z| = %d)' % (m, m, Z, len(Z)))
print('Z == (100000)^3 :', Z == '100000' * 3)
print('Z primitive     :', primitive(Z))

# independent membership check of Z in L(PFX2), by CYK from scratch
P = cyk(rules, Z)
print('independent CYK: Z in L(PFX2) :', start in P[0][len(Z)])

# ---- no residue constraint on site positions -------------------------------
print('\n--- positions of usable nodes (any nonterminal), PFX2 ---')
for n in (10, 12, 14, 16):
    left, right, spans = set(), set(), set()
    for k in range(1 << (n // 2 - 1)):
        y = format(k, '0%db' % (n // 2 - 1))
        w = tword(y)
        us, _ = nodes_and_desc(rules, start, w)
        if us is None:
            continue
        for (B, i, j) in us:
            left.add(i); right.add(j); spans.add(j - i)
    print(' n=%2d  left endpoints %s  right endpoints %s  spans %s'
          % (n, sorted(left) == list(range(n)), sorted(right) == list(range(1, n + 1)),
             sorted(spans) == list(range(1, n + 1))))
    print('      left=%s' % sorted(left))
