# r8 "slice": the unbounded slice R6 — exact block form, and the unique all-crossing core

**No non-CF slice proved, no CF grammar found.** The output is (i) a *proved* exact block form of
Q ∩ R6 that replaces the word-level square/cube tests by six componentwise block equalities,
(ii) **Lemma X**, a two-line proof that in R6 no square-certificate and cube-certificate are ever
both non-crossing *and* block-disjoint, (iii) **Theorem H**, the identification of the *unique*
equality pattern — `x x y x y y` — for which no non-crossing certificate pair exists at all, with a
written primitivity proof and an exhaustive position-level verification, and (iv) a proof that
everything outside a sparse core of Q ∩ R6 is context-free, the core being cut out by the
Kászonyi–Katsura set E_6 on the block-length vector.

Scripts: `scripts/r8_slice_verify.py` (832,046 words of R6, ≈ 3 min, one core),
`scripts/r8_slice_pairs.py` (all 203 set partitions, instant), `scripts/r8_slice_arcs.py` (instant).

## 0. Which direction, and why — [assessment]

I took **(b), the unbounded regular R**, and rejected (a) after reading `reports/slice.md` §2: the
h ≥ 2 two-scale layer sits on top of a criterion whose *soundness is unproved* (the integral,
sign-controlled compensation at the second scale). Computing dimensions at n = 210 or 2310 for a
test that is not known to be a valid non-CF test cannot settle anything; and `slice.md` §5 already
shows the surviving region needs a corank-ω(n) non-crossing chord family, i.e. strictly more linear
algebra on top of an unsound base. Direction (b) has a concrete, already-reduced target
(`R4/reports/uniform.md` §3, R6) and no such defect.

Notation. D := a(ab⁺)⁺, R6 := D⁶ = (a(ab⁺)⁺)⁶ (regular, unbounded). gcd E(R6) = 1
(`uniform.md` Lemma 3.1), so the gcd barrier of `uniform.md` Prop 2.1 provably does not apply: this
is the required coprime interaction, exponents 2 and 3.

## 1. Exact block form of Q ∩ R6 — [written proof; exhaustive to |w| = 30]

**Lemma B (block marking).** For w = z₁⋯z₆ ∈ R6 the factor `aa` occurs cyclically exactly six times,
at the six block starts.
*Proof.* z = a(ab^{m₁})⋯(ab^{m_k}), k ≥ 1, m_j ≥ 1. Inside z the letters a sit at 0, 1 and at the start
of each ab^{m_j}, j ≥ 2; the latter are preceded by b (m_{j−1} ≥ 1) and followed by b, so the only `aa`
inside z is at 0. Each z ends in b, so no `aa` is created at a block join, nor cyclically (w ends in b,
starts with a). ∎

**Theorem B1 [written proof].** For w = z₁⋯z₆ ∈ R6,

  w ∈ Q  ⟺  ¬(z₁ = z₄ ∧ z₂ = z₅ ∧ z₃ = z₆)  ∧  ¬(z₁ = z₃ = z₅ ∧ z₂ = z₄ = z₆).

*Proof.* If w = v^k with v primitive then the cyclic `aa`-count multiplies: 6 = k·c(v) with c(v) ≥ 1,
so k ∈ {2, 3, 6}. A k-th power is invariant under the cyclic shift by n/k, which must permute the six
`aa`-positions of Lemma B, hence rotate the cyclic gap sequence (|z₁|,…,|z₆|) by 6/k. For k = 2 the
shift sends block start i to block start i+3, so v = z₁z₂z₃ and w = v² ⟺ z_i = z_{i+3} (i = 1,2,3).
For k = 3 it sends i to i+2, so v = z₁z₂ and w = v³ ⟺ z₁ = z₃ = z₅, z₂ = z₄ = z₆. A 6-th power is a
square, already covered. ∎
*(This upgrades `uniform.md` Lemma 3.1 from the word equalities z₁z₂z₃ ≠ z₄z₅z₆, ¬(z₁z₂ = z₃z₄ = z₅z₆)
to componentwise block equalities — the step that makes the certificate geometry visible.)*

**Check [computational].** `r8_slice_verify.py`: all **832,046** words of R6 with |w| ≤ 30, **0**
mismatches; root exponents observed exactly {2, 3, 6}.

So, writing S := {z₁=z₄, z₂=z₅, z₃=z₆} and C := {z₁=z₃=z₅, z₂=z₄=z₆},
**Q ∩ R6 = R6 ∖ (S ∪ C)**: a word is admitted by a *square pair* (i, i+3), i ∈ {1,2,3}, with
z_i ≠ z_{i+3}, **and** a *cube pair* (j, j+2), j ∈ {1,2,3,4}, with z_j ≠ z_{j+2}.

## 2. Lemma X: square pairs and cube pairs are never compatible — [written proof]

**Lemma X.** For every i ∈ {1,2,3} and j ∈ {1,2,3,4} the index intervals [i, i+3] and [j, j+2] are
neither disjoint nor strictly nested; they cross or share a block index.
*Proof.* Disjoint needs j+2 < i (impossible: j+2 ≥ 3 ≥ i) or j > i+3 (impossible: j ≤ 4 ≤ i+3).
Strict nesting needs i < j and j+2 < i+3, i.e. j > i and j < i+1; or j < i and i+3 < j+2, i.e.
i < j−1 < j. Both are contradictions. ∎

Consequence: **no** pushdown certificate scheme for Q ∩ R6 can pair a square mismatch with a cube
mismatch in two block-disjoint non-crossing arcs. Every scheme must reuse a block.

## 3. Theorem H: the unique all-crossing pattern — [computational (exhaustive) + written proof]

Enumerating all 203 set partitions of {1,…,6} (`r8_slice_pairs.py`), 197 are realised in Q ∩ R6.
For **0** of them is there a disjoint non-crossing (square-pair, cube-pair) combination — Lemma X.
For exactly **one** there is no non-crossing combination *at all*, not even one sharing a block:

  **z = (x, x, y, x, y, y), x ≠ y**, with square pairs {(2,5)} and cube pairs {(1,3), (4,6)};
  (2,5) crosses (1,3) and crosses (4,6).

**Theorem H [written proof].** For all x, y ∈ D with x ≠ y, w := x x y x y y ∈ Q ∩ R6.
*Proof.* By Theorem B1: S would force z₂ = z₅, i.e. x = y; C would force z₁ = z₃, i.e. x = y. ∎
(No pumping is used, so no Fine–Wilf bound is needed; primitivity is proved, not asserted, through the
exact `aa`-count of Lemma B. Exponent 0 and conjugacy across block boundaries do not arise because the
block decomposition is canonical by Lemma B, and the k-th-power shift argument of Theorem B1 is cyclic,
hence already quotients by conjugacy.)

**Theorem H′ (position level) [written proof; exhaustive for m ≤ 9].** Let |x| = |y| = m, n = 6m.
Then w[i] ≠ w[i+n/2] exactly for i ∈ [m, 2m) with x[i−m] ≠ y[i−m], and w[j] ≠ w[j+n/3] exactly for
j ∈ [0,m) ∪ [3m, 4m) with x[·] ≠ y[·]. For any such i = m+p and j = p′ or j = 3m+p″,

  p′ < m+p < 2m+p′ < 4m+p   and   m+p < 3m+p″ < 4m+p < 5m+p″,

so the square arc (i, i+n/2) and the cube arc (j, j+n/3) **interleave in every case**. ∎
`r8_slice_arcs.py` confirms this on all 240 words with 3 ≤ m ≤ 9: 0 non-crossing pairs, 0 words
missing a certificate.

**H is the first explicit family on an unbounded slice where the square and cube obstructions provably
cannot be separated.** Note the length degree of freedom is also killed: |x| = |y| makes every block
length equal, so no *length* inequality is available either.

## 4. Everything outside a sparse core is context-free — [written proof]

Let ℓ(w) = (|z₁|,…,|z₆|). S ⊆ {ℓ ∈ V₃} and C ⊆ {ℓ ∈ V₂}, where V_d = {ℓ : ℓ_i = ℓ_{i+d}} in the
notation of `reports/slice.md`. Hence

  **R6 ∩ {w : ℓ(w) ∈ E₆} ⊆ Q ∩ R6**,  E₆ = N⁶ ∖ (V₃ ∪ V₂) the Kászonyi–Katsura set for n = 6.

E₆ is stratified semilinear (ω(6) = 2; KK, `R4/reports/kk.md`). For a stratified period set the
coordinate pairings are non-crossing, the block boundaries of R6 are detected deterministically
(Lemma B), and the block contents are unconstrained inside the regular set D; so a single PDA checks
ℓ(w) ∈ E₆ with one stack. Therefore **that sublanguage is CF**, and

  Q ∩ R6  =  (CF part)  ⊎  **core**,  core := {w ∈ Q ∩ R6 : ℓ(w) ∈ V₂ ∪ V₃}.

**Census [computational].** Of the 831,582 words of Q ∩ R6 with |w| ≤ 30, **828,672** are in the CF
part and only **2,910** (0.35 %) in the core. The hard family H of §3 lies in the core (ℓ ∈ V₃).

This is the exact analogue, on an unbounded slice, of "everything is about E_n ∩ W_n" in `kk.md`: the
block-length shadow of R6 is *literally* the n = 6 KK slice, and the only difficulty left is the fibre
over its two excluded subspaces.

## 5. Why I did not get a non-CF proof, and what blocks it — [assessment]

Lemma X + Theorem H′ kill the *design space of two-certificate schemes*, not the language. A CFG need
not verify a certificate pair. The genuine obstruction to converting §3 into a theorem is that
**Q ∩ R6 is co-sparse** (99.94 % of R6 at |w| ≤ 30): pumping, Ogden and the interchange lemma all
prove non-CF-ness by driving words *out* of the language, and here the complement S ∪ C is
exponentially thin, so a pumped or interchanged word is essentially never a power. This is the same
wall as `context-free/reports/finiteindex.md` §0 and is structural, not a failure of effort: for an
*unbounded* regular R, Q ∩ R is always co-sparse (powers are sparse in any regular language of
exponential growth), while for a *bounded* R, Ginsburg applies but R6's bounded sub-slices are CF —
fixing c sub-blocks per z_i gives N = 6(c+1) blocks and only V_{N/2}, V_{N/3} are excluded, which for
rad(N) | 6 is exactly the two-prime KK slice, CF. **So inside R6 there is no bounded witness and no
pumping witness; a proof must be of Ginsburg/counting type on an unbounded slice, which has no
available machinery.** [assessment]

**New target noted, not pursued (weaker than Q_210 non-CF).** Q ∩ (ab⁺)\* — the union of *all* KK
slices — is an unbounded regular slice; Q_n non-CF for any n implies it is non-CF, and it implies Q is
not CF. A fixed grammar must induce, for every n, a stratified cover of E_n obtained from the product
with the 2n-state DFA; a lower bound on the number of stratified pieces needed for E_n that beats that
grammar-induced bound would settle it. I did **not** establish the grammar-side bound (the number of
skeleton-induced linear pieces may be exponential in n), so this is a mechanism, not a route yet.

## 6. Registry entry

1. **Aim:** an explicit regular R with Q ∩ R not CF; route = unbounded slice R6 = (a(ab⁺)⁺)⁶,
   direction (b), chosen because the h ≥ 2 layer of `reports/slice.md` rests on a criterion whose
   soundness is unproved.
2. **Strongest proved:** Lemma B and **Theorem B1** (exact componentwise block form of Q ∩ R6,
   exhaustively checked on all 832,046 words of length ≤ 30); **Lemma X** (no square pair and cube
   pair are ever disjoint and non-crossing); **Theorem H / H′** (the family x x y x y y with |x| = |y|
   is in Q ∩ R6 and admits *only* crossing certificate pairs — the unique such equality pattern among
   all 197); **§4** (R6 ∩ {ℓ ∈ E₆} is CF, so Q ∩ R6 ∖ core is CF, core 0.35 % at |w| ≤ 30).
3. **Missing steps (precise):** (i) a lower-bound technique for a co-sparse unbounded language —
   pumping/Ogden/interchange provably cannot do it here; (ii) conversely, a CF grammar for the core
   (§4) would prove Q ∩ R6 CF and push the problem to ≥ 3 primes, as `uniform.md` §6 asks.
4. **Counterexamples:** none to earlier claims. Note §4 *refutes the hope* that R6 is uniformly hard:
   all but a 0.35 % core is CF for an elementary reason.
5. **Relation to "Q not CF":** Q ∩ R6 not CF ⟹ Q not CF; strictly stronger than needed.
6. **What would reopen:** either a non-stratification proof for the core's length-fibre structure, or
   a grammar for the core.
7. **Least-trusted step:** §4's claim that a *stratified* decomposition of E₆ transfers to R6 with
   **word-valued** blocks. I argue it because stratified periods pair coordinates non-crossingly and
   the block contents are free inside the regular set D, but I did not write the grammar out or test
   it, and the transfer from unary coordinates to variable-content blocks is exactly the step that
   went wrong in earlier rounds. Theorems B1, X, H, H′ do not depend on it.
