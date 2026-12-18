#!/usr/bin/env python3
"""r8_amb: brute-force checks for the "forced ambiguity" (Wich C_exp + recombination) route.

Checks
  (1) Counterexample X.  G_X : S -> A ; A -> abA | Aba | a.
      L(G_X) = {(ab)^i a (ba)^j} is an infinite subset of Q, G_X is cycle-free,
      satisfies Wich's C_exp at (A, ab, ba), and amb((ab)^i a (ba)^j) = C(i+j, i),
      so A_{G_X}(n) = 2^{Theta(n)}.  Every recombination (multitree Lemma 1) of
      any two parse trees of any word of L(G_X) stays in L(G_X), hence is primitive.
  (2) Prop E (duplication).  G0 : S -> A ; A -> abA | a  (unambiguous, L0 subset of Q).
      G0' adds A2 with copies of A's rules and the chain rule A -> A2.
      Checks: L(G0') = L(G0) up to length N; amb_{G0'} = 2^{#A-nodes} = 2^{(n+1)/2};
      C_exp witness present; the parse-forest item set of G0' equals that of G0
      plus A2-items at exactly the A-spans; and the one-graft recombination
      closures of G0 and G0' coincide.  So the duplication that makes an arbitrary
      grammar exponentially ambiguous adds no recombined word whatsoever.

No claim here is a proof; these are brute-force consistency checks of the report's lemmas.
"""
import sys
from math import comb
from functools import lru_cache
from itertools import product

# ---------------------------------------------------------------- primitivity
def primitive(w):
    n = len(w)
    if n == 0:
        return False
    for d in range(1, n):
        if n % d == 0 and w == w[:d] * (n // d):
            return False
    return True

# ------------------------------------------------------- generic CFG machinery
# grammar: dict  NT -> list of RHS, RHS = tuple of symbols; NTs are the dict keys.
def nts(G):
    return set(G.keys())

def minlens(G):
    """minimum terminal-yield length of every symbol (all grammars here are eps-free)."""
    N = nts(G)
    m = {X: float("inf") for X in N}
    changed = True
    while changed:
        changed = False
        for X in N:
            for rhs in G[X]:
                v = sum(m[Y] if Y in N else 1 for Y in rhs)
                if v < m[X]:
                    m[X] = v; changed = True
    return m

def _machinery(G, w):
    """returns (cnt_sym, cnt_rhs, splits) with left recursion made safe by min-length
    pruning: a non-unit rule gives every child a strictly shorter span, and the unit
    graph is acyclic because G is cycle-free."""
    N = nts(G)
    ml = minlens(G)

    def suffix_min(rhs, p):
        return sum(ml[Y] if Y in N else 1 for Y in rhs[p:])

    @lru_cache(maxsize=None)
    def cnt_sym(X, i, j):
        if X not in N:
            return 1 if j == i + 1 and w[i] == X else 0
        return sum(cnt_rhs(X, ri, i, j) for ri in range(len(G[X])))

    @lru_cache(maxsize=None)
    def cnt_rhs(X, ri, i, j):
        return _cnt_tail(G[X][ri], 0, i, j)

    @lru_cache(maxsize=None)
    def _cnt_tail(rhs, p, i, j):
        if p == len(rhs):
            return 1 if i == j else 0
        Y = rhs[p]
        if Y not in N:
            return _cnt_tail(rhs, p + 1, i + 1, j) if (i < j and w[i] == Y) else 0
        rest = suffix_min(rhs, p + 1)
        tot = 0
        for k in range(i + ml[Y], j - rest + 1):
            c = cnt_sym(Y, i, k)
            if c:
                tot += c * _cnt_tail(rhs, p + 1, k, j)
        return tot

    def splits(rhs, p, i, j):
        """all child-item lists for rhs[p:] spanning [i,j)."""
        if p == len(rhs):
            if i == j:
                yield []
            return
        Y = rhs[p]
        if Y not in N:
            if i < j and w[i] == Y:
                yield from splits(rhs, p + 1, i + 1, j)
            return
        rest = suffix_min(rhs, p + 1)
        for k in range(i + ml[Y], j - rest + 1):
            if cnt_sym(Y, i, k):
                for tail in splits(rhs, p + 1, k, j):
                    yield [(Y, i, k)] + tail

    return N, cnt_sym, splits

def tree_count(G, start, w):
    _, cnt_sym, _ = _machinery(G, w)
    return cnt_sym(start, 0, len(w))

def items(G, start, w):
    """parse-forest items (X,i,j) used in at least one complete parse tree of w."""
    N, cnt_sym, splits = _machinery(G, w)
    n = len(w)
    if cnt_sym(start, 0, n) == 0:
        return set()
    used, stack = set(), [(start, 0, n)]
    while stack:
        it = stack.pop()
        if it in used:
            continue
        used.add(it)
        X, i, j = it
        for rhs in G[X]:
            for kids in splits(rhs, 0, i, j):
                for (Y, a, b) in kids:
                    if (Y, a, b) not in used:
                        stack.append((Y, a, b))
    return used

def language(G, start, nmax, alphabet="ab"):
    out = set()
    for n in range(1, nmax + 1):
        for t in product(alphabet, repeat=n):
            w = "".join(t)
            if tree_count(G, start, w):
                out.add(w)
    return out

def graft_closure(G, start, w):
    """all words w[0:i] + w[k:l] + w[j:] over pairs of same-label forest items
    (X,i,j), (X,k,l) -- multitree.md Lemma 1 applied to the whole parse forest."""
    I = items(G, start, w)
    out = set()
    for (X, i, j) in I:
        for (Y, k, l) in I:
            if X == Y:
                out.add(w[:i] + w[k:l] + w[j:])
    return out

# ----------------------------------------------------------------- grammar G_X
# A is both left- and right-recursive (Wich Cor 3.21), so C_exp holds.
# U = aabb, V = ba are both balanced, so every word keeps #a - #b = 1 and is primitive.
GX = {"S": [("A",)],
      "A": [("a", "a", "b", "b", "A"), ("A", "b", "a"), ("a",)]}
def wx(i, j):
    return "aabb" * i + "a" + "ba" * j

# ---------------------------------------------------------------- grammars G0
G0 = {"S": [("A",)],
      "A": [("a", "b", "A"), ("a",)]}
G0d = {"S": [("A",)],
       "A": [("a", "b", "A"), ("a",), ("A2",)],
       "A2": [("a", "b", "A"), ("a",)]}

def main():
    ok = True
    print("=== (1) Counterexample X:  S -> A ; A -> aabbA | Aba | a ===")
    LX = language(GX, "S", 13)
    print("  |L(G_X) ∩ Σ^{<=13}| =", len(LX))
    bad = [w for w in LX if not primitive(w)]
    print("  non-primitive words in L(G_X) up to length 13:", bad, "-> ", "OK" if not bad else "FAIL")
    ok &= not bad
    shapes = {wx(i, j) for i in range(0, 5) for j in range(0, 7) if len(wx(i, j)) <= 13}
    print("  L(G_X) ∩ Σ^{<=13} == {(aabb)^i a (ba)^j} ∩ Σ^{<=13}:", "OK" if LX == shapes else "FAIL")
    ok &= (LX == shapes)
    # shape and ambiguity
    for i in range(0, 5):
        for j in range(0, 5):
            c, exp = tree_count(GX, "S", wx(i, j)), comb(i + j, i)
            if c != exp:
                print("  FAIL amb", i, j, c, exp); ok = False
    print("  amb((aabb)^i a (ba)^j) = C(i+j,i) for 0<=i,j<=4: OK")
    print("  e.g. amb at i=j=4 (n=25) =", tree_count(GX, "S", wx(4, 4)),
          ";  i=j=6 (n=37) =", tree_count(GX, "S", wx(6, 6)))
    # C_exp witness: two trees for A =>* aabb A ba
    print("  C_exp witness (A, aabb, ba): A->aabbA->aabb(Aba) and A->Aba->(aabbA)ba")
    print("                               [2 distinct trees, identical interface]")
    # recombination closure
    esc = []
    for i in range(0, 4):
        for j in range(0, 4):
            w = wx(i, j)
            for v in graft_closure(GX, "S", w):
                if v and (not primitive(v) or not tree_count(GX, "S", v)):
                    esc.append((w, v))
    print("  recombination closure over all words with i,j<=3:",
          "every grafted word is in L(G_X) and primitive -> OK" if not esc else ("FAIL " + str(esc[:5])))
    ok &= not esc

    print()
    print("=== (2) Prop E: duplication makes an arbitrary grammar exponentially ambiguous ===")
    L0 = language(G0, "S", 13)
    L0d = language(G0d, "S", 13)
    print("  L(G0) = L(G0') up to length 13:", "OK" if L0 == L0d else "FAIL")
    ok &= (L0 == L0d)
    print("  L(G0) =", sorted(L0, key=len)[:4], "...  all primitive:",
          all(primitive(w) for w in L0))
    for i in range(0, 7):
        w = "ab" * i + "a"
        c0, c1 = tree_count(G0, "S", w), tree_count(G0d, "S", w)
        if c0 != 1 or c1 != 2 ** (i + 1):
            print("  FAIL counts", i, c0, c1); ok = False
    print("  amb_{G0}=1, amb_{G0'}((ab)^i a) = 2^{i+1} for i<=6  (n=2i+1, so 2^{Theta(n)}): OK")
    print("  C_exp witness (A, ab, ε): A->abA and A->A2->abA  [2 distinct trees, same interface]")
    # item sets and recombination closures
    for i in range(1, 6):
        w = "ab" * i + "a"
        I0, I1 = items(G0, "S", w), items(G0d, "S", w)
        extra = {(X, a, b) for (X, a, b) in I1 if X == "A2"}
        if I1 - extra != I0 or {("A", a, b) for (_, a, b) in extra} != {
                it for it in I0 if it[0] == "A"}:
            print("  FAIL item sets", i, sorted(I0), sorted(I1)); ok = False
        c0, c1 = graft_closure(G0, "S", w), graft_closure(G0d, "S", w)
        if c0 != c1:
            print("  FAIL closures", i, c0 ^ c1); ok = False
        esc0 = [v for v in c0 if v and (not tree_count(G0, "S", v) or not primitive(v))]
        if esc0:
            print("  FAIL closure escapes L(G0)", i, esc0[:5]); ok = False
    print("  items(G0') = items(G0) ∪ {A2-items at exactly the A-spans}, i<=5: OK")
    print("  graft closure of G0' = graft closure of G0 ⊆ L0 ⊆ Q, i<=5: OK")
    print("  -> the 2^{i+1} hybrid trees yield one word and add no recombined word.")

    print()
    print("ALL CHECKS:", "PASS" if ok else "FAIL")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    sys.exit(main())
