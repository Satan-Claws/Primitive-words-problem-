# round 8 — agent `r8_bar4`: a counting attack on Bar4 (CL5 form), and why it fails

**Outcome: the counting/pigeonhole mechanism is dead, and for a sharp reason that is independent of the
grammar.** The pigeonhole step works far better than expected — a *single* (nonterminal, 4-position) class
can serve **all** of `T ∩ Σⁿ`, not merely a `1/poly` fraction — and the recombination algebra it unlocks is
strictly stronger than pumping. It still proves nothing, because a constant fraction of all position
tuples is *safe*: the entire recombination closure of `T` at such a tuple consists of primitive words.
Marking (Ogden, Bader–Moura, interleaved or interval marks) does not remove the safe tuples.

Scripts: `scripts/r8_bar4_safe.py`, `scripts/r8_bar4_grammars.py`, `scripts/r8_bar4_family.py`,
`scripts/r8_bar4_marks.py`.
Notation as in `r7_pump.md`: `T = {1y0y}`, `n` even, `h = n/2`, `|T ∩ Σⁿ| = 2^{h−1}`.

---

## 1. Mechanism M, stated

`G` in CNF, `|V| = k`, `T ⊆ L(G)`. A **site** of a parse tree `τ` of `w` is a pair of same-labelled nodes,
an ancestor spanning `[a,d)` and a descendant spanning `[b,c)`, with `(b,c) ≠ (a,d)`; write
`σ = (A,a,b,c,d)` and `α = w[0,a), β = w[a,b), γ = w[b,c), δ = w[c,d), ε = w[d,n)`. `S(w)` = all sites of a
fixed tree `τ_w`. The number of sites is at most `k·C(n+4,4) < k n⁴/24`.

**Lemma R (recombination inside one class)** [written proof; trivial, the `multitree.md` splice].
If `σ ∈ S(w)` for every `w ∈ Y`, then for all `c, v, u₁…u_m ∈ Y` and all `m ≥ 0`

> `Z = α_c · β_{u₁}⋯β_{u_m} · γ_v · δ_{u_m}⋯δ_{u₁} · ε_c ∈ L(G)`.

*Proof.* `S ⇒* α_c A ε_c`, `A ⇒* β_{u} A δ_{u}` for each `u ∈ Y`, `A ⇒* γ_v`; concatenate. ∎
This is **three independent sources plus iteration**, where pumping gives one source.

**(P1) Pigeonhole.** Some `σ` has `|T_σ| ≥ 2^{h−1}·24/(k n⁴) = 2^{n/2 − 4log₂n − log₂k + O(1)}`.

**(P_r) Iterated pigeonhole.** If every `τ_w` has `≥ r` sites, some `r`-set of sites is common to
`≥ 2^{h−1}(24/kn⁴)^r` words, which is `≥ 2` as long as `r ≤ (h−1)/log₂(kn⁴/24) = Θ(n/log n)`. (Bar–Hillel
gives `r ≥ 1` unconditionally; the hypothesis `r ≫ 1` is not free, but it is amply satisfied in every
grammar measured in §4, where the site count per word is `Θ(n²)`.)

So the supply/demand gap is real and large: `2^{n/2−1}` demands against `kn⁴/24` classes.

## 2. The exact inequality that bites

For a position tuple `σ = (a,b,c,d)` (the nonterminal is irrelevant to Lemma R) put

> `SAFE(σ)` = the largest `Y ⊆ T ∩ Σⁿ` such that **every** `Z` of Lemma R with sources in `Y` is primitive.

Mechanism M concludes iff `T ∩ Σⁿ` cannot be covered by sets `Y_σ ⊆ SAFE(σ)`. The pigeonhole version of
that requirement is exactly

> **(I)** `max_σ |SAFE(σ)| < 2^{h−1}·24/(k n⁴)`.

**(I) is false, and not marginally: `max_σ |SAFE(σ)| = 2^{h−1}`, the maximum possible.**
Exhaustive scan over all `C(n+4,4)` tuples (`r8_bar4_safe.py`), sources ranging over all of `T ∩ Σⁿ`,
`m ∈ {0,1,2,3,4}`:

| n | \|T∩Σⁿ\| | tuples | diag-safe on all of T | pair-safe | triple-safe |
|---|---|---|---|---|---|
| 8 | 8 | 294 | 88 | 34 | 32 |
| 10 | 16 | 660 | 190 | 57 | 44 |
| 12 | 32 | 1287 | 343 | 127 | 60 |
| 14 | 64 | 2275 | 573 | 287* | 270* |
| 16 | 128 | 3740 | 956 | 522* | 506* |

(*: at `n ≥ 14` the 2- and 3-source loops sub-sample 32 source words, so those two columns are upper
bounds; the `diag-safe` column is exact and is already enough, since it is the quantity a single-site
pigeonhole can control. 23–26 % of **all** tuples are safe for the whole of `T ∩ Σⁿ` at every `n ≤ 16`.)

An explicit safe family, verified with **all** `u, v ∈ T ∩ Σⁿ` and `m ≤ 12` up to `n = 20`
(`r8_bar4_family.py`): `σ_j = (0, j, j+1, n)`, i.e. `α = ε`, `β = w[0,j)`, `γ = w_j`, `δ = w[j+1,n)`,
`ε = ε`, giving `Z = β_u^m γ_v δ_u^m`. Safe `j` at `n = 20`: `0–12, 14, 15, 18, 19`; at `n = 16`: all but
`13`.

**Diagnosis in one line.** The pigeonhole is a statement about the *cardinality* of a class; Prop S is a
demand about the *identity* of the class (`σ_S = (h+1, h+2, n−1, n)`). Cardinality cannot be converted to
identity, because the adversary may route **all** `2^{h−1}` words through one safe `σ` — the failure
factor in (I) is the whole `kn⁴/24`, not a lower-order term.

## 3. Does marking in advance recover anything? No

Ogden's two clauses are "`βδ` meets the marks" and "`βγδ` carries `≤ p` marks"; the second is vacuous at
fixed `n` since `p` is the (unbounded) grammar constant. So marking can only shrink the admissible tuple
set to `{σ : (β∪δ) ∩ M ≠ ∅}`. Computed from the exact triple-safe lists (`r8_bar4_marks.py`):

- **every** position `j ∈ [0,n)` lies in `β ∪ δ` of some universally-safe tuple (`n = 10, 12`: the set of
  uncovered positions is empty). Hence **for every non-empty mark set `M` there is a safe admissible
  tuple**: Ogden with marks fixed in advance recovers nothing.
- Bader–Moura / two-interval marking: every window of length `n/2` (`n = 10, 12`) contains a safe tuple
  *entirely inside it*. So confining `βγδ` to one of two separated intervals still leaves a safe tuple,
  and confining it to both is exactly what no iteration lemma delivers. Only windows of length `≤ n/2 − 1`
  at particular offsets are free of safe tuples, and no lemma forces `βγδ` into a prescribed short window.
- Ogden twice with interleaved mark sets: the two applications give two decompositions of two
  *independently chosen* words; Lemma R needs them at a **common** tuple, which the second application
  does not deliver. This is the same wall, not a new one.

## 4. The computational sub-question: do the sites concentrate?

Small CFGs covering `T`, all CNF: `ALL = Σ⁺`; `LEN = {1u0v : |u|=|v|}` (this already pins `w₀ = 1` and
`w_h = 0`); `PFX_j = {1 p u 0 p v : p ∈ Σ^j, |u|=|v|}` (a `j`-letter partial copy; `T ⊆ PFX_j`).
`r8_bar4_grammars.py` enumerates every site of every `w ∈ T ∩ Σⁿ` by CYK plus descendant bitsets.

| gram | n | distinct sites | sites/word | max \|T_σ\| | pp-sites | rec-sites |
|---|---|---|---|---|---|---|
| ALL | 12 | 66 | 66.0 | 32 = \|T\| | 50 | 55 |
| ALL | 16 | 120 | 120.0 | 128 = \|T\| | 92 | 95 |
| LEN | 12 | 35 | 20.0 | 32 = \|T\| | 8 | 14 |
| LEN | 14 | 51 | 28.5 | 64 = \|T\| | 4 | 4 |
| LEN | 16 | 70 | 38.5 | 128 = \|T\| | 14 | 9 |
| PFX1 | 12 | 44 | 13.0 | 16 = \|T\|/2 | 2 | 8 |
| PFX1 | 14 | 70 | 20.0 | 32 = \|T\|/2 | 0 | 3 |
| PFX1 | 16 | 102 | 28.5 | 64 = \|T\|/2 | 4 | 8 |
| PFX2 | 12 | 48 | 7.5 | 8 = \|T\|/4 | 0 | 0 |
| PFX2 | 14 | 88 | 13.0 | 16 = \|T\|/4 | 0 | 0 |
| PFX2 | 16 | 140 | 20.0 | 32 = \|T\|/4 | 0 | 0 |

`pp-sites` = sites at which the *single-word* pump `αβ^mγδ^mε`, `m ∈ {0,2,3,4}`, is non-primitive;
`rec-sites` = sites at which some 3-source recombination of Lemma R is non-primitive (`m ≤ 3`, sources
capped at 14).

**Answer: they concentrate, extremely.** The number of distinct sites is `Θ(n²)` — `120` at `n = 16` for
`Σ⁺`, `70` for `LEN` — against `2^{h−1} = 128` words, and the most popular site is shared by **every**
word of `T ∩ Σⁿ` for `ALL` and `LEN`, by `|T|/2^j` for `PFX_j`. So the `O(kn²)`/`O(k)` count in the brief
is not pessimistic: the real class count is tiny. The concentration is nevertheless worthless, for the
reason in §2.

**Two further facts from this table.**
1. *Recombination strictly beats pumping.* `PFX1` at `n = 14` has **0** power-producing pump sites but
   **3** recombination-productive ones; `LEN` at `n = 12` has 8 against 14. So Lemma R is a genuine gain
   over Ogden — just not enough.
2. *A concrete grammar on which the whole mechanism is silent.* For `PFX2` and every `n ≤ 16`, **no** site
   of any `w ∈ T ∩ Σⁿ` yields a non-primitive word, by pumping or by any 3-source recombination. `PFX2` is
   not a CF subset of `Q` (`100000100000100000 = (100000)³ ∈ PFX2`), so CL5 is not threatened — but its
   non-primitive words lie **outside the recombination closure of `T`**, which is precisely
   `R4/reports/multitree.md`'s conclusion, now quantified on a grammar that contains `T`.

## 5. First fatal obstruction, stated once

> Mechanism M needs `(I)`: every position tuple has a sub-exponential safe set. The truth is
> `max_σ |SAFE(σ)| = |T ∩ Σⁿ|` for a constant fraction of tuples, and every mark set admits one of them.
> Pigeonhole therefore cannot promote abundance of *demands* (Prop S) into occupancy of a *prescribed*
> tuple. Any proof of CL5 must constrain `L(G)` outside the recombination closure of `T`.

That last sentence is the only transferable positive: it rules out the whole family "derive a
contradiction from words of `L(G)` obtained by splicing derivations of `T`-words", which covers Ogden,
Bader–Moura, interchange, the rectangle lemma, Lemma R, and every combination of them.

## 6. Status labels

- Lemma R, (P1), (P_r), and the derivation of (I): **[written proof]** (all elementary).
- `max_σ |SAFE(σ)| = |T ∩ Σⁿ|`, the tables of §2 and §4, the mark-set and window results of §3:
  **[computational]**, exhaustive in the tuple and in `T ∩ Σⁿ` for `n ≤ 12` (and `n ≤ 20` for the family
  `σ_j`), sub-sampled at `n ≥ 14` where noted.
- "Mechanism M cannot prove CL5": **[assessment]**, resting on the computations above plus the claim that
  (I) is the only route from (P1) to a contradiction.

**Step I trust least.** Not the safe-tuple computation (it is exhaustive at `n ≤ 12`) but the claim in §5
that the *safe-tuple* obstruction is fatal rather than merely blocking the naive version. A grammar must
use its sites consistently across **all** lengths simultaneously, and my scan is length-by-length: I have
not shown that a single CFG with `T ⊆ L(G)` can route every `w ∈ T` through safe tuples at *every* `n`
coherently. `PFX2` is evidence that one can (0 productive sites at every `n ≤ 16`), but it is evidence, not
a proof. If that coherence failed, a cross-length version of (P_r) — pigeonholing the *residue class* of
the tuple rather than the tuple, which legalises grafts between `T`-words with different cut positions and
hence length changes of prescribed residue — would be the one surviving variant worth a round.
