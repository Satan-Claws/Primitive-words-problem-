# r7_window.md — Lemma C closed, sharpened, and turned into a general surgery barrier

Target: finish Lemma C of `round6/reports/partner.md` (the band 0 < q − p < |I| was only computational)
and push it to two windows / unequal lengths.

**Outcome.** The band is closed, and Lemma C is superseded: the true one-window constant is **n/3 + 1**,
not the minimal period, and it is attained. The two-window strengthening is **false** (two windows of
length 1 suffice at every even n), and the unequal-length strengthening is **false** as a window bound
(windows of length 1 and 3 at every even n). Both failures are explained by one master statement,
Lemma C3, which is the right general surgery barrier: it bounds the *preserved context*, not the window.
No counterexample to anything previously claimed; Lemma C of `partner.md` and Lemma W of `R4/reports/f2.md`
are both safe (C+ implies the former).

Scripts: `scripts/r7_window_check.py` (python, all claims, n ≤ 18 equal / ≤ 16 unequal, ~2 min),
`scripts/r7_window_big.c` (C, equal lengths, n ≤ 36), `scripts/r7_window_uneq.py` (Corollary S).
All runs 1 core, < 4 min total.

## 0. Summary

| # | statement | label |
|---|---|---|
| C3 | master context bound: lcp + lcs ≤ p + q − gcd(p,q) − 1 unless both words are powers of one primitive word | **written proof**; exhaustive all (n,m) ≤ 16 |
| C+ | one window, equal lengths: \|I\| ≥ n − (p+q−g) + 1 ≥ **n/3 + 1**, sharp | **written proof**; exhaustive n ≤ 36 |
| C2 | r windows: every cyclic agreement gap ≤ p+q−g−1; Σ\|I_i\| ≥ n − r(p+q−g−1) | **written proof**; exhaustive n ≤ 36 |
| ¬C2 | two-window length bound is **false**: two windows of length 1 at every even n | **written proof** (family) |
| ¬C4 | unequal-length window bound is **false**: windows 1 and 3 at every even n | **written proof** (family) |
| S | a cheap transplant forces a **square**: 7·min(n,m) ≤ 24s + 18s′ if neither word is a square | **written proof**; spot-checked ≤ 16 |
| P | pumping form of S: if x₁ = αvβyγ and x₂ = αv²βy²γ are both non-primitive and \|α\|+\|γ\| > 2\|β\| then one of them is a square, or both are powers of one primitive word | **written proof** |

Notation throughout: x, y non-primitive, |x| = n, |y| = m, p = per(x), q = per(y) the *minimal* periods,
g = gcd(p,q). Non-primitivity gives p | n, q | m, p ≤ n/2, q ≤ m/2.

## 1. The master lemma (C3) — closes the band by removing the case split

The device that closes the band 0 < q − p < |I| is not a sharper Fine–Wilf case analysis but a change of
object: pass to the **bi-infinite periodic extensions** and use that p | n, q | m, so that the common
*suffix* can be read as a common *prefix at negative positions*. Then there is only one Fine–Wilf
application and no case split at all.

**Lemma C3 [written proof].** Let x, y be non-primitive, let a = |lcp(x,y)|, b = |lcs(x,y)|. Then either
(i) p = q = g and x = u^{n/p}, y = u^{m/p} for the one primitive u = x[0:p] (so y is x with whole periods
inserted or deleted), or (ii) a + b ≤ p + q − g − 1.

*Proof.* Let X be the bi-infinite p-periodic extension of x and Y the bi-infinite q-periodic extension of y.
Because p | n, X is n-periodic; because q | m, Y is m-periodic. The minimal period of X is p (any period of
X is a period of x) and of Y is q. X and Y agree on [0, a). They also agree on [−b, 0): the common suffix
gives X[n−b, n) = Y[m−b, m), and X[n−b,n) = X[−b,0) by n-periodicity, Y[m−b,m) = Y[−b,0) by m-periodicity.
So X = Y on the single interval [−b, a), of length a + b.
Suppose a + b ≥ p + q − g. By Fine–Wilf the common factor on that interval has period g. If q | p then
g = q, Y is already g-periodic and the interval has length ≥ p, so it contains a full period of X and
forces X g-periodic; symmetrically if p | q. Otherwise p ≥ 2g and q ≥ 2g, so a+b ≥ p+g and ≥ q+g, and for
every residue r the interval contains some j ≡ r with j, j+g inside it, making both X and Y g-periodic.
In all cases X and Y are g-periodic and agree somewhere, so X = Y, hence p = q = g and (i) holds. ∎

Everything below is a consequence.

## 2. One window, equal lengths (C+): the constant is n/3 + 1 and it is sharp

**Theorem C+ [written proof; exhaustive n ≤ 36].** Let x ≠ y ∈ Σⁿ be non-primitive and suppose they differ
only inside an interval I. Then

  |I| ≥ n − (p + q − g) + 1 ≥ n − M(n) + 1 ≥ **n/3 + 1**,  M(n) := max{p+q−gcd(p,q) : p,q | n, p,q ≤ n/2}.

*Proof.* Equal lengths make case (i) of C3 say x = y, so a + b ≤ p+q−g−1, and a + b = n − |I|.
For the constant write p = n/α, q = n/β with α, β ≥ 2 dividing n; then (p+q−g)/n = 1/α + 1/β − 1/lcm(α,β).
If α = β this is 1/α ≤ 1/2. If α < β and α | β it is 1/α ≤ 1/2. Otherwise lcm ≥ 2β/… : for α = 2 and β odd
it is 1/2 + 1/(2β) ≤ 2/3, with equality only at β = 3; for α ≥ 3 it is ≤ 1/3 + 1/4 = 7/12 < 2/3. So
M(n) ≤ 2n/3, with equality iff 6 | n. ∎

Equivalently, **every maximal agreement run is a Fine–Wilf run**: it has length ≤ p+q−g−1 ≤ 2n/3 − 1.

*Sharpness.* For n = 6k take x = (1 0^{2k−1})³ (p = 2k) and y = (1 0^{3k−1})² (q = 3k), g = k. The
difference set is {2k, 3k, 4k}, so |I| = 2k + 1 = n/3 + 1. Exhaustive search confirms the minimum over all
pairs equals n − M(n) + 1 **exactly** for every n ≤ 36 (e.g. n = 12 → 5, 18 → 7, 24 → 9, 30 → 11, 36 → 13,
and n/3+1 is met exactly at 6 | n). 0 violations of C+ and 0 violations of the per-gap bound over all pairs
of non-primitive words for every n ≤ 30 and for n = 33, 36 (at n = 36 the 3.4·10¹⁰ pairs with p = q = 18 are
skipped: for two squares span ≥ n/2 + 1 is immediate).

This supersedes Lemma C of `partner.md` (which gave |I| ≥ min(p,q), ≤ n/2 and as weak as n/6 in the
extremal case) and closes its computational band: there is no band left to check.

## 3. Two windows (strengthening 1): **false**, and the correct replacement

**C2 [written proof; exhaustive n ≤ 36].** If x ≠ y ∈ Σⁿ non-primitive differ only inside r disjoint
intervals I₁,…,I_r then every one of the r cyclic agreement gaps has length ≤ p+q−g−1, hence
Σ|I_i| ≥ n − r(p+q−g−1). (Proof: each gap is a cyclic interval of Z_n on which X = Y; lift and apply C3.)

For r = 1 this is C+. For r ≥ 2 the total-length bound is **vacuous in the worst case**, and necessarily so:

**Counterexample family [written proof].** Fix k ≥ 1, j ≥ 2, n = 2jk; let w ∈ Σ^k and let w′ differ from w
in one position, with v = w^{j−1}w′ primitive. Put x = w^{2j}, y = v². Both are non-primitive, and they
differ in exactly **two positions**, n/2 apart. Concretely x = 0ⁿ, y = (0^{n/2−1}1)² for every even n ≥ 4.
So the two-window version of Lemma C has **no** lower bound at all: Σ|I_i| = 2 for every even n, which the
exhaustive search confirms is the true minimum for every even n ≤ 36.

This is the exact reason the one-window lemma does not reach CL5: a derivation tree gives two pumped
intervals, and two intervals are free. What survives is a **placement** constraint, which is not vacuous:

**Corollary C2′ [written proof].** With two windows of total length s and inner gap d (outer gap
e = n − s − d), both d ≤ p+q−g−1 ≤ 2n/3 − 1 and e ≤ 2n/3 − 1; hence

  n/3 + 1 − s ≤ d ≤ 2n/3 − 1.

So the two windows can be short only if they sit between a third and two thirds of the word apart; two
short windows that are adjacent, or both near one end, can never change primitivity. (In the family above
d = n/2 − 1, inside the band.) This is the two-window analogue of Cor W2 of `cl5prove.md`, whose band for
a single interchange window is (n/6, 5n/6).

## 4. Different lengths (strengthening 2): **false** as a window bound

**Counterexample family [written proof].** x = (a^k b)², n = 2k+2, p = k+1; y = (a^{k+1} b)², m = 2k+4,
q = k+2; g = 1. Then lcp = k, lcs = k+1, so a + b = 2k+1 = p+q−g−1 — C3 is **tight** — and the transplant
is x = α·b·β → y = α·aba·β, i.e. windows of length 1 and 3 at unbounded n. So there is no analogue of
"|I| ≥ n/3" once the lengths may differ; C3 is the whole truth, and it is attained.

The content that remains is a dichotomy plus a **square-forcing** corollary.

**Corollary S [written proof; spot-checked all (n,m) ≤ 16].** Let x, y be non-primitive, not powers of one
primitive word, with lcp + lcs = n − s = m − s′. If x is not a square then p ≤ n/3, so by C3
q ≥ 2n/3 − s + 1 and m ≥ 4n/3 − 2s + 2. If *neither* is a square, combining the two inequalities gives
7·min(n,m) ≤ 24s + 18s′. Hence **any transplant with windows o(n) between two non-primitive words of
comparable length produces a square** (p = n/2 or q = m/2), unless both are powers of a common primitive
word. (Exhaustive check at small lengths: the ratio (24s+18s′)/(7 min(n,m)) never drops below 3.14.)

**Corollary P (pumping form) [written proof].** Let x₁ = α v β y γ and x₂ = α v² β y² γ be the first two
pumped words of a CF derivation, K = |v|+|y| ≥ 1. If both are non-primitive, then either they are powers of
one primitive word, or at least one of them is a square, or |α| + |γ| ≤ 2|β| − 3.
*Proof.* lcp ≥ |αv|, lcs ≥ |yγ|, so C3 gives |α|+|γ|+K ≤ p₁+p₂−g−1; if neither is a square,
p₁ ≤ |x₁|/3 and p₂ ≤ |x₂|/3, and |x₁| = |αβγ|+K, |x₂| = |αβγ|+2K. Substituting and clearing denominators
gives |αβγ| ≤ 3|β| − 3. ∎
Since Ogden/pumping delivers |vβy| ≤ N with N fixed while |α|+|γ| ≈ n, the hypothesis |α|+|γ| > 2|β| is
free. More generally the same computation for x_i, x_j with j ≤ 2i shows at most one of any three
consecutive pumped words can be a non-square: **a pumping argument that reaches non-primitive words at two
pumping levels is forced into squares**, i.e. into exponent exactly 2 and even lengths.

## 5. Status, and what I trust least

Everything above except the exhaustive ranges is a written proof; the computations are confirmations, not
steps. The step I trust least is **Corollary P**, not for its arithmetic but for its applicability: it
assumes the two pumped words are *both* non-primitive, whereas CL4/CL5 need a surgery that leaves a
primitive word (a·u·u ∈ J) and lands on one power. C3 says nothing in that mixed situation; that is exactly
the regime of Lemma W of `R4/reports/f2.md` and Theorem W of `cl5prove.md`, and the three statements now
cover the three cases (T → power, J → power, power → power) with no overlap and no contradiction.

I did not attempt CL5 or CL4 (another task owns the main target); no route from §6 / REGISTRY was reopened.
