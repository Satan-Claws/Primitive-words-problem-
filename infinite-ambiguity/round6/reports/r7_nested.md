# Report of agent "r7_nested": the nested certificate shape, and what really causes the core.md deficit

**Claim status: I claim no proof of either resolution of the main problem.**

Task: settle the step `reports/core.md` §7 flagged as least trusted — the assumption that *every* context-free
non-square certificate is two adjacent mirror fans. Core derived only the position constraint
|β| + |γ| = |α| + |δ|, which also admits the nested shape (α↔δ outer, β↔γ inner), and conjectured that the
nested shape might cover part of the §4 residue. Then: reproduce §4's numbers and measure the residue.

Notation as in `core.md`: w = α c β γ d δ, |w| = n = 2m, j = pos(c), m = n/2, row_N = {w : #a(w) = N},
γ(w) ∈ ℕ^N the cyclic gap vector. Scripts: `scripts/r7_nested_{scan,diag,lean,check}.py`.

---

## 0. Summary

| item | status |
|---|---|
| **N1.** The nested shape is a genuine CFG, but it realises the **reflection** pairing j ↔ n+1−j, not the shift pairing j ↔ j+m. Its language is *exactly* the even-length non-palindromes; it accepts 56 of the 64 squares at n = 12. It is **not** a non-square certificate. | [written proof] + [computational, exhaustive n ≤ 10] |
| **N2.** No mixture helps: any set of pumping equalities that *implies* |β|+|γ| = |α|+|δ| must pair each middle block with an outer block, and non-crossing then forces the two adjacent mirror fans about c and d, radii j−1 and m−j. **core.md §2 is correct**; its least-trusted step is now proved. | [written proof] |
| **N3.** core.md §4's diagnosis is **wrong**. The deficit does *not* saturate in the finite-state parameter. Ψ_C reads only the **sign** of o_k; the strictly stronger and still finite-state test "sign(o_k) **and** o_k mod M" cuts the (6,20) residue from 10 947 to 7 684 (C = 2, M = 12) and to 7 364 (C = ∞). | [written proof of finite-stateness] + [computational, exhaustive] |
| **N4.** The genuine geometric floor is **10.6 %**, not 28 %. ≈ 0.106 of primitive words in row_6 have no mismatch position j at which either fan contains two paired a-events, hence admit **no** Lemma-M certificate for any C and any abstraction of o_k. The fraction is flat in n (0.1048, 0.1057, 0.1059, 0.1057, 0.1060 at n = 20…30). | [computational, exhaustive n ≤ 30] |
| **N5.** A sound fan signal outside Lemma M exists (no match in either fan ⇒ γ not 2-periodic), proved for n ≥ 6, but its coverage is 0 at (6,16) and (6,20). So the floor is not obviously beaten by changing the signal. | [written proof] + [computational] |
| **N6.** The nested shape *is* legitimate one level up: in the gap coordinates it is the **diameter chord** {i, i+q}, i.e. the square test, and the mirror fan is the **distance-2 chord**. For 2q = 6 these are exactly the two halves of the crossing obstruction already computed in `context-free/old_campaigns/claude_2026-11-07_to_11-08/campaign/round1/E_constructive.md` §3. | [assessment] + LITERATURE in-repo |
| EQ-2q | **OPEN**, and not reopened from the negative side. |

---

## 1. N1/N2: the classification

### 1.1 Setting

The derivation marks two positions, c at j and d at j+m, with w_j ≠ w_{j+m}, and must *enforce*
pos(d) − pos(c) = |w|/2 for every word it derives. Write the four unmarked blocks α, β, γ, δ (left of c,
the two halves of the middle, right of d). The arithmetic content is one equation,

  |β| + |γ| = |α| + |δ|  ( = m − 1 ),

and the grammar's only means of enforcing it are the length equalities carried by its pumping pairs: a rule
chain A ⇒* u A v contributes |u| = |v| *and* matches position p of u with position |v|+1−p of v (reversal —
a forward match of two blocks is {xx}, not CF).

### 1.2 The three pairings of four blocks

* **adjacent** {α,β}, {γ,δ}: enforces |α| = |β|, |γ| = |δ|. Then pos(d) − pos(c) = |β|+|γ|+1 = |α|+|γ|+1 = m.
  This is the **shift** pairing j ↔ j+m: the classical coPow_2 grammar
  `S → AB, A → xAy | c, B → xBy | d`.
* **nested** {α,δ}, {β,γ}: enforces |α| = |δ|, |β| = |γ|. Then pos(d) = n − |δ| = n+1 − pos(c).
  This is the **reflection** pairing.
* **crossing** {α,γ}, {β,δ}: the spans [α,γ] and [β,δ] interleave (α < β < γ < δ), so no derivation tree
  realises it.

### 1.3 The nested grammar, written down, and what it is

  `S → aSa | aSb | bSa | bSb | M`,  `M → a N b | b N a`,  `N → aNa | aNb | bNa | bNb | ε`.

**Proposition N1.** L(S) = {w : |w| even and w is not a palindrome}.
*Proof.* S derives w = α c β γ d δ with |α| = |δ| = p, |β| = |γ| = s, c ≠ d, over all p, s ≥ 0 with
p + s = m − 1. For fixed n the reachable (p, s) are exactly p ∈ [0, m−1], s = m−1−p, and the two marked
positions are p+1 and n−p. So w ∈ L(S) ⟺ ∃ i ≤ m with w_i ≠ w_{n+1−i} ⟺ w is not a palindrome. ∎
[computational, exhaustive] `r7_nested_check.py`: L(S) = even non-palindromes at n = 2,4,6,8,10 (sizes
2, 12, 56, 240, 992).

**Corollary.** The nested shape is **unsound** as a non-square certificate: `abab` ∈ L(S) is a square, and at
n = 12 the grammar accepts 56 of the 64 squares (`aaaaabaaaaab`, `aaaabbaaaabb`, …). The reason is structural,
not reparable: {|α| = |δ|, |β| = |γ|} does not imply |β|+|γ| = |α|+|δ|; it implies it only on the diagonal
|α| = |β|, where the nested and adjacent shapes coincide (n = 4p+2, j = p+1).

So the nested shape *is* realisable by a genuine CFG, and the pairing it realises is the one for
**non-palindrome**. It carries no information about squares.

### 1.4 No mixture: the adjacent mirror fans are forced

**Proposition N2.** Let the derivation cut α, β, γ, δ into blocks and enforce a set E of equalities
|I_t| = |J_t| (one per pumping pair), with the blocks not in any pair of bounded total length. If E implies
|β|+|γ| = |α|+|δ| identically in the block lengths, then, up to O(1) slack, the middle splits as β' = β'_A β'_D
with α matched to β'_A by reversal about c, and β'_D matched to δ by reversal about d: the two adjacent mirror
fans of `core.md` §2, with centres j and j+m and radii j−1 and m−j.

*Proof.* Give each position x the sign σ(x) = +1 if c < x < d and −1 otherwise, so the target equation is
Σ_x σ(x) = 0. The solution set of E is the cone obtained by giving each pair a free common length (and each
unpaired block a free length). Σσ vanishes identically on that cone iff σ(I_t) + σ(J_t) = 0 for every pair
(each pumped block lies entirely on one side of c and of d, so σ is constant on it) and the unpaired blocks
contribute O(1). Hence **every pair matches a middle block with an outer block**.
Let A be the pairs whose outer block is in α and D those whose outer block is in δ. Take p ∈ A, q ∈ D with
middle blocks X_p, X_q. The spans are [Y_p, X_p] and [X_q, Y_q] with Y_p ⊆ α, Y_q ⊆ δ. If X_q precedes X_p
then min Y_p < min X_q < max X_p < max Y_q, a crossing; so all A-middles precede all D-middles, i.e.
β' = β'_A β'_D. Inside A, pairs (α_i, β'_{A,σ(i)}) have spans with all α-parts left of all β-parts; a
non-reversing σ again produces i < i′ < σ(i) < σ(i′), a crossing; so σ reverses, and since each pair matches
by reversal, the composite map α → β'_A is the global reflection p ↦ 2j − p. Same for D about d. ∎

This closes core.md's least-trusted step: the coverage deficit of §4 is a property of the whole
"annotate coPow_2" family, not of the particular shape chosen. **But the cause core assigned to it is wrong
— see §2.**

---

## 2. N3/N4: what actually causes the deficit

Reproduced first, with core's own script copied unchanged (`r7_nested_scan.py` re-derives the same numbers
independently): at #a = 6, |w| = 20, **10 947 of 38 640** primitive words uncovered at C = 4 and C = 100.
Confirmed, including the whole §4 table.

Core concluded: "Raising C helps, then saturates: the deficit is **not** the finite-state restriction but the
geometry of the two fans … a certificate needs at least two paired a-events inside one fan." Both halves are
wrong as stated.

**(a) The saturation in C is not saturation in finite-state power.** Ψ_C records only sign(o_k) and
[o_k = 0]. A finite control can do strictly better: keep t mod M together with a queue of at most C pending
residues (one per unmatched left a-event), and it computes **o_k mod M** exactly, for every M. So

  Ψ_{C,M} := "imbalance ≤ C and the pair (sign(o_k), o_k mod M) violates Lemma M"

is sound and finite-state. Exhaustive counts of **uncovered primitive words** (`r7_nested_diag.py`):

| #a, \|w\| | Ψ_C (sign, C=∞) | Ψ_{2,12} | Ψ_{∞,12} | exact o (unbounded memory) |
|---|---|---|---|---|
| 6, 12 | 307 | 257 | 257 | 257 |
| 6, 16 | 2 385 | 1 795 | 1 757 | 1 757 |
| 6, 20 | **10 947** | **7 684** | **7 364** | **7 364** |
| 6, 24 | 36 866 | 24 561 | 23 183 | 23 183 |
| 10, 20 | 2 241 | 1 199 | 861 | 861 |

M = 12 already matches unbounded memory in this range, and a *bounded-imbalance* automaton (C = 2) recovers
two thirds of the gap. So the mirror-fan family is substantially larger than `core.md` measured, and the
"saturates ⇒ geometric" inference is invalid.

**(b) The real geometric floor is 10.6 %, not 28 %.** Lemma M's conclusion is vacuous unless some fan, at some
mismatch position, has K = min(#left a, #right a) ≥ 2 (K = 1 gives one offset o_1, which is trivially constant
and has no even index). Let K_max(w) be the largest K over all mismatch positions and both fans. Then
K_max ≤ 1 ⇒ w is uncovered by **every** Lemma-M test, at every C and under every abstraction of o_k.
Exhaustive (`r7_nested_lean.py`, #a = 6):

| \|w\| | primitive | uncovered (exact o) | frac | K_max ≤ 1 | frac |
|---|---|---|---|---|---|
| 12 | 900 | 257 | 0.2856 | 87 | 0.0967 |
| 16 | 7 952 | 1 757 | 0.2210 | 817 | 0.1027 |
| 20 | 38 640 | 7 364 | 0.1906 | 4 051 | 0.1048 |
| 24 | 134 352 | 23 183 | 0.1726 | 14 199 | 0.1057 |
| 26 | 229 944 | 37 968 | 0.1651 | 24 348 | 0.1059 |
| 28 | 376 376 | 60 352 | 0.1604 | 39 768 | 0.1057 |
| 30 | 593 280 | 92 184 | 0.1554 | 62 885 | 0.1060 |

The K_max ≤ 1 fraction is **flat at ≈ 0.106** across n = 20…30, and the exact-o residue descends towards it
(0.191 → 0.155). For #a = 10 the uncovered fraction is 0.0121 (Ψ_C) and 0.0047 (exact o) at |w| = 20 and
falling fast: the obstruction concentrates at q = 3, as it should, since a q-th power of period p = n/q forces
only ≈ q matched reflection events inside the two fans.

**Reading.** ≈ 10.6 % of row_6 is a *hard* floor for the Lemma-M signal and it does not shrink with length;
the other ≈ 5 % of the current residue at n = 30 is soft and is being eaten by better finite-state
abstractions. This is a quantitative barrier for the family, and nothing more: it says nothing about other
context-free certificates, and by `r11_eq2q.md` §3 (¬EQ-2q ⇒ Q not CF) no cheap argument can upgrade it.

---

## 3. N5: a sound fan signal outside Lemma M

**Lemma Z.** Let |w| = n ≥ 6, #a(w) = 2q with q an odd prime, and suppose γ(w) is cyclically 2-periodic, so
w = v^q with p := |v| = n/q (p is even, since n is even and q odd). Fix j with w_j ≠ w_{j+m} and put
r_1 = j−1, r_2 = m−j. Then at least one of the two fans contains a **match**, i.e. a t with
w_{c−t} = w_{c+t}.
*Proof.* w has period p, so w_{c−t} = w_{c+t} whenever p | 2t, i.e. at t = p/2, p, 3p/2, … Since q ≥ 3,
p ≤ n/3, hence p/2 ≤ n/6. Also r_1 + r_2 = m − 1 = n/2 − 1, so max(r_1, r_2) ≥ n/4 − 1/2 ≥ n/6 ≥ p/2 for
n ≥ 6. The larger fan therefore contains t = p/2. ∎

So "no match in either fan" is a sound, 2-state certificate for "γ not 2-periodic", completely outside
Lemma M (it reads b's, not a-events). Its coverage is **0** at (6,16) and (6,20) (96 words at (6,12), 154 at
(10,20)) — over a binary alphabet an all-mismatch fan is exponentially rare. Recorded so that the next agent
does not re-derive it: the floor of §2(b) is not beaten by this signal.

---

## 4. N6: where the nested shape *is* the right object

row_{2q} = b*(ab*)^{2q} is letter-bounded, so by Ginsburg–Spanier (the reduction is `R4/reports/kk.md` L1/L2
and `context-free/.../campaign/round1/A_closure.md`) Q ∩ row_{2q} is CF **iff** the gap-exponent set is a
finite union of linear sets with **stratified** period sets — each period with ≤ 2 nonzero coordinates and no
two supports {i<k}, {j<l} with i<j<k<l. In those coordinates:

* the mirror fan is the family of **distance-2 chords** {i, i+2} — exactly Lemma M's "even index distance",
  which refutes period 2 (the q-th-power case);
* the nested shape is the family of **diameter chords** {i, i+q} — which refutes period q (the square case).

So the nested shape is not noise: it is the other half of the stratification problem, one level up from
positions. For 2q = 6 the interaction of the two families was already computed exhaustively in
`context-free/old_campaigns/claude_2026-11-07_to_11-08/campaign/round1/E_constructive.md` §3: *every* diameter
chord crosses or shares an endpoint with *every* distance-2 chord, no compatible pair exists, and the
uncovered locus is the 4-dimensional A + B (3-periodic + 2-periodic), 420 primitive tuples in [0,5]^6. The
escape found there is a **cone inequality** (a stratified set with ≥ 3 generators and a supporting functional),
not another chord shape.

This is the precise sense in which `core.md`'s retraction of "the arches must cross" is right and incomplete:
L_C avoids the crossing only because Lemma M rides the existing coPow_2 fan instead of adding a second chord
— and the price of riding is exactly the 10.6 % floor of §2(b). The two statements are the same obstruction
seen from the two sides.

**Recommendation.** If row_6 is pursued at all (it should not be, from the negative side), the object to decide
is the finite, decidable stratifiability of E_6, with cone inequalities allowed — not the fan shape.

---

## 5. Status table and least-trusted step

| item | label |
|---|---|
| N1 nested shape = even non-palindromes; unsound for non-square | written proof + exhaustive n ≤ 10 |
| N2 adjacent mirror fans forced (core.md §2 vindicated) | written proof |
| Reproduction of core.md §4 (10 947 of 38 640 at (6,20)) | computational, exhaustive, independent script |
| N3 Ψ_C's sign abstraction is not maximal; Ψ_{C,M} strictly better | written proof (finite-stateness) + exhaustive |
| N4 geometric floor ≈ 0.106 of row_6, flat in n ≤ 30 | computational, exhaustive |
| Lemma Z (match-free fans) | written proof; coverage measured, negligible |
| N6 chord reading of the two shapes | assessment (the E_6 computation it cites is in-repo, not re-run) |

**Least trusted:** Proposition N2's formalisation, not its argument. The sign/flow step assumes the derivation
enforces the offset through *block-length equalities with bounded unpaired slack*; a grammar could in principle
enforce |β|+|γ| = |α|+|δ| through a longer chain of nonterminals whose yields are not single intervals, and I
have not ruled that out other than by the non-crossing property, which is where the whole argument lives. The
conclusion (mirror fans forced) agrees with the position-level fact that nested = reflection, which is proved
outright, so I believe N2 but would not call it airtight.
Second least trusted: the extrapolation of the 0.106 floor beyond n = 30 — it is flat to four lengths, not
proved.

Files: this report; `scripts/r7_nested_scan.py` (uncovered counts, residue classification, non-palindrome and
unsoundness counts, n ≤ 28), `scripts/r7_nested_diag.py` (sign vs mod-M vs exact-o, K_max histogram),
`scripts/r7_nested_lean.py` (exact-o residue and the K_max ≤ 1 floor, n ≤ 30), `scripts/r7_nested_check.py`
(L(S) = even non-palindromes; squares accepted).
