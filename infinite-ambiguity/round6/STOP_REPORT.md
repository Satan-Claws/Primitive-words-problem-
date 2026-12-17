# Round 6 stop report: is Q context-free?

Session 2026-12-17, 08:03–10:35 UTC. One wave, six agents, no gated audit (no candidate claimed an outcome of the task's §1D).
Task: `infiniteambiguityprompt.md`. Approach log: `REGISTRY.md`. Reports: `reports/`. Scripts: `scripts/`.
`R4/` = `../claude_round4-5_2026-11-18/`, `R2/` = `../../polynomial-ambiguity/round2/reports/`.

**The problem is not resolved.** Neither resolution of §3 is proved. No route was unblocked. Everything below is new in this round
unless stated otherwise; every quantitative claim was re-checked independently by the coordinator (`scripts/coord_*.py`), and the
checks caught one false corollary (§5).

## 1. Strongest rigorously proved statements

**(a) Operator U — a sound, context-free decomposition for balanced words** [written proof; soundness exhaustive to n = 24].
`reports/balanced.md` §1, audited in `reports/r7_auditU.md` (no fatal flaw; soundness independently re-tested on **all 2,102,814
non-primitive words of length ≤ 40**, decoded at every minimum rotation, with 0 primitive type words). Cut a balanced cyclic word at the positions where its walk attains the cyclic minimum. The pieces are
excursions a·Dyck·b, the factorisation is unique and canonical, and the number of pieces r ≥ 1 **always** — where `R4/reports/walk.md`'s
T-operator requires Δ ≠ 0 and so does nothing on balanced words. With τ_C(s) = Exc_s for s < C and τ_C(C) = Exc_{≥C}, set
U_C(M) = Cyc(τ_C(M)). Then

> M context-free with M ⊆ Q_C  ⟹  U_C(M) context-free and U_C(M) ⊆ Q.

*Proof.* w = x^p ⟹ Δ(x) = 0 ⟹ the walk is d-periodic ⟹ x is Dyck ⟹ E_{j+s} = E_j ⟹ the type word is a p-th power. ∎
It is **independent of `walk.md` Lemmas 2–3**, and the same argument refines T to a size-typed T_C.
*Correction (r7_auditU):* the first version of this report added "so it does not inherit their audit caveats". That overstated the
point: `R4/reports/audit5.md` CONFIRMED Lemmas 1–3 and its gaps were in the **density** claims (the T^k exponent outline, a constant
typo, G's lower bound checked only by computer). What U actually avoids is that density outline, not a defect in Lemmas 2–3. Exact count [proved; checked m ≤ 8]: #{w ∈ Σ^{2m} : Δ = 0 with r cyclic minima} = (2m/(2m−r))·C(2m−r, m); so
Cyc(a·Dyck·b) ⊆ Q is CF of density ≍ 2ⁿn^{−1/2}, half the balanced slice.
**Effect:** the balanced misses that stopped the previous campaign (2 necklaces at n = 26, 60 at n = 28) are now covered; 30 fresh
misses appear at n = 30, none balanced, all closed by T_8. The documented pattern — each patch closes every length up to a bound,
new misses of a different type appearing just above — continues.

**(b) Prop D (exact repair distance from T to the non-primitive words)** [written proof; exhaustive n ≤ 32, coordinator-verified n ≤ 24].
`reports/cl5prove.md`. With T = {1y0y} and ODD = both letter counts odd,

> dist(T ∩ Σⁿ, NonPrim ∩ ODD ∩ Σⁿ) = q_min(n) − 1, q_min(n) = least odd q ≥ 3 with q | n and n/q even (none iff n = 2^k).

For 6 | n the distance is 2 and the nearest non-primitive words are **exactly** the cubes (1α0α)³ with |α| = n/6 − 1, the two flips
sitting at 2n/3 and 5n/6. This explains the role of R1 of `R4/reports/cl5neg.md`: restricting to ODD is precisely what removes the
distance-1 squares.

**(c) Theorem W (window rigidity on T)** [written proof; exhaustive n ≤ 28]. `reports/cl5prove.md`. Every length-preserving graft at one
nonterminal — equally the interchange lemma and the linear-grammar rectangle — is a single-window transplant of two T-words. If the
result is v^q then q is odd ≥ 3, n/q is even, and with e = n/(2q) the window satisfies | |I| − n/2 | < n/q ≤ n/3 with endpoints pinned
to eZ. **Cor W1:** for n = 2^k no mixing of two T-words is ever non-primitive (coordinator-verified exhaustively at n = 8, 16).

**(d) Theorem C (no combinatorial obstruction to refuting CL5)** [written proof, every length]. `reports/cl5refute.md`. With
M_c(w) = {j : w_j ≠ w_{c−j}} and t_c = |M_c|/2: w = v^q ⇒ q | |M_c| for every axis (Lemma D, the reflection analogue of R2). Hence
C** = {w ∈ ODD : for every odd prime p | m there is an axis c with p ∤ t_c} contains no non-primitive word, and **T ⊆ C**, proved for
every length** by an F_p[Z_n] argument. **Prop NS:** {(a, b) : gcd(a, b) ∈ 2^ℕ} is not semilinear, so by Parikh the count test is not
context-free — killing the hope named in `R4/reports/cl1.md`.

**(e) Theorem C_slice (the h = 1 two-scale Dickson obstruction fails for every n, 210 included)** [written proof; hypothesis verified
exactly for n = 6, 10, 12, 15, 30, 42, 210]. `reports/slice.md`. With A_n = (Σ_p V_{n/p})^⊥ = {f : spec(f) ⊆ {k : gcd(k, n) = 1}} of
dimension φ(n) (coordinator-verified, including dim = 48 at n = 210): for any g and any δ outside Q·proj(g), a stratified cover exists.
With `R4/reports/kk.md` Theorem A (one-scale), **both the one-scale and the h = 1 two-scale routes to a non-CF Kászonyi–Katsura slice
are now closed for every n.**

**(f) Row characterisation and an exponent-uniform certificate** [written proof + computational]. `reports/core.md`. On row_{2q}
(#a = 2q, q an odd prime), w ∈ Q ⟺ w is not a square and the cyclic gap vector is not cyclically 2-periodic (coordinator-verified for
#a = 6 and #a = 10). This yields an explicit CFL L_C of **unbounded ambiguity** with L_C ∩ row_{2q} ⊆ Q for every odd prime q, excluding
the coprime exponents 2 and q in one derivation uniformly in q. Its completeness fails and saturates (10,947 of 38,640 primitive words
uncovered at #a = 6, |w| = 20).

## 2. The exact remaining gap

All four negative mechanisms stalled at the same wall, which this round can now state precisely.

> **Gap Lemma (length-changing surgery on T).** There is a constant-free statement to prove: for every context-free G with
> T ⊆ L(G), some w ∈ T admits a pumping decomposition w = αβγδε, βδ ≠ ε, whose pumped image αβ^iγδ^iε (i ≠ 1, so of length n′ ≠ n) is a
> proper power. Equivalently: drop the words "length-preserving" from Theorem W.

Notation: Σ = {0, 1} here, T = {1y0y : y ∈ Σ*}, NonPrim = {v^q : q ≥ 2}; "pumping decomposition" is the ordinary Bar-Hillel one for a
fixed grammar of L(G); a word is a *proper power* if it equals v^q for some q ≥ 2.

**Why this is the gap, not a restatement.** Theorem W settles every *length-preserving* surgery: the window must be central to within
n/3 and its endpoints lie on the lattice eZ, and for n = 2^k no such surgery ever produces a power. Prop D shows the targets are a
2^{−n/3+o(n)} fraction of T, so no 1/poly-density pigeonhole (interchange, rectangles) can reach them. Theorem C shows the obstruction is
not combinatorial: a sound covering certificate for T exists. What remains untouched is pumping that changes the length, where q need
not divide the original n — the one place where the spine-pair mechanism of Theorem ET could still bite.

**Strength.** The Gap Lemma is CL5, hence **strictly stronger** than "Q is not context-free" (CL5 ⇒ CL4 ⇒ Q not CF, via φ: 0 ↦ ab,
1 ↦ aab; `R4/reports/cl1.md` P3). It is therefore sufficient but not necessary.

**Why the alternatives are no easier.** ¬EQ-2q ⇒ Q not CF (`reports/core.md` §6), so row-2q is not a sub-lemma. The bridge from the fold
set to all grammars is equivalent to the whole problem (`R2/r17_bridge.md`). A CF subset of Q meeting every conjugacy class exists iff Q
is CF (prompt §4.4, already known).

## 3. Registry of approach families

See `REGISTRY.md` for the full entries. In brief:

| Family | Mechanism | Outcome | Where it stalled |
|---|---|---|---|
| Partner principle beyond extremal runs | one pumped quantity, one partner interval | **closed** | Q is surgery-robust; ET needs a fragile predicate. Lemma A collapses "near two exponents at once" into J, making the target stronger than CL4 |
| CL5, negative | ET spine pairs instead of Ogden marks | **not proved**; Prop D, Thm W extracted | Under T ⊆ L ⊆ Q a subtree swap yields an arbitrary word of L, so no piece-length bound exists and disjoint-V pairs never appear |
| CL5, affirmative | reflection / fold mismatch counts | **not refuted**; class **closed** | The covering certificate exists and is sound (Thm C) but provably not CF (Prop NS) |
| Balanced gcd ≥ 2 core | completeness + power exclusion on row_{2q} | EQ-2q **open** | Completeness of the mirror-fan certificate saturates; geometric, not arithmetic |
| KK slices | two-scale (flag) Dickson obstruction | **closed for h = 1, every n** | Stratified covers exist for every δ outside a measure-zero direction; soundness of the criterion itself unproved |
| Balanced construction | canonical decomposition of balanced words | **operator U**; no resolution | New misses reappear one length above each patch (n = 30) |

## 4. Witness families and counterexamples

- Nearest non-primitive words to T, for 6 | n: exactly the cubes (1α0α)³, |α| = n/6 − 1, at distance 2, flips at 2n/3 and 5n/6.
- For n = 2^k there is no non-primitive word in ODD at all, so T is unreachable there by any surgery.
- Balanced misses: n = 26 and 28 now covered; 30 misses at n = 30 (|Δ| ∈ {2, 6}, level-1 type word `bb`), all closed by T_8.
- {(a, b) : gcd(a, b) ∈ 2^ℕ} meets b = a/2 in {(2^{k+1}, 2^k)}: not semilinear, so no CF coprimality-style count test.
- Counterexamples to Cor W2 as published by the agent: see §5.

## 5. Corrections made this round

1. **Cor W2 was false as stated** (found by the coordinator's independent check, `scripts/coord_w2_check.py`). It claimed a transplant
   window outside (n/6, 2n/3) can never produce a power. Counterexamples sit exactly on the upper endpoint: at n = 12,
   w₁ = 101000001000, w₂ = 100010000010, I = [0, 8) gives (1000)³ (4 such pairs); at n = 18, I = [0, 12) gives (100000)³ (16 such pairs).
   The correct band, from Theorem W's own inequality with q ≥ 3, is **(n/6, 5n/6)**, which has 0 violations. Theorem W and Cor W1 stand.
2. **"Arches must cross"** (`R2/r10_2q.md` §3, `R2/r11_eq2q.md` §4) is false in general.
3. **The gcd heuristic for balanced words** is weakened: B = {#a = #b} has gcd E ≥ 2 at every length 2p^k, so "balanced" alone does not
   secure coprime interaction at every length.
4. **One result was reported as new but is already known:** "a CF L ⊆ Q meeting every primitive conjugacy class ⟺ Q is CF" is prompt §4.4,
   proved in `OC/campaign/round1/E_constructive.md` Lemma 0. Its corollary for rotation-closed L is the genuine refinement.
5. **Filing:** the `core` agent overwrote `reports/slice.md`; the slice report was recovered from the task transcript and both are intact.

## 6. What the next round should not do

- Do not pursue row-2q, the fold-to-all-grammars bridge, or "a CF subset of Q meeting every class" as if they were sub-lemmas: each is
  equivalent to or stronger than the full problem.
- Do not revisit one-scale or h = 1 two-scale KK obstructions, reflection-count certificates for CL5, or ET beyond extremal runs.
- Testing a construction only to larger lengths is not progress; the miss pattern has now repeated across four campaigns.
