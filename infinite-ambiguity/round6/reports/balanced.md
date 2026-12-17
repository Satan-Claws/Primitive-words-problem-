# Report of agent "balanced": the excursion operator U, a CF certificate for the balanced slice

**Claim status: I claim no proof of either resolution of the main problem.**

New content:
1. **Operator U (PROVED sound + CF).** The exact Δ = 0 complement of walk.md's T-operator. It cuts a balanced
   cyclic word at the positions where its walk attains the cyclic minimum; the resulting cyclic sequence of
   excursions is canonical and commutes with taking powers. This is the first sound CF handle on the balanced
   slice, which builder3 §3 identified as the exact residual obstruction, and which r20_stable §3 names as
   "the core that no bounded-weight cycle-lemma certificate reaches".
2. **Coverage (COMPUTER-CHECKED).** The mixed T/U tower of depth 2 over builder3's BASE misses **no** primitive
   necklace at n = 26, 27, 28, 29 (all 62 of builder3's residual misses are closed; 𝒰's first gap was n = 26).
   Soundness is exhaustive to n = 24. **At n = 30 it misses 30 necklaces** — none of them balanced; the
   obstruction has moved to |Δ| ∈ {2, 6} with a non-primitive level-1 type word. The size-refined type map
   T_C of §1 closes all 30. This is the predicted behaviour, see item 3.
3. **Theorem R (PROVED, unconditional) — the step back.** For any L ⊆ Q, "L meets every primitive conjugacy
   class" ⟺ "Cyc(L) = Q". Hence the goal "a CF L ⊆ Q meeting every primitive conjugacy class" is **literally
   equivalent to "Q is context-free"**, not a weakening of it, and for a rotation-closed L (every family built
   in R4/R6 is rotation-closed) meeting every class at length n forces L_n = Q_n exactly — density 1, not
   positive density. So the patch-the-misses program has no intermediate target, and positive density
   (walk.md's goal) is neither necessary nor sufficient for it.

Scripts: `infinite-ambiguity/round6/scripts/balanced_exc.py` (independent Python reference implementation of
U, T and the mixed tower), `balanced_cov2.c` (builder3's `cov.c` with `cert_U` and `cert_MT` added; the
original is unmodified). Build `gcc -O2 -o cov2 balanced_cov2.c`. Argument list is builder3's plus
`UCAP ULEN MTK`:
`./cov2 sound 1 24 3 8 1 0 2 8 8 2`, `./cov2 cov 26 30 3 8 1 0 2 8 8 2`, `./cov2 mc 24 420 3 8 1 300 2 8 8 2`.
Notation: a = +1, b = −1, Δ(w) = |w|_a − |w|_b, Cyc = cyclic closure (CF-preserving, Maslov/Oshiba).

## 1. The operator U (all PROVED)

**Excursions.** Let Dyck = {z : Δ(z) = 0, every prefix sum ≥ 0}. An *excursion* is a word of the form
`a z b` with z ∈ Dyck; equivalently an irreducible (prime) Dyck word. Let Exc_s be the set of excursions of
semilength s (|e| = 2s) and Exc_{≥s} = ⋃_{t ≥ s} Exc_t. Each Exc_s is finite and Exc_{≥s} is CF.

**Lemma U1 (unique decomposition; PROVED).** Let w be balanced with all prefix sums ≥ 0. Then w factors
uniquely as w = E_1 ⋯ E_r with E_j ∈ Exc, and the factor boundaries are exactly the times at which the walk
is at 0, which is its minimum. Conversely every concatenation of r ≥ 1 excursions is such a word.
*Proof.* Standard factorisation of a Dyck word into irreducibles: the cut points are the zeros of the walk. ∎

Consequently, for a balanced *cyclic* word w the set of positions attaining the cyclic minimum is a canonical
(rotation-equivariant) nonempty set of size r ≥ 1, and the cyclic sequence (E_1, …, E_r) is canonical up to
rotation. **Note r ≥ 1 always, whereas walk.md's T needs Δ ≠ 0 — this is exactly why T dies on the balanced
slice and U does not.**

**Definition (U_C).** Fix C ≥ 2 and the alphabet A_C = {1, …, C}. Let τ_C be the substitution
τ_C(s) = Exc_s for s < C, τ_C(C) = Exc_{≥C}. The images are pairwise disjoint, nonempty and CF. For
M ⊆ A_C^+ put **U_C(M) = Cyc(τ_C(M))**. (For C = 2 the type alphabet is binary: "the excursion is `ab`" vs
"it is longer".)

**Lemma U2 (CF; PROVED).** M CF ⟹ U_C(M) CF. CF is closed under CF substitution (Hopcroft–Ullman Thm 6.2)
and under cyclic shift (Maslov 1973 / Oshiba 1972).

**Lemma U3 (soundness; PROVED).** If M ⊆ Q_C (primitive words over A_C) then U_C(M) ⊆ Q.
*Proof.* Q is rotation-closed, so it suffices that τ_C(M) ⊆ Q. Let w = E_1⋯E_r with E_j ∈ τ_C(v_j) and
v = v_1⋯v_r ∈ M. By Lemma U1 this is *the* excursion factorisation of w. Suppose w = x^p, p ≥ 2, d = |x|.
Then Δ(w) = pΔ(x) = 0, so Δ(x) = 0, so the prefix walk satisfies S_{t+d} = S_t + Δ(x) = S_t: it is
d-periodic. Since all prefix sums of w are ≥ 0 with S_0 = 0, x is itself a Dyck word and the zero-set of w in
[0, d] is the zero-set of x. By uniqueness in Lemma U1, x = E_1⋯E_s with ps = r and E_{j+s} = E_j for all j.
The sets τ_C(1), …, τ_C(C) are pairwise disjoint, so v_j is determined by E_j; hence v_{j+s} = v_j and
v = (v_1⋯v_s)^p, contradicting v ∈ Q_C. ∎

Both the decomposition and the proof are the exact mirror of walk.md Lemmas 1–3 with "first passage to level j"
replaced by "j-th return to the cyclic minimum"; soundness does **not** depend on walk.md Lemmas 2–3.

**Three CF choices of M ⊆ Q_C (all PROVED CF and ⊆ Q_C).**
- *Finite base:* F_{C,L} = all primitive words over A_C of length ≤ L. Finite, hence regular.
- *Unary-mark:* {v : some letter occurs exactly once in v}. Regular.
- *Pullback:* h^{-1}(N) for any letter-to-letter h : A_C → {a,b} and any CF N ⊆ Q. If h(v) is primitive then
  v is primitive; CF is closed under inverse homomorphism. This gives an **infinite** M for unbounded r.
  The implementation uses the C − 1 threshold maps h_s(i) = [i ≥ s] with N = the mixed tower itself.

**The r = 1 family, explicitly.** M = A_C^1 gives U_C(M) = Cyc(a · Dyck · b): *every balanced cyclic word
whose walk attains its cyclic minimum exactly once is primitive.* This one-line CF family is already the
dominant part of the balanced slice (§3).

**The same refinement for T (PROVED sound + CF).** walk.md's Φ only records "piece = a" vs "piece ≠ a". The
soundness proof (walk.md Lemma 3, step 6) uses nothing about the type map except that the classes are
disjoint, so it survives any disjoint CF partition of the first-passage pieces P = {z a : z ∈ B}. Define
**T_C** by the substitution σ_C(s) = {p ∈ P : |p| = 2s − 1} for s < C and σ_C(C) = {p ∈ P : |p| ≥ 2C − 1},
and T_C(M) = Cyc(σ_C(M)) ∪ swap(·) for M ⊆ Q_C. Each σ_C(s) is finite for s < C and CF for s = C, so T_C(M)
is CF, and T_C(M) ⊆ Q by walk.md's proof verbatim. Exhaustive check: **0 unsound acceptances by T_C and U_C
(C = 8) over every non-primitive word of length ≤ 20** (`balanced_exc.py`); the binary-type versions are
checked to length 24 in C.

**Mixed tower MT_k (PROVED CF and ⊆ Q for each fixed k).** Define
MT_0 = BASE ∪ F_{2,L}, MT_{k+1} = BASE ∪ F_{2,L} ∪ T(MT_k) ∪ ⋃_C U_C(F_{C,L} ∪ ⋃_s h_s^{-1}(MT_k)).
Each step is a finite union of substitutions, inverse homomorphisms and Cyc of CF languages, so MT_k is CF;
MT_k ⊆ Q by Lemmas U3 and walk.md Lemma 3 by induction on k. Depth is uniform per word: this is *not*
tower.md §3's unsound mixed-depth relaxation, which varies the level inside one word.

## 2. Soundness, brute force (COMPUTER-CHECKED)

`./cov2 sound 1 24 …` tests **every** non-primitive binary word of length ≤ 24 against all 15 families
(builder3's 13 plus U and MT with C = 8, L = 8, k = 2): **0 unsound acceptances at every length 1..24.**

## 3. Exact density of U on the balanced slice (PROVED, MC-confirmed)

**Proposition.** The number of words w ∈ Σ^{2m} with Δ(w) = 0 whose cyclic walk attains its minimum exactly
r times is

    (2m / (2m − r)) · C(2m − r, m),    1 ≤ r ≤ m.

*Proof.* Let W_r be that set and D_{m,r} = (r/(2m−r))·C(2m−r, m) the number of Dyck words of semilength m
with exactly r returns to 0 (standard). Count pairs (w, i) with w ∈ W_r and i a minimum position of w: there
are r·|W_r| of them. The map (w, i) ↦ rot_i(w) sends such a pair to a Dyck word with exactly r returns, and
it is a bijection onto {(d, j) : d Dyck with r returns, 0 ≤ j < 2m} via w = rot_{−j}(d), i = j. Hence
r·|W_r| = 2m·D_{m,r}, which is the displayed formula. ∎
Verified against exhaustive enumeration for all m ≤ 7 (`balanced_exc.py`), every r.

- r = 1 gives (2m/(2m−1))·C(2m−1, m) = (m/(2m−1))·C(2m, m), a fraction → **1/2** of the balanced slice.
  So Cyc(a·Dyck·b) is a CF subset of Q with ≍ 2^n·n^{−1/2} words at every even n.
- Asymptotically P(r) → 2^{−r}; the cap-C types of the r excursions are i.i.d. with
  P(semilength = s) = 2·C_{s−1}·4^{−s}. For C = 2 the type letters are fair coin flips, giving a predicted
  coverage Σ_r 2^{−r}·ψ(r)/2^r = 0.8231 of the balanced slice (ψ = number of primitive binary words).

**Monte Carlo on random balanced words** (`balanced_exc.py`, 3000 samples):

| n | 40 | 100 | 200 | 1000 |
|---|---|---|---|---|
| r = 1 | .534 | .505 | .513 | .503 |
| U_2 (binary types) | .853 | .827 | .831 | .807 |
| U_4 | .934 | .913 | .907 | .893 |
| U_8 | .980 | .952 | .950 | .934 |

matching the predictions 0.5 and 0.8231. **U does not improve the global density exponent**: the balanced
slice itself has density ≍ n^{−1/2}, weaker than walk.md's G (n^{−1/4} at even n). Its value is structural:
U reduces a balanced word of length n to a type word of length r = O(1) in one step, where T reduces to
length |Δ| ≈ √n.

## 4. Coverage of the mixed tower (COMPUTER-CHECKED, exhaustive over necklaces)

`./cov2 cov 26 30 3 8 1 0 2 8 8 2` (C = 8, L = 8, k = 2). "NEWmiss" is 𝒰 ∪ U ∪ MT.

| n | necklaces | builder3 𝒰 misses | with U and MT |
|---|---|---|---|
| 26 | 2 580 795 | 2 | **0** |
| 27 | 4 971 008 | 0 | 0 |
| 28 | 9 586 395 | 60 | **0** |
| 29 | 18 512 790 | 0 | 0 |
| 30 | 35 790 267 | 162 | **30** |

**The n = 30 residue (COMPUTER-CHECKED), `scripts/balanced_miss_30.txt`.** None of the 30 is balanced:
14 have Δ = +2, 14 have Δ = −2, 2 have Δ = ±6. In every case the level-1 first-passage type word is
non-primitive — for the 28 with |Δ| = 2 it is literally `bb`, two non-trivial pieces, and the binary type
map cannot distinguish them. The piece sizes are e.g. (14, 2), (12, 4): **the size-refined T_C closes all
30/30 at C = 8** (0/30 at C = 2, 20/30 at C = 4). So U has moved the obstruction off the balanced slice and
onto "small |Δ| with a degenerate type word", and the next refinement (a larger type alphabet) removes that
too. This is exactly the trajectory builder3 §3 recorded, and Theorem R below says why it must continue.

All 62 residual misses of builder3 are balanced; their excursion counts are r = 1 (23 of them, so they are
primitive for the one-line reason of §1), and r ≤ 7 for the rest. `balanced_exc.py` confirms independently of
the C code: with cap-7 types, **62/62** have a primitive type word; with binary types, 55/62.

Monte Carlo over all primitive words (`cov2 mc`, 300 samples), MT vs builder3's 𝒰 at even n:

| n | 36 | 42 | 62 | 82 | 102 |
|---|---|---|---|---|---|
| 𝒰 (ALL column) | .983 | .990 | .787 | .680 | .583 |
| MT (depth 2) | 1.000 | 1.000 | .907 | .860 | .877 |

Unbounded mixed tower (Python MC, base = primitive words of length ≤ 8), compared with tower.md's N_∞:

| n | 100 | 1000 | 10000 |
|---|---|---|---|
| N_∞, T only | .596 | .640 | .575 |
| N_∞, T and U | .760 | .804 | .745 |

So U lifts the even-n density of the unbounded tower by ≈ 0.17, and of the depth-2 tower by ≈ 0.2–0.3; the CF
status of the unbounded tower is unchanged and remains the open question of tower.md.

## 5. Step back: an exact reduction (PROVED)

**Theorem R.** Let L ⊆ Q. Then L meets every primitive conjugacy class if and only if Cyc(L) = Q.
*Proof.* Cyc(L) ⊆ Cyc(Q) = Q always. If L meets every class, every primitive w has a rotation in L, so
w ∈ Cyc(L). Conversely if Cyc(L) = Q then every primitive w is a rotation of some element of L. ∎

**Corollary R1.** "There is a CF L ⊆ Q meeting every primitive conjugacy class" ⟺ "Q is context-free".
(⇐ take L = Q; ⇒ Cyc preserves CF.) **The target of this task is therefore not a weakening of the main
problem but a restatement of it.**

**Corollary R2.** If in addition L is closed under rotation — and D, GB, RD, RGB, EP, PAR, L\*, BGB, G, every
T^k, every U_C and MT_k are, each being built with Cyc — then "L meets every primitive class of length n"
forces L ∩ Σ^n = Q ∩ Σ^n, i.e. density exactly 1 at that n, not merely positive density.

**Consequences for the programme.**
- Finitely many families of this kind can exhaust the misses at *all* lengths only by being all of Q. Since
  BASE has density → 0 (builder/builder2 bounds), T^k has density ≍ n^{−2^{−(k+1)}} → 0 (walk.md §3, outline
  + MC) and U_C lives inside a slice of density ≍ n^{−1/2}, every MT_k has density → 0 and therefore misses
  **all but o(1) of the primitive classes** at all large n. The n ≤ 29 table above is a statement about small
  n only. [PROVED modulo the two cited density bounds, which are outlines.]
- The n = 26…30 table is a direct instance. Each refinement (add U; then enlarge the type alphabet from
  C = 2 to C = 8) clears one length and the residue reappears at the next even length in a *different*
  disguise: balanced at 26/28, then |Δ| ∈ {2,6} with a degenerate type word at 30. For a fixed pair (k, C)
  the type map σ_C or τ_C merges two distinct pieces with probability bounded below by a constant, so the
  level-1 type word is a proper power with probability ≫ 0 whenever the level is short; and a short level is
  exactly what makes the tower terminate. This is a loop, not a convergence. [assessment, supported by the
  five exhaustive lengths]
- walk.md's and builder3's target of *positive* density is, by R2, neither necessary nor sufficient for
  covering: for a rotation-closed certificate only density 1 at every n suffices, and that is L ⊇ Q.
- What a complete family would actually need, stated exactly: a CF substitution φ over a finite alphabet and a
  CF M with Cyc(φ(M)) = Q. By Theorem R this is the whole problem; the only honest intermediate targets left
  are the two in tower.md §Registry (a CF unbounded tower, or a proof that N_∞ is not CF), plus the new
  variant below.

**New variant worth one line.** Because U cuts at the cyclic *minimum*, the fixed point of the T/U recursion
is now total: every primitive w of length ≥ 2 has a nonempty canonical next level (first-passage pieces when
Δ ≠ 0, excursions when Δ = 0) of strictly smaller length. So the mixed N_∞^{T,U} is a *total* recursive
decoding, unlike N_∞. Its failures are only "the type word at some level is non-primitive", which is a loss of
information in the type map, not a breakdown of the decomposition. Making the type map injective needs an
unbounded alphabet, which is exactly the stack-of-stacks obstruction of builder3 §4 and tower.md §3. I did not
break it.

## Registry entry
1. **Aim:** a sound CF certificate for balanced primitive words, and a decision on whether finitely many such
   families can meet every primitive conjugacy class.
2. **Proved:**
   - Lemmas U1–U3: U_C(M) = Cyc(τ_C(M)) is CF and ⊆ Q whenever M is CF and ⊆ Q_C. Independent of walk.md
     Lemmas 2–3.
   - Cyc(a·Dyck·b) ⊆ Q is CF with exactly (2m/(2m−1))·C(2m−1, m) words at length n = 2m (→ half the balanced
     slice, ≍ 2^n n^{−1/2}).
   - MT_k is CF and ⊆ Q for every fixed k.
   - **Theorem R / Corollary R1:** a CF L ⊆ Q meeting every primitive conjugacy class exists iff Q is CF.
   - T_C, the size-refined version of walk.md's T, is CF and ⊆ Q (walk.md's Lemma 3 needs only disjoint type
     classes).
   - COMPUTER-CHECKED: soundness of U and MT on every non-primitive word of length ≤ 24, and of T_8, U_8 to
     length 20; MT_2 ∪ 𝒰 misses no primitive necklace at n = 26, 27, 28, 29 (builder3's 2 + 60 misses all
     closed) and misses 30 of 35 790 267 at n = 30, all unbalanced, all closed by T_8.
3. **Missing step:** unchanged — a CF realisation of the unbounded tower (now total, with U supplying the
   balanced levels), or a proof that it is not CF. Theorem R shows the covering route has no weaker milestone.
4. **Counterexamples / data:** builder3's `miss_26.txt`, `miss_28.txt` are all closed; 23 of the 62 have a
   unique cyclic minimum, so they fall to the one-line family Cyc(a·Dyck·b).
5. **Strength:** the covering goal is *equal* in strength to the main problem (R1), not weaker. Positive
   density is strictly weaker than covering for rotation-closed families (R2).
6. **Reopen/kill:** kill the "patch the misses" route by R1 — it is the full problem. Reopen the density
   route only with the unbounded T/U tower, which U has now made total.
