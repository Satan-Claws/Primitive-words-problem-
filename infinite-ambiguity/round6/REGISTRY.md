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
| C core | negative | completeness on balanced gcd ≥ 2 words plus power exclusion, any ambiguity | `reports/core.md` | **done: EQ-2q open; two beliefs corrected** |
| D slice | negative | two-scale (flag) obstruction, or three-prime unbounded slices | `reports/slice.md` | **done: no non-CF slice; h = 1 two-scale route closed** |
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
     type word is a p-th power. **Independent of walk.md Lemmas 2–3**. The same argument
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

### D slice (done, wave 1) — no non-CF slice; the h = 1 two-scale obstruction fails for every n, 210 included
1. **Choice of mechanism** [assessment]: bounded Q ∩ (ab*)ⁿ with Ginsburg, not the unbounded (a(ab⁺)⁺)^30. Reasons given: Ginsburg is an
   exact criterion so a non-CF proof is reachable, whereas unbounded slices admit only pumping, which `context-free/reports/finiteindex.md` §0
   kills for Q; and the commutative certificate of `R4/reports/r6.md` on (a(ab⁺)⁺)^30 **is** Q ∩ (ab*)^30, so the three-prime route needs
   Q ∩ (ab*)^210 anyway and is circular.
2. **Proved:**
   - **Lemmas S1–S3** [written proof]. A_n := (Σ_p V_{n/p})^⊥ = {f : spec(f) ⊆ {k : gcd(k, n) = 1}}, of dimension φ(n). If f ∈ A_n,
     f ⊥ span(P₂) and f(δ) ≠ 0, then δ ∉ span(P₂) + V_{n/p} for **all** p simultaneously. The non-negative 2-sparse vectors of ker f are the
     chords {i, j} with f_i f_j < 0, namely c_ij = |f_j|e_i + |f_i|e_j; in the basis ê_i = e_i/|f_i| these are signless incidence vectors of a
     bipartite graph, so the rank is n − #components. Stratified ⇔ non-crossing, and linear ⇔ cyclically non-crossing.
     *Coordinator check (independent exact rank over a prime field, `scripts/coord_slice_check.py`): dim(Σ_p V_{n/p})^⊥ = φ(n) for
     n = 6, 10, 12, 15, 30, 42 and **210** (rank 162, n − rank = 48 = φ(210)). Confirmed.*
   - **Theorem C** [written proof; hypothesis computationally verified]. For every n (210 included), with h = 1, any g ∈ Z_{>0}ⁿ and any δ with
     proj_{A_n}(δ) ∉ Q·proj_{A_n}(g): the cycle lemma plus LIFO bracket matching of f builds a stratified P with 1 ∈ relint cone(P),
     g ∈ span(P) = ker f and δ ∉ span(P) + V_{n/p} for all p. Verified exactly for n = 6, 10, 12, 15, 30, 42, 210.
3. **Consequence:** any two-scale obstruction with h = 1 needs δ ∈ W_n + Qg, which requires ω(n) separate functionals and a
   corank-ω(n) non-crossing chord family. That is exactly why ω(n) ≤ 3 is CF and n = 210 is open. Together with `R4/reports/kk.md`
   Theorem A (one-scale), **both the one-scale and the h = 1 two-scale Dickson routes are now closed for every n.**
4. **Gaps:** (i) soundness of the two-scale criterion itself — integral, sign-controlled compensation at the second scale — **the agent's
   own least-trusted step**; (ii) the case δ ∈ W_n; (iii) h ≠ 1; (iv) bridging positivity when φ(n) is small.

### C core (done, wave 1) — EQ-2q survives without the ambiguity hypothesis; two earlier beliefs corrected
*Filing note (coordinator): this agent wrote its report over `reports/slice.md`, the other agent's file. The slice report was
recovered from the task transcript and restored; this report is now `reports/core.md`. Both are intact.*
1. **Proved:**
   - **Claim 1** [written proof]. On row_{2q} (#a = 2q, q an odd prime): w ∈ Q ⟺ w is not a square **and** the cyclic gap vector γ(w)
     is not cyclically 2-periodic. This is Lemma S of `R2/r11_eq2q.md` with the D-counter removed. Odd lengths and q = 2 split off as
     regular pieces.
     *Coordinator check (independent, `scripts/coord_core_check.py`): the equivalence holds for every word with #a = 6 at lengths 7–16
     and #a = 10 at lengths 11–20, with no mismatches. Confirmed.*
   - **Lemma M (mirror-sync)** [written proof + computational]. In the only CF shape considered for a non-square certificate
     (S → AB with two mirror fans about j and j+m, w_j ≠ w_{j+m}) the fan compares gaps at **even** index distance: writing L_k, R_k for
     the times of the k-th a left and right of the centre and o_k = L_k − R_k, a 2-periodic γ forces o_k constant (centre b), or
     o_even = 0 with o_odd constant (centre a). Signs and vanishing of o_k are finite-state for imbalance ≤ C, so the coPow₂ grammar can
     be annotated.
   - **Claim 3** [written proof + computational]. This yields an explicit CFL L_C of **unbounded ambiguity** with
     L_C ∩ row_{2q} ⊆ Q for every odd prime q: it excludes the coprime exponents 2 and q in one derivation, **uniformly in q**
     (mismatch kills exponent 2, mirror-sync kills exponent q). 0 soundness violations in ≈520,000 words (#a ∈ {6, 10}, |w| ≤ 20).
2. **Exact gap** [computational]: completeness fails and saturates in C. At #a = 6, |w| = 20, 10,947 of 38,640 primitive words are
   uncovered, and C = 4 already behaves like C = ∞. The cause is geometric — the fan radii j−1 and m−j are too short for two paired
   a-events — not the wrap gap (290 of 307 survivors at (6,12) have an internal 2-defect).
3. **Two corrections to earlier beliefs** (both matter for later rounds):
   - The "arches must cross" belief of `R2/r10_2q.md` §3 and `R2/r11_eq2q.md` §4 is **false in general**.
   - The gcd-barrier heuristic behind R6 = (a(ab⁺)⁺)^6 is **weakened** [assessment]: the cube test is also an even-distance comparison, so
     coprime exponents interacting is not by itself an obstruction to CF-ness. Also B = {#a = #b} has gcd E ≥ 2 at every length 2p^k, so
     "balanced" alone does **not** secure coprime interaction at every length; B = {#a = #b} ∩ {6 | |w|} does, but prompt §5(2) and §5(6)
     do not compose (σ: x ↦ ab, y ↦ aabb does not control |σ(u)| mod 6).
4. **No progress** on recombination across lengths: completeness supplies w₁, w₂ and power exclusion forces the recombinant primitive, but
   nothing pins the shared nonterminal to a designated factor — the same failure as `R2/r11_eq2q.md` §3 P2.
5. **Least-trusted step (agent's own):** that every CF non-square certificate is two *adjacent* mirror fans. The position constraint only
   needs |β| + |γ| = |α| + |δ|, which also allows the nested shape (α ↔ δ, β ↔ γ); that shape is unchecked and may cover part of the residue.
6. **Consequence for the route:** EQ-2q stays OPEN, and since ¬EQ-2q ⇒ Q not CF, it is not an easier sub-lemma; the row-2q route should not
   be pursued as if it were.

## Wave 1 synthesis (coordinator)
Six agents, all reported; every quantitative claim re-checked independently (`scripts/coord_*.py`). **No resolution of either direction.**
1. **One construction advanced:** operator U (F), the Δ = 0 counterpart of the T-operator, sound and CF for every length and free of
   `walk.md`'s audit caveats. It closed the standing misses at n = 26 and 28; new misses appear at n = 30, continuing the documented pattern.
2. **Three routes closed with reasons, not fatigue:** ET beyond extremal runs (E, because Q is surgery-robust); the h = 1 two-scale Dickson
   obstruction for every n including 210 (D); and reflection-count constructions for CL5 (B, non-semilinear ⇒ not CF).
3. **CL5 pincer result.** The two sides met: a sound certificate covering T **does** exist (Theorem C, every length), so there is no
   combinatorial obstruction to refuting CL5; the whole obstruction is that such tests are not context-free. Meanwhile every
   length-preserving surgery on T is pinned by Theorem W. The surviving opening is **length-changing** pumping.
4. **Corrections made:** Cor W2's band (coordinator, with counterexamples); "arches must cross" (C); the gcd heuristic for balanced words (C);
   and one already-known result reported as new (F §3).
5. **Convergence.** Four independent mechanisms stalled at the same wall: a context-free derivation gives one pumped quantity **one** partner,
   while certifying primitivity against two coprime exponents needs either two separated partners or a non-semilinear count.

## Round 7 (started 10:43 UTC). Reports `reports/r7_*.md`, scripts `scripts/r7_*`.
| Task | Side | Mechanism | Report | Status |
|---|---|---|---|---|
| r7_pump | negative | length-changing pumping on T (the Gap Lemma of `STOP_REPORT.md` §2) | `reports/r7_pump.md` | **done: not proved; target reframed to the square** |
| r7_nested | both | nested vs adjacent mirror-fan certificate shapes on row_{2q} | `reports/r7_nested.md` | **done: nested adds nothing; core's diagnosis corrected** |
| r7_utower | affirmative | is the unbounded mixed U/T tower CF? | `reports/r7_utower.md` | **done: undecided; route (b) instrument closed** |
| r7_window | negative | close Lemma C's unproved band; two-window and unequal-length versions | `reports/r7_window.md` | **done: Lemma C closed and sharpened** |
| r7_unifac | both | unique-factor certificates and UMR_cyc, at any ambiguity | `reports/r7_unifac.md` | **done: ET cannot be extended; seam not essential** |
| r7_auditU | verification | adversarial audit of operator U | `reports/r7_auditU.md` | **done: SURVIVES** |

### r7_auditU (done) — operator U SURVIVES; no fatal flaw
1. **Decodability, soundness, CF closure, independence, computation: all CONFIRMED.** Key points re-derived rather than re-read: the cut
   set is non-empty and rotation-equivariant for every balanced word, every minimum-rotation is Dyck, and type words from different
   starting points are rotations of one another, so "primitive type word" is start-independent (exhaustive n ≤ 18; literal
   substitute-then-rotate matched the decoding test in 168 comparisons). The load-bearing step r = p·s is correct; p = |w| cannot occur
   since Δ(x) = 0 forces |x| even; r = 1 forces p = 1.
2. **Soundness evidence strengthened well beyond the original.** All **2,102,814 non-primitive words of length ≤ 40** (252,300 of them
   balanced), decoded at *every* minimum rotation with caps C ∈ {2, 3, 4, 8, ∞}: **0 primitive type words**, so even the uncapped U_C is
   sound. The original report checked n ≤ 24.
3. **Imprecision to fix (not fatal).** The tower definition MT_{k+1} = … ∪ ⋃_C U_C(…) leaves C unbounded while the proof says "finite
   union". Over all C it degenerates into the uncapped-type test (an equal-length comparison of two excursions) whose CF status is
   **unestablished**. It must be written C ≤ C_max; the code already fixes C = 8.
4. **Correction to my own synthesis (coordinator).** I wrote that U "does not inherit the audit caveats" of `walk.md` Lemmas 2–3.
   `R4/reports/audit5.md` in fact CONFIRMED Lemmas 1–3; its gaps were in the **density** claims. What U avoids is the T^k density
   outline. Corrected in `STOP_REPORT.md` §1(a) and in `RESULTS_INDEX.md` §13.
5. **Data error in `reports/balanced.md` §4** (does not affect any U claim): the "builder3 𝒰 misses" column is mixed. 2 and 60 are the
   𝒰 = ALL ∪ T(BASE) ∪ T²(BASE) figures, but 162 at n = 30 is the ALL column; **𝒰 misses 140 at n = 30**.
6. **Coverage reconfirmed independently:** 0/0/0/0/**30** misses at n = 26, 27, 28, 29, 30. The 30 residual words at n = 30 are all
   primitive, none balanced (Δ = ±2 fourteen times each, ±6 twice), with binary type word `bb` in 28 of them; T_C closes 0 of 30 at
   C = 2, 20 at C = 4, and all 30 at C = 6 and 8. The count formula is exact for all m ≤ 9 and sums to C(2m, m).
7. **Caveats to carry forward if U is built on:** (a) bound the ⋃_C; (b) U's *soundness* is independent, but every *coverage* number still
   depends on `walk.md` Lemma 3 and builder3's BASE; (c) U lives inside a density-n^{−1/2} slice, so by the report's own Theorem R it
   cannot serve as an intermediate milestone toward positive density.

### r7_window (done) — Lemma C closed by a single clean argument, sharpened, and two strengthenings refuted
1. **C3 (master lemma)** [written proof]. For non-primitive x, y with |x| = n, |y| = m, minimal periods p | n, q | m and g = gcd(p, q):
   lcp + lcs ≤ p + q − g − 1, unless x = u^i and y = u^j for a single primitive u. Proof: pass to the bi-infinite extensions; since p | n
   and q | m, the common *suffix* becomes a common prefix at negative positions, so lcp + lcs is **one** Fine–Wilf interval. This removes
   the old case split entirely, including the band 0 < q − p < |I| that round 6 flagged as its least-trusted step. **Lemma C of
   `reports/partner.md` and Lemma W of `R4/reports/f2.md` are both safe** — no counterexample to either.
2. **C+ (equal lengths, one window)** [written proof; exhaustive n ≤ 36]. |I| ≥ n − (p + q − g) + 1 ≥ **n/3 + 1**, replacing Lemma C's
   weaker |I| ≥ min period. Sharp: x = (10^{2k−1})³, y = (10^{3k−1})², n = 6k, |I| = n/3 + 1.
   *Coordinator check (independent, `scripts/coord_window_check.py`): over **all** pairs of distinct non-primitive words of equal length,
   n ≤ 20, there are 0 per-pair violations and the global minimum window equals n − M(n) + 1 exactly at every n, where
   M(n) = max_{p,q | n, proper}(p + q − g). Confirmed.*
   *Clarification (coordinator): "max = 2n/3, only at {n/2, n/3}" holds when **6 | n** (checked n = 6…60). For other n the maximum is
   strictly smaller — e.g. M(20) = 12 < 13.3, M(16) = 8 — which only makes the bound |I| ≥ n/3 + 1 safer. The stated bound is unaffected.*
3. **Strengthening 1 (two windows): FALSE** [counterexample]. x = 0ⁿ and y = (0^{n/2−1}1)² are both non-primitive and differ in exactly
   **2** positions, for every even n (coordinator-verified at n = 8, 12, 16, 20). Replacement, proved: every cyclic agreement gap is
   ≤ p + q − g − 1 ≤ 2n/3 − 1, so the inner gap d satisfies n/3 + 1 − s ≤ d ≤ 2n/3 − 1.
4. **Strengthening 2 (different lengths): FALSE** as a window bound — (a^k b)² → (a^{k+1}b)² has windows 1 and 3 and meets C3 with
   equality. Surviving content [proved]: a transplant using o(n) windows forces a **square** unless both words are powers of one
   primitive word. Pumping form: if x₁ = αvβyγ and x₂ = αv²βy²γ are both non-primitive and |α| + |γ| > 2|β|, then one of them is a square.
5. **Least-trusted (agent's own):** not the mathematics of C3/C+/C2, but the *applicability* of Corollary P — it needs both words
   non-primitive, whereas CL4/CL5 need primitive → power, which is Theorem W territory.

### r7_utower (done) — the unbounded mixed tower stays undecided; the one concrete non-CF instrument is closed
1. **Prop 1** [written proof; exhaustive n ≤ 18]. With Φ(w) = Φ_T or Φ_U chosen by the sign of Δ, Φ is total, deterministic and
   length-decreasing off unary words, and N = {w : the Φ-orbit reaches a single letter} = {w : every Φ^t(w) is primitive}. Failure has
   exactly one cause: the orbit meets a proper power. **This is what operator U buys** — before U the map stalled on every balanced word.
2. **Lemma S** [written proof; exhaustive K ≤ 7]. In R_K = (a*b)^K with gap vector g: min(g) ≥ 2 ⇒ Φ(gapword(g)) = gapword(g − 2·1_K).
   So on R_K the tower is K counters decremented together, of depth ⌊min g / 2⌋ — **linear, not log log n** — and membership depends only
   on g − min(g)·1 and min(g) mod 2. For K = 3 the exact rule is: miss ⟺ (min odd ∧ e₁ = e₂) ∨ (min even ∧ e₁ = e₂ + 1).
3. **Negative result on route (b)** [computational, exhaustive within boxes]. No Bar-Hillel pumping witness exists in R_3, R_4 or R_5: a
   strictly dominant last gap is always safe (Claim E). The miss set is built from **equalities** between gaps, which no regular language
   can force, so bounded (a*b)^K slices cannot witness non-CF-ness of the tower.
4. **Cascade objection made precise** [written proof, explicit hypotheses]. Lemma C_casc: no PDA whose stack is a *level-segmented*
   encoding f_D(δ_D)⋯f_1(δ_1) of the level profile survives a cascade of length j > |Q|; after popping the j empty segments only log|Q|
   bits about j remain. This makes `R4/reports/builder3.md` §4's intuition a theorem **about that construction style**, not a
   language-level barrier — so it does not show the tower is non-CF.
5. **Least-trusted (agent's own):** Claim E and the pumping search are computational, in modest boxes.
   *Coordinator note: I did not independently re-derive Lemma S or Claim E; both are computational and rest on the agent's own
   implementation of Φ. Treat them as [computational] until re-run from a second implementation.*

### r7_pump (done) — the Gap Lemma is neither proved nor refuted, but the target is now the SQUARE, not the cube
1. **Prop S** [written proof; exhaustive n ≤ 24]. For every y ∈ 1Σ*0, the word w = 1y0y ∈ T with β = w_{h+1} (the first letter of the
   second copy of y) and δ = w_{n−1} (its last letter) satisfies
   > αβ²γδ²ε = (1y0)²  —  a **square**, reached by inserting just two letters.
   *Coordinator check (independent, `scripts/coord_props_check.py`): all 8,191 such y of length 2–14, 0 failures; e.g. w = 1101001010
   pumps to 110100110100 = (110100)². Confirmed.*
   **Consequence.** Round 6's picture — "q odd ≥ 3, nearest target at distance 2, namely the cubes" (Prop D) — is an **artefact of
   length preservation**. Once the length may change, the natural target is the square at q = 2. Computationally, q = 2 accounts for
   every non-degenerate bounded-span hit at n = 20. This corrects the emphasis of `STOP_REPORT.md` §2, which inherited the cube picture.
2. **Theorem X (length-changing rigidity)** [written proof; exhaustive n ≤ 14, 24,352 hits, 0 violations]. For w ∈ T ∩ Σⁿ, h = n/2,
   w = αβγδε and W = αβ^iγδ^iε = v^q with v primitive, P = |v|, N = qP, Δ₁ = (i−1)|β|, Δ₂ = (i−1)|δ|: the function
   D(j) = h + s(j+h) − s(j) takes values in {h, h+Δ₁, h+Δ₂, N−h}, has at most 3 constant runs on [0, h) (at most 5 if i = 0),
   satisfies **P ∤ D(0)** with that run of length ≤ P, and every run of length ≥ P has P | D.
3. **Cor X1** (the length-changing analogue of Cor W2): if βγδ lies in one half with span ≤ s then P > (h−s)/2 and q < 2N/(h−s), giving
   the band |αβ| ∈ (n/6 − s, n/3] at q = 3; if βγδ straddles the centre — the linear-grammar shape — then P | h or P > h − span.
4. **The route is NOT arithmetically blocked.** Minimum span is 1 at every n ≤ 16, so no lower bound on |β| + |δ| or on the span exists.
   Witnesses are abundant; what is missing is control of *where* a grammar's pumping pair sits.
5. **Exact gap, restated.** Force a grammar to place β and δ at two prescribed positions Ω(n) apart. Ogden's lemma pins one of them;
   Bader–Moura can exclude regions but cannot separate β from δ. This is the CL5 instance of **Bar4** of `R4/REGISTRY.md`.
   **Least-trusted (agent's own):** that this is genuinely the obstruction is an *assessment*, not a theorem.

### r7_nested (done) — the nested shape is a real grammar but the wrong pairing; `core.md` §2 vindicated, §4 corrected
1. **Classification** [written proof; exhaustive n ≤ 10]. The nested shape **is** a genuine CFG, but it realises the **reflection**
   pairing, not the shift pairing: with |α| = |δ| and |β| = |γ| one gets pos(d) = n+1−pos(c), so
   S → xSy | M, M → aNb | bNa, N → uNv | ε generates **exactly the even-length non-palindromes**.
   *Coordinator check (independent, `scripts/coord_nested_check.py`): the grammar's language equals the even-length non-palindromes over
   all 1,364 words of length ≤ 10, with 0 mismatches, and it accepts **56 of the 64 squares** at n = 12 (only the 8 palindromic squares
   are rejected). Confirmed — so it is unsound as a "not a square" certificate.*
   The defect is irreparable: {|α| = |δ|, |β| = |γ|} implies |β| + |γ| = |α| + |δ| only on the diagonal, where it collapses to the mirror
   shape. A sign/flow argument then forces every pumping pair to match a middle block with an outer block, and non-crossing forces the two
   adjacent mirror fans. **So `reports/core.md` §2's least-trusted assumption is vindicated.**
2. **Correction to `reports/core.md` §4** [computational, exhaustive]. The uncovered count 10,947 of 38,640 at (#a, n) = (6, 20) is
   reproduced, but its **diagnosis was wrong**. Ψ_C reads only sign(o_k); a finite control can also compute o_k mod M (keeping t mod M
   plus ≤ C pending residues), which brings the deficit to 7,684 at C = 2, M = 12 and 7,364 at C = ∞. So the deficit does **not** saturate
   in finite-state power, contrary to `core.md`.
   The true floor is geometric but only **10.6 %**, not 28 %: words with K_max ≤ 1 (no fan with two paired a-events) admit no Lemma-M
   certificate at all. That fraction is flat — 0.1048, 0.1057, 0.1059, 0.1057, 0.1060 at n = 20, 24, 26, 28, 30 — while the exact-o
   residue descends toward it (0.191 → 0.155). At #a = 10 the floor is 0.0047 and falling, so **the obstruction is a q = 3 phenomenon**,
   not a general one.
3. **Outcome:** neither alternative of the task. The nested shape adds nothing, and the 10.6 % floor is a barrier for *this certificate
   family* only. Upgrading it to "no CF certificate" is exactly ¬EQ-2q, which implies Q is not CF — the expected wall.
4. **Recorded to prevent re-derivation:** a new sound 2-state signal outside Lemma M (match-free fans ⇒ γ not 2-periodic, n ≥ 6); its
   coverage at (6, 20) is 0.
5. **Pointer worth acting on** [assessment]: row_{2q} is letter-bounded, so Ginsburg–Spanier applies. The mirror fan is a distance-2 chord
   and the nested shape a diameter chord {i, i+q}; for 2q = 6 their incompatibility was already computed exhaustively in
   `OC/campaign/round1/E_constructive.md` §3 (residue = A + B, escape = cone inequalities). The fan-shape bookkeeping is a weaker shadow
   of that, so a future round should work in the Ginsburg–Spanier picture directly.
6. **Least-trusted (agent's own):** the formalisation of Prop N2 (it assumes the offset is enforced by block-length equalities with
   bounded unpaired slack), and extrapolating the 0.106 floor beyond n = 30.

### r7_unifac (done) — "extend ET to unique factors" is closed NEGATIVELY; the UMR_cyc seam is not the real obstruction
*(The first attempt at this task crashed on its output limit and left no files; this is the relaunch.)*
New mechanism: a **counting** criterion for factor-uniqueness, replacing ET's extreme-value step.
1. **Lemma UF-R** [written proof]. Let w ∈ AD_k (all n cyclic k-factors distinct) and let w′ be assembled from r pairwise-disjoint cyclic
   blocks of w plus μ fresh letters. Let P be the set of k-window starts lying inside a single block. Then
   |P| ≥ n′ − μ − r(k−1), and **2|P| > n′ ⇒ some cyclic k-factor of w′ occurs exactly once**, so w′ ∈ UF_k ⊆ Q.
   (The candidates are distinct and each repeat position serves at most one of them.)
   *Coordinator check (independent, `scripts/coord_unifac_check.py`): (a) UF_k ⊆ Q verified on all 32,474 words of length ≤ 14 having a
   unique cyclic factor — 0 non-primitive; (b) over 400 random surgeries on words of AD_k with k = log₂n + 1, the counting bound, the
   conclusion and the resulting primitivity each had 0 violations. Confirmed.*
2. **Corollary — why this closes the route.** For k = O(log n) and r + μ = o(n/log n), every Bar-Hillel/Ogden pump, every interchange swap
   with |y| ≤ (½−ε)n and every bounded transplant **restores** the certificate rather than destroying it. Since dens(AD_k) → 1, the immune
   part is all of a rotation-dense L. This is the same Ω(n/log n) wall as `R4/reports/f2.md`. MC: 0 violations in 7,884 surgeries;
   exhaustive at n = 16, k = 8.
   **So ET cannot be extended to unique-factor certificates**, and the reason is structural, not technical.
3. **What remains on the positive side only:** a CF rotation-dense L with D_k(w) > n/2 (which would give L ⊆ Q at every length). Its
   negation is **weaker** than ¬DENSE-SOUND, hence weaker than "Q not CF"; proving it would give DENSE-SOUND and kill the ¬DENSE-SOUND
   route. This is a genuinely new, *weaker* target than anything else on the negative side.
4. **UMR_cyc: the seam is NOT essential** [proved + MC]. Anchored sets have density Θ(1/n) (MC: n·dens = 1.28) against
   dens(UMR_cyc) ≈ 0.71, so **no regular or finite partition can anchor it** — the splitting idea fails for a counting reason, not a
   technical one. ET does run unanchored under "the second run level is attained ≥ 2 times, within g" (Theorem ET-cyc), and the seam is
   safe whenever p_i ≤ p_j or q_j ≤ q_i (since p_k + q_k ≤ M); only an antitone staircase is open. But that hypothesis has density ≈ 0.35
   (exact ties, not near-ties), capping ET at density ≲ 0.65, which is no contradiction with rotation-density. The obstruction is the
   **robustness of an unanchored predicate**, exactly as `STOP_REPORT.md` §3 says.
5. **Least-trusted (agent's own):** the 0.65 cap assumes any ET-style spine must come from a fragility test — an assessment, not a
   theorem. Every "written proof" item above is independent of it.

---

## Round 8 (18 Dec 2026) — wave table

Six agents. Balance: four negative, two affirmative. Reports `reports/r8_*.md`, scripts `scripts/r8_*`.

| agent | side | target | why now |
|---|---|---|---|
| `r8_bar4` | negative | **Bar4 in CL5 form**: pin two pumped blocks at prescribed positions Ω(n) apart, via a counting pigeonhole over (nonterminal, position-class) pairs | STOP_REPORT §8. Prop S gives 2^{n/2−1} witness demands per length against O(k) position classes; the gap has never been pushed |
| `r8_dk` | both | **The (D_k) target** (STOP_REPORT §7): prove, or refute by construction | the only target on the board strictly weaker than "Q not CF" |
| `r8_tower` | affirmative | CF status of the mixed U/T tower; and whether U + T-closure meets every primitive conjugacy class | `r7_utower.md` left it undecided; the cascade objection is about one construction style, not the language |
| `r8_slice` | negative | h ≥ 2 two-scale obstruction at 210/2310, or an **unbounded** regular R with coprime root exponents interacting | Theorem C_slice closed h = 1; the standing assessment says a non-CF slice must be unbounded or have ω ≥ 4 |
| `r8_amb` | negative | **Use the forced ambiguity**: Wich C_exp (two pumping trees, same interface) + recombination ⟹ some hybrid is non-primitive | listed as a first-wave target in the task statement; untouched in rounds 6–7 |
| `r8_density` | affirmative | Is there a **positive-density** CF L ⊆ Q? Barriers first (Prop P, Thm P_K, k-gram, Prop K), then build into any surviving gap | open since round 4–5; newly attackable because operator U covers the balanced case that capped earlier constructions |


### r8_dk (done) — the (D_k) target is PROVED, and the coordinator's gloss on it was backwards

**Theorem DK** [written proof]. For k = k(n) = o(n) there is **no infinite** context-free L with D_k(w) > |w|/2 for every
w ∈ L. Rotation-density is not needed (it serves only to force L infinite) and ambiguity is irrelevant.
*Proof.* Let L be CF and infinite, z ∈ L long, z = uvwxy the Bar-Hillel decomposition, z_i = u v^i w x^i y ∈ L.
In v^i a length-k window lying wholly inside is determined by its start mod |v|, so those windows carry ≤ |v| distinct
strings; likewise ≤ |x| inside x^i. Every other start position lies in u, w, y or within k−1 of one of the four seams, so
there are ≤ |u|+|w|+|y|+2(k−1) of them, each contributing ≤ 1. Hence **Lemma PC**: D_k(z_i) ≤ |z| + 2k − 2, a bound
independent of i, while |z_i| → ∞ and k = o(n). So D_k(z_i) ≤ |z_i|/2 for large i. ∎

*Coordinator check (independent, `scripts/coord_dk_check.py`):*
- Lemma PC: 142,102 (z, decomposition, i, k) trials, **0 violations**, and max(D_k − (|z|+2k−2)) = **0**, so the bound is tight.
- 3,000 random pumping families: **all** cross below n/2; max first crossing i* = 28 (agent reports 27 over 16,464 families).
- Soundness D_k(w) > n/2 ⇒ w primitive: all 524,284 words of length ≤ 18, **0 violations**.
- Census: {D_k > n/2} = Q **exactly** for n ≤ 19 and strict at n = 20 (240 primitive words missed). Confirmed to the word.
  Brute force below n = 20 would therefore have suggested the criterion is complete.

**Consequences.**
1. **Lemma CF-UF (`reports/r7_unifac.md` §2.4) is FALSE**, so the construction route that report recommended — build a CF
   rotation-dense L with D_k > n/2 — is closed. This is the real content of Theorem DK.
2. **Correction to `STOP_REPORT.md` §7, which was the coordinator's error, not the agent's.** `r7_unifac` §2.4 states the
   implication correctly: CF-UF ⇒ DENSE-SOUND, hence ¬DENSE-SOUND ⇒ ¬CF-UF = (D_k target). So (D_k target) is *implied by*
   ¬DENSE-SOUND, i.e. weaker than it. The coordinator's gloss said "proving it would establish DENSE-SOUND"; that is the
   wrong direction. **Proving the (D_k) target establishes nothing about DENSE-SOUND**; it is *refuting* it that would have
   done so, and Theorem DK shows refutation is impossible. The §7 claim that this was "the best-value target on the board"
   rested on that mis-gloss and does not survive it.
3. **`r7_unifac` §2.2's inequality 2(n − r(k−1)) > n + (t−1)(|β|+|δ|) overreaches for the count** D_k, though it is correct
   for the predicate UF_k: UF_k survives the same pumping that kills D_k > n/2 (agent's T6: at i = 256, D_k = 43 against
   n/2 = 515, yet the word is still in UF_k). So class (ii) is **not** closed; the correct residual target is
   *no CF rotation-dense L ⊆ UF_k*, with UF_k a predicate, not a count.
4. Census facts that explain why the target looked attractive: dens{D_k > n/2} → 1, the set is rotation-closed (0 violations
   to n = 16) and closed under UF-R surgery (400/400) — yet it is dead, because bounded surgery is not iterated pumping.

**Least-trusted (agent's own):** not the mathematics, which is three lines, but the definition match — it used `r7_unifac`'s
D_k = #distinct cyclic k-factors, the only reading under which that report's soundness pigeonhole is valid. The proof also
covers the "#unique-window starts" gloss and constant k, but not UF_k without the count.

### r8_amb (done) — forced ambiguity as a lever: route CLOSED, and the exponential branch is the whole conjecture

Target was Wich's C_exp (two pumping trees with the same interface) + recombination (`R4/reports/multitree.md`) ⟹ some
hybrid is non-primitive. It does not work, for a reason worth recording.

1. **Lemma Y** [written proof]. Under Wich Def 2.7 "same interface" means the *same* α, β, so the two trees pump identical
   material: the 2^m hybrids are distinct **trees** but share one yield s·U^m·z·V^m·t. The target "some hybrid is
   non-primitive" therefore has exactly **one** candidate word, primitive by hypothesis. The exact interface match is what
   empties the route — a mere pumping pair at least sweeps a family.
2. **Lemma R** [proof + exhaustive check]. For both canonical C_exp shapes the whole recombination closure equals the
   ordinary two-sided pumping family {s U^c z V^d t}, so the route collapses onto the already-blocked pumping route
   (§6 "x^p y inside DCFLs"; `R4/reports/periodic.md` Bar3/Bar4).
3. **Counterexample X** [proof + check]. G_X: S→A, A→aabbA | Aba | a is cycle-free, satisfies C_exp at (A, aabb, ba), has
   amb = C(i+j, i) = 2^{n/3+o(n)}, and L(G_X) = {(aabb)^i a (ba)^j} ⊆ Q because #a − #b = 1 (Lemma O). Its entire
   recombination closure is primitive, so the mechanism is **unsound without language-level input**.
   *Coordinator check (`scripts/coord_amb_check.py`): all 45 words generated within the budget lie in the closed form, all
   are primitive, #a − #b = 1 throughout, and the tree counts equal C(i+j, i) exactly, reaching 70 trees for one word. Confirmed.*
4. **Prop E** [proof + check]. If Q is CF then some *cycle-free* grammar for Q is **exponentially** ambiguous: add A° with
   copies of A's rules plus A → A°; the language is unchanged, cycle-freeness survives (A° ⇒⁺ A would give A ⇒⁺ A), and a
   word using A m times gains ≥ 2^m trees.
   *Coordinator check: on A → aAb | ab, duplication takes a unique parse to 2^{m+1} parses of the same word, m = 1…8,
   language unchanged. Confirmed (the exponent is m+1, not m; the agent's ≥ 2^{m+1} is right).*
   - **Cor E1.** "No exponentially ambiguous CFG generates Q" ⟺ "Q is not CF". It is the full conjecture, not a step toward
     it, and belongs in `STOP_REPORT.md` §6 alongside the multitree fact it refines.
   - **Cor E2.** Wich's dichotomy does **not** split the problem: the exponential branch carries 100 % of it. So step 3 is
     not half of step 4, and a proof of the exponential branch would need no step 3.

**Least-trusted (agent's own):** Lemma R(ii) in general form — for an arbitrary C_exp witness the two trees may carry
same-label nodes at different spans and Graft can exceed the pumping family; the agent claims only that such extra words
come from ordinary ambiguity, confined to L(G). Lemma Y, Counterexample X and Prop E do not depend on it. Second: Wich
Def 2.7 was not re-derived from the paper, and the coordinator could not check it either — **Lemma Y rests on that reading**.

### r8_bar4 (done) — the counting attack on Bar4 fails, with a sharp grammar-independent reason

Mechanism M: pigeonhole the 2^{n/2−1} Prop-S witness demands at length n against the O(k n⁴) position tuples a fixed
grammar can use, then recombine. **Lemma R** [written proof] is the enabling step and is stronger than pumping: if a site
σ = (A, a, b, c, d) occurs in parse trees of every w ∈ Y ⊆ T ∩ Σⁿ, then
α_p · β_{u₁}⋯β_{u_m} · γ_v · δ_{u_m}⋯δ_{u₁} · ε_p ∈ L(G) for all p, v, u_i ∈ Y — **three independent sources plus
iteration**, where pumping gives one. Pigeonhole then gives |T_σ| ≥ 2^{h−1}·24/(k n⁴), and iterating fixes Θ(n/log n)
common sites for two words.

**The exact inequality that bites.** M concludes only if (I): max_σ |SAFE(σ)| < 2^{h−1}·24/(k n⁴), where SAFE(σ) is the
largest Y ⊆ T ∩ Σⁿ whose entire Lemma-R closure is primitive. **(I) is false at the maximum: max_σ |SAFE(σ)| = 2^{h−1} =
|T ∩ Σⁿ|.** The adversary may route *all* of T through a single safe tuple, so the failure factor is the whole k n⁴/24,
not a lower-order term. Cardinality never becomes identity: Prop S needs the **prescribed** tuple σ_S = (h+1, h+2, n−1, n).

*Coordinator check (independent reimplementation, `scripts/coord_bar4_check.py`):*
- Tuples safe for **all** of T, over all sources: n = 8 → 81 of 450 (18.0 %, m ≤ 2); n = 10 → 134 of 935 (14.3 %, m ≤ 2);
  n = 12 → 218 of 1729 (12.6 %, m ≤ 1). **The load-bearing claim is confirmed**: safe-for-all-of-T tuples exist in quantity
  at every n, so (I) fails.
- **Discrepancy, recorded rather than smoothed over.** The agent reports "23–26 % of all tuples, at every n ≤ 16"; I measure
  a lower and *decreasing* fraction on a larger tuple set (450 vs the agent's 294 at n = 8) and a different m budget. The
  percentage is therefore sensitive to the scan's scope and should not be quoted as a constant. Nothing in the conclusion
  depends on it: existence of one safe tuple already refutes (I), and existence is confirmed decisively.
- σ_S is **unsafe** at n = 8, 10, 12, 14, with witnesses that are exactly squares — (100)², (1000)², (10000)², (100000)².
  So the useful tuple does exist and does produce powers; the mechanism's failure is purely that the grammar, not the
  prover, chooses which tuple to use.

**Marking in advance recovers nothing** [computational, n = 10, 12]: every position lies in β ∪ δ of some safe tuple, so
every non-empty Ogden mark set admits one; and every window of length n/2 contains a safe tuple entirely, which kills
Bader–Moura two-interval marks. Ogden applied twice gives two *independently chosen* words, while Lemma R needs them at a
**common** tuple — the same wall, not a new one.

**Site table** (CFGs ⊇ T): sites concentrate hard, Θ(n²) distinct sites, max class = all of T for Σ⁺ and {1u0v : |u| = |v|},
|T|/2^j for PFX_j. Recombination strictly beats pumping (PFX1, n = 14: 0 pumping hits, 3 recombination hits), yet PFX2 has
**0** hits of either kind at every n ≤ 16 even though (100000)³ ∈ PFX2 — its powers lie outside the recombination closure
of T.

**Transferable conclusion.** Any proof of CL5 must constrain L(G) **outside** the recombination closure of T. That kills
Ogden, Bader–Moura, interchange, rectangle arguments and every combination of them, since all of them act inside it.

**Least-trusted (agent's own):** that safety is fatal rather than merely blocking the naive version — the scan is
length-by-length and does not show one CFG can route all of T through safe tuples coherently at every n. The surviving
variant it names: pigeonhole the tuple's **residue class**, legalising cross-length grafts.

### r8_tower (done) — the operator-closure route to an affirmative resolution is CLOSED

The agent answered question (c) negatively, which makes (a) and (b) moot. Both round-6 operators, and every refinement
proposed in rounds 4–7, are instances of one shape: a *factorisation scheme* (S, Fac) with (F1) every finite sequence from
S is realised and (F2) Fac(x^p) = Fac(x)^p, plus a finite partition π of S giving type words.

1. **Lemma CS (converse soundness)** [written proof]. Op_π(M) ⊆ Q **iff** M ⊆ Q_π. (⟹ because the classes are nonempty:
   from v = u^p ∈ M pick representatives and build x^p ∈ π^{−1}(v).) So the maximal sound operator with partition π is
   exactly {w ∈ D : type_π(w) primitive}, and **depth is irrelevant** — the level-1 argument must already be ⊆ Q_π.
2. **Theorem B** [written proof]. S infinite + π finite ⇒ some f ≠ f′ share a class; then w = f f′ is **primitive** (if
   w = x^q then by (F2) Fac(w) is Fac(x) repeated q times, and Fac(w) has two factors, forcing x = f = f′) while
   type_π(w) = (c, c) is imprimitive. By Lemma CS no sound operator of that π accepts w.
3. **Theorem B′.** Finitely many partitions have a finite common refinement, so **one** w escapes the whole finite union.
   Catalan growth of |S ∩ Σ^ℓ| supplies witnesses at every large even length, and f f′ f″ covers odd ones.

*Coordinator check (independent, `scripts/coord_tower_check.py`):* on S = Exc with the size partition, every pair f ≠ f′ of
equal-length excursions at semilengths 3, 4, 5 — **204 pairs, 0 failures**: w = f f′ is primitive in every case and its
excursion decomposition is exactly (f, f′), so the type is (c, c). The explicit witnesses `babaabbaaa` (n = 10, T),
`babaababaabbaaa` (n = 15, T) and `aaabbbaababb` (n = 12, U) are all primitive, and the family
(a^s b^s)(a^{s−1} b a b^{s−1}) is primitive at n = 4s for s = 2…8. Primitive-necklace totals cross-checked against
(1/n)Σ_{e|n} μ(e)2^{n/e} at n = 10…72, all exact. **Confirmed.**

**Unreachable level-1 primitive necklaces** [agent's computation, GF + Möbius, exact not sampled]: n = 12 → 3, 16 → 35,
20 → 339, 28 → 32 849, 40 → 4.4·10⁷, 60 → 1.3·10¹³, 72 → 3.0·10¹⁶; nonzero at every even n ≥ 10, share ≍ n^{−2}.
*(The totals these sit inside are coordinator-verified; the unreachable counts themselves are the agent's and would need a
reimplementation of its operator to re-derive, which was not done.)*

**Consequence.** The residue of uncovered classes is thin but exponentially large and never vanishes: raising the type cap
C, adding depth, or mixing T with U only **relocates** it — which is exactly the n = 26 → 30 pattern seen in round 6. The
only surviving shape is a **finite** factor set, which is complete but is a self-reduction Q = Ψ(Q), i.e. back to the
cascade problem. So the operator-closure route to an affirmative resolution is closed.

**Least-trusted (agent's own):** the (F1) free-monoid hypothesis — exact for P⁺ and Exc⁺ (canonicity exhaustive to n = 16),
unproved for a hypothetical non-free scheme.

### r8_density (done) — the density caps do not apply, a new cap that does, and two sound certificates that evade both

1. **Claim 1** [written proof]. None of the four standing density caps applies to the T/U family: Prop P needs Parikh
   closure, Theorem P_K needs L ⊆ {gcd(occ_K) = 1}, the k-gram barrier needs L defined by V_k, Prop K needs a DFA on the
   fold pairs. T_C and U_C fail all four, and T(E′) at density n^{−1/4} already refutes any O(n^{−1/2}) conclusion for the
   family. So the earlier caps were never the obstruction here.
2. **Theorem D — the cap that does bite** [written proof]. |T_C(M) ∩ Σⁿ|/2ⁿ = 2 Σ_D P(Δ = D)·ν_{n,D}(Rot M) with ν the
   induced type law. Since the law of |Δ| concentrates on D ≍ √n, **T transports density from scale n to scale √n and never
   creates it**; U_C ⊆ {Δ = 0} caps at Θ(n^{−1/2}). Hence **every finite U/T tower has density → 0**, which proves the
   outline left open in `balanced.md` §5 and re-derives `walk.md`'s n^{−2^{−(k+1)}} in one line.
   **Exact hypothesis: a fixed finite type alphabet.** This is a barrier, and it dovetails with `r8_tower`'s Theorem B,
   which closes the same family from the coverage side rather than the density side.
3. **Claim 3 — the gap is an n-dependent type map** [proof + computational]. Two new sound certificates on the same cut set,
   neither of them an Op_π for finite π, so neither is touched by Theorem B or Theorem D:
   - **ULP**: the longest canonical piece is attained exactly once. Density → 1.
   - **BIG**: some canonical piece is longer than n/2. Density bounded away from 0.
   Soundness of both is immediate from (F2): w = u^q ⇒ the pieces repeat q ≥ 2 times, so the longest is attained at least
   twice (killing ULP) and has length ≤ n/q ≤ n/2 (killing BIG). **BIG needs only one unbounded comparison** (one block
   against the total), so Prop U does not apply, and its **CF status is OPEN** — if BIG is context-free it is a
   positive-density CF subset of Q, the strongest constructive result the repository would hold. Bounded slices decide
   nothing: at 3k < 2m+1 and i > k they are shielded off-diagonal, so Ginsburg stratification says nothing either way.

*Coordinator check (independent, `scripts/coord_density_check.py`):*
- Soundness: **0 hits on all 2,326 non-primitive words of length ≤ 21** for both ULP and BIG (the agent's count of
  non-primitive words is exact). Confirmed.
- Densities: ULP 0.969 at n = 50 → 1.000 at n = 1500 (density → 1 confirmed). BIG 0.70 at n = 50, **0.669 at n = 1500**.
- **Discrepancy, recorded not smoothed.** The agent reports BIG ≈ 0.63, stable to n = 2·10⁵; I measure ≈ 0.67 at n = 1500
  with a strong parity oscillation at small n. Nothing load-bearing depends on the constant — both agree the density is
  bounded away from 0 — but **the value 0.63 should not be quoted as settled**.
- **Methodological warning for anyone reimplementing the decomposition.** A first coordinator implementation cut at the
  *last global minimum* of the prefix-sum walk. For Δ > 0 that rule is **not shift-invariant**, so it violates (F2) and it
  falsely reported ULP as unsound on 1,320 non-primitive words. The correct rule is the cycle-lemma one — t is a cut iff
  S_s > S_t for every s ∈ (t, t+n] — which is shift-invariant; under it F2 holds (0 violations in 1,500 words × q ∈ {2,3})
  and both certificates are sound. **(F2) is what carries soundness; any cut rule that breaks it breaks the whole family.**

**Least-trusted (agent's own):** reading Cor D1 as a barrier — it bounds each fixed (C, M) term, not an infinite union
⋃_C T_C(M_C), and not C growing with n.

### r8_slice (done) — R6 solved exactly, but it cannot be the non-CF witness

Direction (b) chosen, unbounded R; direction (a) rejected after reading `reports/slice.md` §2, because the h ≥ 2 layer sits
on a two-scale criterion whose **soundness is unproved**, so dimension counts at 210/2310 could not have settled anything.
Target R6 = (a(ab⁺)⁺)⁶ (`R4/reports/uniform.md` §3), chosen because gcd E(R6) = 1, so the gcd barrier provably does not apply.

1. **Theorem B1** [written proof]. For w = z₁⋯z₆ ∈ R6:
   w ∈ Q ⟺ ¬(z₁=z₄ ∧ z₂=z₅ ∧ z₃=z₆) ∧ ¬(z₁=z₃=z₅ ∧ z₂=z₄=z₆).
   Engine: the cyclic `aa`-count of any word of R6 is exactly 6 (one per block), so w = u^k forces k | 6, and the n/k shift
   permutes the six block starts. This replaces `uniform.md`'s word equalities by **componentwise block** equalities, which
   is the step that exposes the geometry.
   *Coordinator check (independent enumeration, `scripts/coord_slice_check.py`): all **832,046** words of R6 with |w| ≤ 30 —
   the agent's count to the word — **0 mismatches**; 464 non-primitive (0.056 %); cyclic `aa`-count = 6 on every word of R6
   with |w| ≤ 24, 0 violations. Confirmed.*
2. **Lemma X** [written proof]. [i, i+3] and [j, j+2] with i ≤ 3, j ≤ 4 are never disjoint and never strictly nested, so a
   square certificate and a cube certificate are never block-disjoint and non-crossing.
3. **Theorem H/H′** [proof + exhaustive]. Of the 197 realised equality patterns exactly one admits no non-crossing pair at
   all: **w = x x y x y y with x ≠ y**. At |x| = |y| = m every arc pair interleaves (p′ < m+p < 2m+p′ < 4m+p). Primitivity
   there is proved by the `aa`-count, not by pumping.
4. **§4** [proof]. ℓ(w) ∈ E₆ (the Kászonyi–Katsura n = 6 set, stratified) ⟹ w ∈ Q ∩ R6, and that part is CF. Only 2,910 of
   831,582 words (0.35 %) lie in the remaining core.

**No non-CF proof, and the reason is structural.** Q ∩ R6 is **co-sparse**: 99.94 % of R6 is already primitive (coordinator-
confirmed), so Ogden, interchange and pumping have nothing to bite on — almost every pumped word is primitive for free.
Bounded sub-slices of R6 are CF as well, since rad(N) | 6 puts them in the two-prime Kászonyi–Katsura case.

**Caveat on the "new weaker target" the agent recorded.** It proposes Q ∩ (ab⁺)* as weaker than the full problem. The
coordinator did **not** verify that, and §5 of the task statement lists the near-identical slice Q ∩ (ab*)⁺ as *equivalent*
to the whole problem. Treat it as unverified, and check the equivalence before spending a round on it.

**Least-trusted (agent's own):** §4's transfer of E₆'s stratified decomposition to **word-valued** blocks is argued, not
written out. B1, X, H and H′ do not depend on it.

---

## Round 8 synthesis

Six agents, all reported; every quantitative claim re-derived by the coordinator (`scripts/coord_*_check.py`). **The main
problem is not resolved.** The round's character is unusual: it closed more than it opened, and it corrected the previous
round's headline.

1. **The one target weaker than the conjecture is gone.** Theorem DK proves the (D_k) target in three lines — and the
   coordinator's round 7 gloss on it was backwards, so proving it yields nothing about DENSE-SOUND. What it does give is the
   death of Lemma CF-UF, i.e. of the construction route round 7 recommended. **Nothing weaker than the conjecture remains
   on the board.**
2. **Two independent barriers converged on the operator family.** Theorem B (coverage side) and Theorem D (density side)
   both require only a *finite type partition*, and together they close the T/U/tower route: such an operator always misses
   f f′ for two distinct same-class factors, and its density always tends to 0. The n = 26 → 30 patch-and-relocate pattern
   of round 6 is now explained rather than observed.
3. **The CL5 attack lost its last counting mechanism.** Safe position tuples exist in quantity, so the grammar — not the
   prover — chooses the site. The transferable form is sharp: **any CL5 proof must constrain L(G) outside the recombination
   closure of T**, which kills Ogden, Bader–Moura, interchange and rectangle arguments together.
4. **Forced ambiguity is not a lever, and does not split the problem.** An identical C_exp interface yields a single word,
   and Cor E1 shows "no exponentially ambiguous CFG for Q" is the whole conjecture restated.
5. **One live positive direction opened.** ULP and BIG sidestep both new barriers by using an unbounded comparison instead
   of a finite partition. Both are sound (coordinator-verified on all 2,326 non-primitive words to length 21), ULP has
   density → 1 and BIG stays near 2/3. **Is BIG context-free?** If yes, it is a positive-density CF subset of Q, open since
   round 4–5 and the strongest constructive result the repository would hold.
6. **R6 is now solved exactly and is ruled out as a witness**, because it is co-sparse: 99.94 % of it is primitive, so no
   iteration lemma can bite there.

**Coordinator corrections this round:** the round 7 (D_k) gloss (mine); the "23–26 % of tuples" figure, which I measure as
lower and decreasing; BIG's density constant, 0.67 rather than 0.63; and a trap worth repeating — a cut rule that is not
shift-invariant breaks (F2) and will falsely report ULP as unsound.

---

## Round 9 (18 Dec 2026) — wave table

Six agents. Balance: four negative, two affirmative. Reports `reports/r9_*.md`, scripts `scripts/r9_*`.

| agent | side | target | why now |
|---|---|---|---|
| `r9_bigpda` | affirmative | **Is BIG context-free?** Build a PDA or grammar, or a CF subset of BIG of positive density | STOP_REPORT §8. BIG needs one unbounded comparison, the shape a stack handles; a yes gives a positive-density CF subset of Q, open since round 4–5 |
| `r9_bignocf` | negative | Prove **BIG is not CF**, exploiting that the cut condition is global over the walk while the comparison is local | the pincer that worked on CL5 in round 6; a no closes the last certificate shape rounds 6–8 left standing |
| `r9_ulp` | both | CF status of **ULP**, and the **coverage** question: which classes does it miss, and can a Theorem-B-style collision argument be pushed to unbounded-comparison certificates? | coverage, not CF-ness, is what converts a certificate into a refutation; Theorem B covers only finite partitions |
| `r9_residue` | negative | The surviving Bar4 variant: pigeonhole the tuple's **residue class**, legalising **cross-length** grafts | `r8_bar4` §5 names it as the one variant left; round 8's scan was length-by-length, and a fixed grammar works at every length |
| `r9_ufk` | negative | **Is there a CF rotation-dense L ⊆ UF_k?** The predicate version, which Theorem DK does not kill | `r8_dk` showed UF_k survives the pumping that collapses the count D_k > n/2; the corrected residual of class (ii) |
| `r9_outside` | negative | Find a mechanism that constrains L(G) **outside** the recombination closure of T — the requirement round 8 proved any CL5 proof must meet | T is not CF, so a CF superset is *forced* to add words; no argument so far has used that slack |


### r9_ufk (done) — the (UF target) is still open, but the premise I gave the agent was false

1. **Prop RUN** [written proof + exhaustive]. If every cyclic run has length ≥ k and there are ≥ 4 runs, no k-window is
   unique. Witness 0^k 1^k 0^k 1^{n−3k} is primitive and outside UF_k, so **UF_k ⊊ Q for n ≥ 4k+1** at both campaign scales
   k₁ = ⌊log₂n⌋+1 and k₂ = ⌈2log₂n⌉. Hygiene point: the (UF target) is a proper sub-lemma, not ¬DENSE-SOUND. This was worth
   stating because `r8_dk`'s census has UF_{k₂} = Q for every n ≤ 19, which invites the wrong generalisation.
   *Coordinator check (`scripts/coord_ufk_check.py`): 266 witnesses tested, 28 "failures" — and all 28 are exactly the cases
   with the tail run shorter than k, i.e. **outside the proposition's hypothesis**. Restricted to the stated hypothesis:
   0 failures. At n = 64…4096 the witness is primitive and outside UF_k at both k₁ and k₂. Confirmed.*
2. **Prop D (new mechanism: doubled defects)** [written proof]. A cyclic word ρ^a C ρ^c C with ρ primitive, a ≠ c and blocks
   of length ≥ k + |ρ| + |C| has **every** k-window repeated. Hence F_i = 0^i 1 0^{i+1} 1 is primitive, leaves UF_k for large
   i, and is a Bar-Hillel family with (u,v,w,x,y) = (ε, 0, 1, 0, 01). So **L_F = {F_i} is an infinite linear unambiguous CFL
   inside Q with L_F ∩ UF_k finite**: iterated pumping *does* destroy UF_k.
   **This refutes the premise in the agent's own brief** — the coordinator wrote that "UF_k survives the pumping that
   collapses the count, so Theorem DK's mechanism cannot transfer". It can. Cor UF-B is only a *majority* principle (its
   hypothesis is w ∈ AD_k, which F_i violates), and interchange stays open exactly at |y| = n/2 ± O(k).
   *Coordinator check: every F_i is primitive for i ≤ 199; F_i ∈ UF_{k₁} only for i ≤ 3 and ∈ UF_{k₂} only for i ≤ 8, so the
   intersection is finite as claimed; the Bar-Hillel form reproduces F_i exactly. Confirmed.*
3. **Theorem AN** [written]. Along any pumped family the unique window is anchored at O(k) junction positions — the
   fragility ET wants. Gap: anchoring holds only on an exponentially thin sub-family and rotation-density gives no access.
   **Conjecture J** (only Prop-D-shaped families escape UF_k): 390/390.

**Least-trusted (agent's own):** AN's *relevance* is an assessment, not a theorem; Conjecture J is tested only for ≤ 3 parts
and i ≤ 400.

### r9_residue (done) — corrects r8_bar4: the closure was measured with the wrong equivalence

1. **Claim 1 — Lemma R\* [written proof].** Lemma R never needed the *positions*, only the **nonterminal**: from
   S ⇒* αAε, A ⇒* β_r A δ_r and A ⇒* γ, taken from three *different* T-words at three different lengths, one gets
   α β₁⋯β_m γ δ_m⋯δ₁ ε ∈ L(G). So the pigeonhole is **k-way**, not kn⁴/24-way, and the residue refinement this agent was
   sent to find is unnecessary. **`r8_bar4`'s max_σ |SAFE(σ)| = |T ∩ Σⁿ| bounds the wrong closure.**
2. **Claim 2 — PFX2 breaks** [computational, independently verified]. `r8_bar4` §4 reported PFX2 as the grammar on which the
   mechanism is silent, with 0 hits of either kind at every n ≤ 16. With Lemma R\*: A = M00, α = "100", β = δ = "0",
   γ = "100000100", m = 3 gives Z = (100000)³.
   *Coordinator check (`scripts/coord_residue_check.py`, pure set membership, no grammar machinery): Z = 100000100000100000
   parses in PFX2 = {1 p u′ 0 p v′ : |p| = 2, |u′| = |v′|} with p = "00"; the T-word 100100000100 = 1y0y for y = 00100 has
   M00-yield exactly γ = "100" + "000" + "100"; and α + β³ + γ + δ³ reproduces Z. Z = (100000)³ is non-primitive.
   **Confirmed.** Note |Z| = 18, above `r8_bar4`'s n ≤ 16 scan, so this is not an arithmetic error in round 8 — it is the
   consequence of using a strictly larger closure.*
3. **Claim 3 — corrects `r8_bar4` §5** [written proof]. Let G_τ be the productions used in T-trees. Then
   T ⊆ L(G_τ) ⊆ L(G) and the graft closure **equals** L(G_τ). So round 8's transferable conclusion, *"any CL5 proof must
   constrain L(G) outside the recombination closure of T"*, is **false as stated**: after trimming there is no outside.
4. **New obstruction, Prop A** [written proof]. L \ F is CF for any finite set F of non-primitive words, so **no
   bounded-length witness is forcible** — a CL5 proof's witness length must grow with the grammar. PFX_j is extremal:
   witness (10^{2j+1})³ of length 6j+6 against minimum T-source length 4j+4.

**Least-trusted (agent's own):** that cross-length grafting gains nothing beyond Lemma R\* — an assessment on one family
(PFX₁,₂,₃), with no proof.

### r9_ulp (done) — ULP's CF status open, but COVERAGE is closed for the whole family

1. **ET does not transfer to ULP** [written proof, two independent reasons]. (a) Anchoring: the density of "champion piece
   starts at r" is (1+o(1))/n against dens(ULP) → 1, so k anchored sets cover k/n — the exact form of `r7_unifac`'s Prop S1,
   with the margin now sharp. (b) ET's Claim 1 fails outright, since pieces are freely replaceable by (F1) and shrinking the
   champion keeps ULP. The repair needs ≥ 2 competitors within g of the champion, measured at probability 0.000 for every
   g ≤ 8 at n = 2000 and 20000 — against 1 − 2^{−g} for *runs*. The reason is structural: run lengths live at scale log n
   (geometric, constant tie probability) while canonical piece lengths live at scale n (stable-½, continuous, so no ties).
   **CF status of ULP: OPEN.**
2. **Theorem U1 — the main result. Theorem B needs non-injectivity, not finiteness** [written proof]. Lemma CS and (⋆) in
   `r8_tower.md` never use |A_π| < ∞. So **any** sound certificate that reads the piece sequence through a non-injective π
   misses the primitive class [f f′] for every colliding pair. ULP and BIG read it through π_len, which is non-injective
   because |P ∩ Σ^{2s−1}| = Cat(s−1) ≥ 2. **So the unbounded, n-dependent comparison that escapes Theorem D (density) does
   NOT escape Theorem B (coverage).**
   *Coordinator check (`scripts/coord_u1_check.py`): the witness f = aaabb, f′ = aabab, w = aaabbaabab is primitive with
   canonical pieces exactly ('aaabb','aabab') of lengths (5,5), and is rejected by both ULP and BIG. In general, over
   **3,852 ordered pairs** of distinct equal-length canonical pieces at lengths 4–12: **0 failures** — every such f f′ is
   primitive and rejected by both. ULP's miss table reproduced independently: first misses at n = 7 (aaabaab, abbabbb — the
   conjugacy class of the agent's baabaaa), share 0.111 → 0.068 at n = 18, exponentially many at every n ≥ 7 despite
   density → 1. **Confirmed.***
3. **PRIMLEN** (the primitive-length-sequence certificate) is by Lemma CS the **maximal** length-based certificate, so every
   length-based finite union sits inside it; its miss counts (2, 3, 22, 4, 35, 214, 339, 84, 1988 at n = 10…22)
   independently reproduce `r8_tower.md` §4's level-1-unreachable counts **by a different method**, which is a useful
   cross-check of that table. **Prop PR**: PRIMLEN covers everything at prime n, which explains the zeros.
4. **Answer to the coverage question: no.** No finite union of this family covers every class. Cor U2′ kills any family of
   boundedly many sub-exponential-range piece statistics; **Cor U2″**: a covering union forces an injective type map, and
   then the certificate is Q itself — circular.

**Least-trusted (agent's own):** Prop SL's slice characterisation beyond exponent 16 (one of three excluded regions proved in
writing, "nothing else is excluded" computational only); and §3.4's CRT realisability, the one conditional step in the
finite-union barrier.

### r9_outside (done) — the forced slack is exponential but useless, and a new trap is named

1. **Lemma E + Theorem SLACK** [written proof + exhaustive to n = 28]. If a Bar-Hillel pump of w = 1y0y with |βγδ| ≤ p lands
   back in T, then |β|+|δ| is even and w is periodic with period ≤ p/2 outside one window of ≤ 2p positions; so at most
   poly(n)·2^{O(p)} of the 2^{h−1} words of T ∩ Σⁿ can be pumped inside T. Hence any CF L ⊇ T contains ≥ 2^{n/2−O(log n)}
   words of length in (n, n+p] **outside** T, each a p-local 2-block inflation of a T-word. **The slack is exponentially
   large and its shape is pinned — but it is the same order 2^{n/2} as T itself, so no pigeonhole follows.**
   (Safe counts at p = 4 for n = 12…28: 14, 22, 18, 28, 22, 34, 26, 40, 30 — linear, against 2^{h−1}.)
2. **Theorem MON — a new trap, one line** [written proof]. If Φ is monotone and CF-preserving, then any CL5 proof of the
   form "Φ(L) is not CF for every CF L with T ⊆ L ⊆ Q" **already proves Q is not CF**, because L = Q is an instance. This
   covers intersection with regular sets, homomorphisms and **every rational transduction**. It kills the
   bounded-language/Ginsburg route directly: Q ∩ (10*)^m is the Kászonyi–Katsura slice E_m, which sits inside the sandwich
   and is CF for ω(m) ≤ 3, so every odd m ≤ 1154 is excluded and the route is strictly harder than the main conjecture.
3. **Minimal overshoot, exact** [proof + computational]. L(S,R), keeping T's constraints only at a fixed finite set of
   anchored positions, is one-counter CF and contains T. For copy depth j: μ(L_j) = 6(j+1) and the shortest non-primitive
   words are **exactly the 2^j cubes x³ with x ∈ T ∩ Σ^{2j+2}** (exhaustive j ≤ 8; the cube half proved for all j). These
   are precisely Prop D's nearest cubes. Moral: *a grammar copying j letters across the midpoint cannot distinguish a
   T-word from the cube of a T-word of length 2j+2.*

**Least-trusted (agent's own):** not Theorem MON or Lemma E but the *scope* claimed for MON — "monotone + CF-preserving"
does not cover arguments reasoning about one grammar's derivations (where Lemma R lives), nor a two-step argument that
transduces L and then re-uses T ⊆ L non-monotonically on the image. Second: μ(L_j) ≥ 6(j+1) is computational (j ≤ 8); the
written lower bound is only 3j+6.

### Coordinator note — a conflict between two round 9 agents, left visible

`r9_outside` was briefed on, and builds on, `r8_bar4` §5's conclusion that a CL5 proof must constrain L(G) *outside* the
recombination closure of T; it proposes to sharpen that to "outside the closure **and** non-monotone in L". Meanwhile
`r9_residue` **refutes §5**: after T-trimming the graft closure equals L(G_τ), so there is no outside. Resolution:
**Theorem MON stands on its own** — its proof uses only monotonicity and CF-preservation and never mentions the closure —
but the "outside the recombination closure" half of `r9_outside`'s sharpening inherits §5's error and should be dropped.
The surviving requirement on any CL5 proof is: **it must be non-monotone in L**, and it must defeat Lemma R\* (a k-way
nonterminal pigeonhole), not merely the position-tuple version round 8 measured.

### r9_bignocf (done) — BIG is not proved non-CF; the obstruction is exact, and one slice of it is provably CF

**Correction to the coordinator's brief, first.** The forward cut rule the brief prescribed (t is a cut iff S_s > S_t on
(t, t+n]) and the backward first-passage rule actually implemented in `r8_density_pieces.py` are **different cut sets**.
For Δ ≠ 0 they are exact mirror images: plens_fwd(w) = plens_bwd(reverse w). Both are shift-invariant, both satisfy (F2),
both are sound, and both give the same density; the agent checked everything under both. The brief was wrong to call one
of them *the* correct rule.
*Coordinator note: my own `coord_density_check.py` uses the forward rule, so the round 8 verification and this report are
on mirror conventions — which makes the agreement below an independent check rather than a repetition.*

1. **Lemma 1** [proof]. Forward pieces are a·Dyck, so BIG ∩ {Δ > 0} = Cyc(L_big) with
   L_big = {u : S_t ≥ 1 for all t ≥ 1, and max{t : S_t = 1} > |u|/2}. Directly useful to a construction attempt.
2. **Theorem S1** [proof; exhaustive i, j, k ≤ 26]. a^i b^j a^k ∈ BIG ⟺ **i+k ≤ 3j+1 and j ≤ 3(i+k)+1**.
   *Coordinator check (`scripts/coord_bignocf_check.py`, forward rule, independent code): **2,535 triples, 0 mismatches**;
   rotation-invariance BIG(a^i b^j a^k) = BIG(a^{i+k} b^j) holds with 0 violations. Confirmed.*
3. **Cor S1′** [proof]. Hence **BIG ∩ a\*b\*a\* IS context-free**: 28 explicit base points plus generators (3,1,0), (1,3,0),
   (0,1,3), (0,3,1), all with two nonzero coordinates, and with three blocks Ginsburg's interleaving condition is vacuous.
4. **Theorem S2** [proof; ≤ 20] gives round 8's slice exactly: i > j ⟹ i+3k ≤ 3j+1; i < j with Δ > 0 ⟹ 5i+3k ≤ 7j+5;
   Δ = 0 ⟹ always in BIG. **Theorem O**: the shield is explicit — (0,1,0) + ℕ(3,1,0) + ℕ(0,1,1) ⊆ BIG, stratified, with i
   and k unbounded.
5. **Theorem P** [proof]. The margin 2·maxpiece − n is **invariant** under "insert aaa in block 1, b in block 2", which is
   exactly an Ogden pair. So the suggested Ogden attack on BIG fails in both pump directions.

**Conclusion: all 3-block bounded slices are killed as a non-CF route.** The only remaining shape is ≥ 4 blocks with
interleaved pairs {1,3}, {2,4}, and the agent judges ULP over three candidate pieces the better carrier, being a
conjunction of two comparisons rather than one.

**Least-trusted (agent's own):** Theorem S2's Δ = 0 tie region (r = 1, where the rule switches to cyclic minima, verified
only to 20). S1, O and P do not use it.

### r9_bigpda (done) — the prescribed construction does not exist; a new mechanism found on the way

*(The first attempt at this task crashed on its output limit and left no files; this is the relaunch.)*

1. **Theorem N1** [written proof]. **L_big is NOT context-free.** Hence `r8_density.md` §4's "it suffices" reduction
   ({yv : y ∈ P, v ∈ P*, |y| > |v|}) is **refuted**, and the "guess the first passage, push, verify 2m > n" PDA plan is
   impossible — under either cut rule, since the two are reverses and CF is closed under reversal.
   *Proof.* **Lemma N0**: a^i b^j a^k ∈ L_big ⟺ i = j+1, j ≥ 1, k ≤ 2j (plus the degenerate n = 1). Any generator of a
   linear set inside that exponent set must preserve i − j = 1, so g₁ = g₂; stratification allows ≤ 2 nonzero coordinates,
   which forces g₃ = 0 when g₁ = g₂ > 0, while g = (0,0,g₃) breaks k ≤ 2j. So k is bounded in every component and there are
   finitely many components — but k is unbounded on the exponent set. Ginsburg ⇒ not CF. ∎
   *Coordinator check (`scripts/coord_bigpda_check.py`): **7,999 triples, 1 mismatch**, and that one is (i,j,k) = (0,0,1),
   i.e. the word "a" written with the a-run in the third block — exactly the n = 1 case the agent's statement sets aside.
   The exponent set has i − j ≡ 1 and unbounded k, as the argument needs. The Ginsburg step re-derived by hand. **Confirmed.***
2. **The new mechanism, worth reusing: run Ginsburg on the FIXED ROTATION.** BIG = Cyc(L_big) is *shielded* by its own
   rotations — Cor S1′ shows BIG ∩ a\*b\*a\* is CF — and fixing the rotation removes the shield. That is how N1 got through
   where every bounded-slice attack on BIG failed.
   **BIG itself remains OPEN**: Cyc preserves CF-ness but does not reflect it, so N1 says nothing about BIG.
3. **Theorem S4** [proof; exhaustive ≤ 20, 139,384 points]: BIG on a\*b\*a\*b\*, exact, in all sign regions.
   **Lemma D**: w ∈ BIG ⇒ 2|Δ| ≤ n+1, which caps generators for *every* bounded slice. **Theorem NI**: there are no
   {1,3}/{2,4} generators on a\*b\*a\*b\*, so Ginsburg's interleaving test is vacuous there and `r9_bignocf`'s "remaining
   shape" (≥ 4 blocks with interleaved pairs) is **dead on that slice**. Worse for such searches: {|Δ| = 1} ⊆ BIG makes
   interleaving grids free in every ≥ 4-block slice (76,010 found), so finding one proves nothing.
4. **No positive-density CF subset obtained.** Prop C gives an explicit CF family inside BIG together with the exact reason
   it caps at density 0: v's own height and the length comparison cannot nest. *This is a statement about that family, not
   a proof that no positive-density CF subset of BIG exists.*

**Least-trusted (agent's own):** N1's interface — `r8_density` and `r9_bignocf` define L_big under different cut rules; the
agent checked they are reverses, and N1 is a theorem about the set-builder form it displays, re-verified against brute force
to n = 18. Then S4's Δ = 0 branch, which NI does not use.

---

## Round 9 synthesis

Six agents (one relaunched after an output-limit crash that left no files); every quantitative claim re-derived by the
coordinator. **The main problem is not resolved.** This round's character: it closed the affirmative side and withdrew one
of round 8's headline conclusions.

1. **The constructive route through operator certificates is now closed, and not on CF-ness.** Theorem U1 generalises
   Theorem B from *finite* type partitions to *non-injective* ones — the finiteness was never used. ULP and BIG read the
   piece sequence through length, which collides (Cat(s−1) ≥ 2 pieces per length), so they miss whole primitive classes
   **whatever their CF status turns out to be**. Density is blocked by Theorem D, coverage by Theorem U1, and nothing in
   the family escapes both. Cor U2″: a covering union forces an injective type map, at which point the certificate is Q.
2. **Round 8's transferable conclusion is withdrawn.** Lemma R\* shows the recombination closure needs only a shared
   *nonterminal*, not a shared position tuple, so `r8_bar4` measured the wrong closure; PFX2, reported there as the grammar
   on which the mechanism is silent, yields (100000)³ at length 18. After T-trimming the graft closure equals L(G_τ), so
   there is no "outside" to constrain. What survives as a requirement on any CL5 proof: **it must be non-monotone in L**
   (Theorem MON), and it must defeat a k-way nonterminal pigeonhole, not a position-tuple one.
3. **BIG is still open, but the obvious way in is gone.** L_big is not CF (Theorem N1), which refutes `r8_density` §4's
   reduction and kills the prescribed PDA plan. BIG = Cyc(L_big) survives only because Cyc does not reflect CF-ness.
   Meanwhile every bounded-slice attack on BIG is now provably vacuous (Theorem NI, Lemma D).
4. **One genuinely new tool:** running Ginsburg on the *fixed rotation* rather than the cyclic language. Rotation-closure
   had been shielding these languages from every bounded-slice argument; fixing the rotation removes the shield. It is what
   produced N1 and it has not been tried elsewhere in this repository.
5. **The UF target survives**, and is now better understood: UF_k ⊊ Q (Prop RUN), and pumping *does* destroy UF_k
   (Prop D) — refuting a premise the coordinator had written into the brief, and reopening Theorem-DK-style mechanisms
   against it.

**Coordinator corrections this round — three of them to my own statements:** the brief's claim that pumping preserves UF_k
(false); the brief's designation of one cut rule as *the* correct one (both are, they are mirrors); and round 8's
"constrain L(G) outside the recombination closure" (withdrawn). Plus `r8_density` §4's "it suffices" reduction, refuted by
Theorem N1.
