# Round 6 registry: is Q context-free?

Started 2026-12-17 08:05 UTC. Task: `infiniteambiguityprompt.md`. Reports: `reports/`, scripts: `scripts/`.
Prefixes: `R4/` = `../claude_round4-5_2026-11-18/`, `R2/` = `../../polynomial-ambiguity/round2/reports/`.

**Inputs from the polynomial campaign that survive at any ambiguity:** Theorem ET (`R2/r20_dense.md` §2, audited), Lemma FR (`R2/r17_gword.md`),
Prop NR (`R2/r17_bridge.md` §1). T8_unamb and T8_poly do not cover exponential ambiguity, so they are background only.
Theorem NG (`R2/r20_region.md` §3, given (PR), numerical) is used only as a filter: a forcing step should use L(G) ∩ powers = ∅.

## Wave 1
| Task | Side | Mechanism (one line) | Report | Status |
|---|---|---|---|---|
| A cl5prove | negative | CL5 with short-run witnesses and spine pairs (V/U split as in ET), not marks | `reports/cl5prove.md` | **done: CL5 not proved; Prop D, Thm W** |
| B cl5refute | affirmative | CF superset of T avoiding odd powers, via bounded grammar/SAT search and fold certificates | `reports/cl5refute.md` | **done: CL5 not refuted; reflection class closed** |
| C core | negative | completeness on balanced gcd ≥ 2 words plus power exclusion, any ambiguity | `reports/core.md` | running |
| D slice | negative | two-scale (flag) obstruction, or three-prime unbounded slices | `reports/slice.md` | running |
| E partner | negative | partner principle of ET extended beyond extremal runs | `reports/partner.md` | **done: route closed** |
| F balanced | affirmative | CF certificate for balanced words; the 𝒰 misses at 26 and 28 | `reports/balanced.md` | **done: new operator U; misses at 26, 28 closed** |

## Results

### E partner (done, wave 1) — the ET extension route is CLOSED
1. **Aim:** extend Theorem ET (one partner per pumped quantity) to constrain every CF L ⊆ Q at any ambiguity.
2. **Proved:**
   - **Lemma A** [written proof; exhaustive n ≤ 18]. For n = 6r, if d(w, square) ≤ d₁ and d(w, cube) ≤ d₂ then w agrees with an
     r-periodic word off ≤ d₁ + 2d₂ classes mod r, so d(w, u⁶) ≤ 3(d₁ + 2d₂). Fine–Wilf graph with steps 3r, 2r; each class is a
     connected 6-vertex graph. Generalises to p, q with n/p + n/q ≤ n.
     *Coordinator check (independent, bitmask brute force, `scripts/coord_lemmaA_check.py`): for d₁ = d₂ = 1 and n = 6, 12, 18, 24, 30,
     every one of the 12/48/144/384/960 words at distance exactly 1 from a square and from a cube is at distance 1 from a 6th power
     (0 exceptions). Confirms the stated d₁ = d₂ = 1 case.*
   - **Lemma C (window lemma)** [proof for per(x) = per(y) and for q − p ≥ |I|; exhaustive n ≤ 16]. Two distinct non-primitive words of
     equal length differing only inside one interval I have |I| ≥ min period. Sharpens Lemma W of `R4/reports/f2.md`.
   - **Prop D.** ET needs a *fragile* ambient predicate (one short surgery leaves it); Q is robust, so ET's Claim 1 reverses.
   - UniqMax ⊆ LeadMax_a, so ET already covers it.
3. **Why the route is closed:** "close to two exponents at once" is a *subfamily* of J = {a·u·u} [computational, n ≤ 43: every primitive
   member of the n = 6r+1 insertion version is a 1-insertion into u⁶, or one of 2n insertions into (ab)^{3r}/(ba)^{3r}]. So the target
   statement is **strictly stronger than CL4**, not weaker, and short-window surgery against Q is impossible by Lemma C.
4. **Least-trusted step (agent's own):** Lemma C in the band 0 < q − p < |I| (computational only).
5. **Not done:** UMR_cyc, unique-factor certificates (still open from `R2/r20_dense.md`).

### F balanced (done, wave 1) — operator U, the Δ = 0 counterpart of the T-operator
1. **Aim:** a sound CF certificate for balanced primitive words; close the 𝒰 misses at n = 26, 28.
2. **Proved:**
   - **Operator U** [written proof: sound and CF]. Cut a balanced cyclic word at the positions where its walk attains the cyclic
     minimum. The pieces are excursions a·Dyck·b, the factorisation is unique and canonical, and the number of pieces r ≥ 1 always,
     whereas walk.md's T needs Δ ≠ 0. With τ_C(s) = Exc_s for s < C and τ_C(C) = Exc_{≥C}, put U_C(M) = Cyc(τ_C(M)).
     Then M CF, M ⊆ Q_C ⟹ U_C(M) CF and ⊆ Q. Proof: w = x^p ⟹ Δ(x) = 0 ⟹ the walk is d-periodic ⟹ x is Dyck ⟹ E_{j+s} = E_j ⟹ the
     type word is a p-th power. **Independent of walk.md Lemmas 2–3** (so it does not inherit their audit caveats). The same argument
     refines T to a size-typed T_C.
   - **Count** [written proof; checked m ≤ 7]: #{w ∈ Σ^{2m} : Δ = 0 with r cyclic minima} = (2m/(2m−r))·C(2m−r, m).
     In particular Cyc(a·Dyck·b) ⊆ Q is CF with density ≍ 2ⁿn^{−1/2}, i.e. half the balanced slice; U_8 covers 0.93–0.98 of it.
     *Coordinator check (independent, `scripts/coord_U_check.py`): the identity matches the exact r-profile for every m ≤ 8, and every
     balanced word with r = 1 is primitive for all n ≤ 18 (25,740 words at n = 18, 0 non-primitive). Both claims confirmed.*
3. **Computational:** soundness exhaustive to n = 24 (T_8, U_8 to 20). A mixed depth-2 T/U tower over BASE has **0 misses at
   n = 26, 27, 28, 29**, closing builder3's 2 + 60 balanced misses; at n = 30 it misses 30 necklaces, none balanced
   (|Δ| ∈ {2, 6}, level-1 type word `bb`), all of them closed by T_8. The pattern of `R4/reports/builder3.md` §3 therefore continues:
   each patch closes every length up to some bound and new misses appear just above it, changing type.
4. **Already known, not new** (flagged by the coordinator): §3 of the report, "a CF L ⊆ Q meeting every primitive conjugacy class ⟺ Q is
   CF", is prompt §4.4 / §5.3, proved in `OC/campaign/round1/E_constructive.md` Lemma 0. The useful refinement is its corollary: for a
   **rotation-closed** L (all families here are), covering every class at length n forces L_n = Q_n exactly, so positive density is
   neither necessary nor sufficient for coverage.
5. **Least-trusted (agent's own):** the §5 "loop, not convergence" assessment, and MT_k density → 0, which rests on outlines in
   `R4/reports/walk.md` §3 and `R4/reports/builder2.md`.
6. **Status:** no resolution. The construction side still has no CF subset of Q covering every class at all lengths.

### A cl5prove (done, wave 1) — CL5 NOT proved; the ET spine mechanism does not transfer
1. **Proved:**
   - **Prop D (repair distance)** [written proof; exhaustive n ≤ 32]. dist(T ∩ Σⁿ, NonPrim ∩ ODD ∩ Σⁿ) = q_min(n) − 1, where q_min is the
     least odd q ≥ 3 with q | n and n/q even (none iff n = 2^k). For 6 | n the distance is 2 and the nearest non-primitive words are
     **exactly** the cubes (1α0α)³ with |α| = n/6 − 1, at distance 2 from 1(α0α1α)0(α0α1α); the two flips sit at 2n/3 and 5n/6, both in
     the second copy, n/6 apart, and preserve letter counts. So R1 (restricting to ODD) is precisely what removes the distance-1 squares.
     *Coordinator check (independent, `scripts/coord_cl5_check.py`): the distance equals q_min − 1 for every even n ≤ 24; at n = 8, 16
     the target set is empty as predicted; for n = 6, 12, 18, 24 the witness set is exactly {(1α0α)³}. Confirmed.*
   - **Theorem W (window rigidity)** [written proof; exhaustive n ≤ 28]. Every length-preserving graft at one nonterminal — equally the
     interchange lemma and the linear-grammar rectangle — is a single-window transplant P = w₁|_{Iᶜ} ⊕ w₂|_I of two T-words. If P = v^q is
     non-primitive then q is odd ≥ 3, n/q is even, and with e = n/(2q) the set B = {r < 2q : re ∈ I} splits every pair {r, r+q}, r ≠ 0.
     Hence |B| ∈ {q−1, q, q+1}, **| |I| − n/2 | < n/q ≤ n/3**, and the endpoints are pinned to eZ.
   - **Cor W1:** for n = 2^k no mixing of two T-words is ever non-primitive. *Coordinator check: exhaustive over all pairs and all windows
     at n = 8 and n = 16 — 0 non-primitive transplants. Confirmed.*
2. **CORRECTION (coordinator, `scripts/coord_w2_check.py`).** **Cor W2 as stated is FALSE.** It claims a window length outside
   (n/6, 2n/3) can never produce a power; the correct band from Theorem W's own inequality | |I| − n/2 | < n/q with q ≥ 3 is
   **(n/6, 5n/6)**. Counterexamples at the endpoint |I| = 2n/3, found exhaustively:
   - n = 12: w₁ = 101000001000, w₂ = 100010000010, I = [0, 8) ⇒ P = 100010001000 = (1000)³ (4 such pairs).
   - n = 18: w₁ = 100100000000100000, w₂ = 100000100000000100, I = [0, 12) ⇒ P = (100000)³ (16 such pairs).
   With the band (n/6, 5n/6) there are **0 violations** at n = 12 and n = 18. Theorem W itself and Cor W1 are unaffected; only the
   corollary's arithmetic was wrong. Observed window lengths: 3–8 at n = 12, 4–12 at n = 18.
3. **Exact gap:** ET's Claim 1 (short pieces) needs a *fragile* local certificate. Under T ⊆ L ⊆ Q, replacing a subtree yields an
   arbitrary word of L, so the spine carries no piece-length bound and the disjoint-V pairs never appear. T has a single defect pair
   {0, m}: the one-partner class listed OPEN in `R2/r20_dense.md` §3. Density side: T-words within distance 2 of a power are a
   2^{−n/3+o(n)} fraction, so no 1/poly-density pigeonhole (interchange, rectangles) reaches them.
4. **Untouched:** Theorem W covers only *length-preserving* surgery. Length-changing pumping (q need not divide n) is where spine pairs
   could still bite — the agent's own least-trusted point.

### B cl5refute (done, wave 1) — CL5 NOT refuted; the reflection-count construction class is CLOSED
Notation: n = 2m, axis c ∈ Z_n, M_c(w) = {j : w_j ≠ w_{c−j}}, t_c = |M_c|/2 (fold mismatch count, visible to a linear grammar).
1. **Proved:**
   - **Lemma D** [written proof; brute force n ≤ 18]. w = v^q ⇒ q | |M_c| for **every** axis, since M_c is a union of residue classes
     mod |v|. This is the reflection analogue of R2 (`R4/reports/cl5neg.md`), which only had factor counts. Hence
     C** = {w ∈ ODD : for every odd prime p | m there is an axis c with p ∤ t_c} contains no non-primitive word.
     *Coordinator check (independent, `scripts/coord_refute_check.py`): 0 violations over all (word, exponent) pairs for every even
     n ≤ 16. Confirmed.*
   - **Theorem C** [written proof, every length]. T ⊆ C**. With E = Σ(−1)^{w_j}x^j ∈ F_p[Z_n]: for w = 1y0y, E = (1+x^m)F + 2x^m, so
     E² = 2(1+x^m)(F² + 2F) + 4; if E² = 0 then multiplying by 1 − x^m gives 4 = 4x^m, false. Since |M_c| = (n − A_c)/2 with A = E²,
     some axis has p ∤ t_c. **So no combinatorial obstruction blocks a refutation of CL5 by this route** — the barrier is purely that
     the test is not context-free.
     *Coordinator check: 0 failures over all T-words for every n ≤ 22 with m having an odd prime factor. Confirmed.*
   - **Theorem F** [written proof]. Any "∃ anchor: q-homogeneous statistics mod M + bounded windows at anchor and antipode" class
     (covering |M_c|, ρ_t, #_δ) is closed under w ↦ w^{2M+1}. Extends `R4/reports/cl1.md` Theorem 9 from windows to folds.
   - **Prop NS** [written proof]. {(a, b) : gcd(a, b) ∈ 2^ℕ} is not semilinear (intersect with b = a/2), so by Parikh the count test is
     not CF. This kills the hope named in `R4/reports/cl1.md`: a CF test of gcd(s, K) = 1 for unbounded reflection count.
2. **Least trusted (agent's own):** the single-axis coverage claim ∃c : gcd(m, t_c) ∈ 2^ℕ (computational only; exhaustive |y| ≤ 16,
   random to n = 2310).
3. **Still open:** non-Parikh regular conditions on one fold.
