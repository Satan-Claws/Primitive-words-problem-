# r8_density — positive density for a CF subset of Q: which cap bites, and what survives

New mechanism (stated first, as the rules require): **a scale-transfer identity for the operators T and U**. The
density of an operator image at length n is the *measure of its base at the type scale* — exactly, not in outline.
This converts every density claim about the T/U family into a statement about one shorter scale, and it is what
decides the question asked.

Scripts: `scripts/r8_density_pieces.py` (independent of `walk/*.py`, `balanced_exc.py`, `balanced_cov2.c`,
`r8_tower_*.py`). Commands `sound N`, `dens N`, `mc N S`, `dist N S`, `slice M K`, `transfer N`; one core, each
run under a minute.

## Verdict

**The question is not resolved, and the U-based route to it is closed.** Specifically:

1. **None of the four published caps bites on U or on T.** Prop P, Theorem P_K, the k-gram barrier and Prop K each
   need a hypothesis that the operator families fail (§1); `walk.md`'s T(E′), of density ≍ n^{−1/4}, is already a
   counterexample to any O(n^{−1/2}) cap for the whole family.
2. **A fifth cap does bite, and it is new: Theorem D (§2).** For *every* fixed finite type alphabet,
   `dens(T_C(M))(n) = 2·Σ_D P(Δ = D)·ν_{n,D}(M)` **exactly**, with ν_{n,D} the induced law of the type word of
   length D; and the weight ρ_n is the law of |Δ|, concentrated on D ≍ √n. So a positive-density T_C(M) requires a
   positive-density CF subset of Q_C **at scale √n**: the operator transports density between scales and never
   creates it. U escapes the scale loss (its type word has length r = O(1)) but is confined to the balanced slice,
   of density Θ(n^{−1/2}); so the mixed T/U family is capped by its T half. **No finite U/T-mixed construction can
   have positive density**, and the exact hypothesis that bites is *"the type alphabet is a fixed finite set"*.
3. **The gap that survives is exactly an n-dependent type map**, and there the construction side gains two new
   certificates, both read off the same canonical cut set and both with high density (§3):
   - **ULP** (the canonical piece sequence has a unique longest piece): sound, rotation-closed, density
     **→ 1** (0.997, 0.998, 1.000 at n = 500, 5·10³, 5·10⁴);
   - **BIG** (some canonical piece is longer than n/2): sound, density **≈ 0.63**, stable over n = 2·10³…2·10⁵.
   BIG is the first positive-density sound certificate in the repository that needs only **one** unbounded
   comparison (one block against the *total* of the rest), which is why `R2/r5_dense.md` Prop U does not apply to
   it. Its CF status is **OPEN**, and §4 shows that — as for F_K and UMR — bounded slices cannot decide it.

A positive-density CF subset of Q would **not** refute the conjecture (Theorem R, `reports/balanced.md` §5: covering
every class is equivalent to "Q is CF"); it would kill (Q½)-style intuition for good and would be the strongest
constructive result here. I claim no resolution of the main problem.

## 0. Notation

Σ = {a,b}, a = +1, b = −1, Δ(w) = |w|_a − |w|_b, S_t the prefix walk, n = |w|. Extend S to Z by
S_{t+n} = S_t + Δ(w); this is the rotation-free form of the walk.

**The canonical cut set.** For w ∈ Σⁿ put

- Δ(w) > 0: `Cut(w)` = the first-passage times of the bi-infinite walk, i.e. {t : S_t > S_u for all u ∈ [t−n, t)};
  |Cut| = Δ. This is `R4/reports/walk.md`'s T-decomposition.
- Δ(w) = 0: `Cut(w)` = the positions of the cyclic minimum; |Cut| = r ≥ 1. This is `reports/balanced.md`'s U.
- Δ(w) < 0: the cut set of swap(w).

Cut is **rotation-equivariant** in all three cases, and the pieces between consecutive cuts form a cyclic word
`Π(w)` over the (infinite) piece alphabet. Both facts are `walk.md` Lemma 1 and `balanced.md` Lemma U1.

> **Lemma 0 (uniform soundness).** If w = x^p with p ≥ 2 then Cut(w) is invariant under the shift by n/p; hence
> p divides |Cut(w)| and Π(w) is a p-th power. Consequently **any property of Π(w) that fails on proper powers
> certifies primitivity.** [written proof; the three cases are walk.md Lemma 3 and balanced.md Lemma U3, whose
> proofs use nothing but the uniqueness of the factorisation.]

Two instances used below, both immediate from Lemma 0:

- **ULP** = {w : the multiset of piece lengths of Π(w) has a unique maximum}.
- **BIG** = {w : some piece of Π(w) has length > n/2} ⊆ ULP.

Both are **closed under rotation at every length** (Cut is rotation-equivariant), and closed under swap for
Δ ≠ 0; on the balanced slice swap turns the cyclic minimum into the cyclic maximum, so swap-closure fails there.
[Exhaustive check n ≤ 16: 0 rotation violations at every n; 0 swap violations at odd n; 16 at n = 8, 60 at n = 10,
2 720 at n = 16. BIG ∪ swap(BIG) and ULP ∪ swap(ULP) are sound and swap-closed, and only larger.]

## 1. The four published caps: exact hypotheses, and why none bites

| cap | exact hypothesis | does a U/T construction satisfy it? |
|---|---|---|
| **Prop P** (`R2/r5_generic.md` §3) | L ⊆ Q, CF, **Parikh-closed**: L = ψ⁻¹ψ(L) | **No.** T_C(M) and U_C(M) are closed under rotation and swap, never under permuting letters: `aabb` ∈ Cyc(a·Dyck·b) but `abab` ∉ Q. |
| **Theorem P_K** (`R2/r5_dense.md` §2) | L CF and **L ⊆ {w : gcd(occ_K(w)) = 1}** for one fixed K, occ_K = cyclic K-window counts | **No.** The soundness of T/U is not a count certificate. T(E′) contains words of every Δ, so it is not inside {gcd(occ_1)=1}; and it has density ≍ n^{−1/4} ≫ n^{−1/2}, so it *disproves* the conclusion, hence the hypothesis must fail. |
| **k-gram barrier / Theorem P** (`R4/reports/density4.md` §2) | L = {w : V_k(w) ∈ S} for a semilinear S — i.e. L is **defined by** its cyclic k-gram count vector | **No**, same reason, and `walk.md` §1 notes it explicitly: T counts *pieces at the running maximum*, which is not a window statistic. |
| **Prop K** (`R2/r6_build.md` §1) | L = fold(D) for a DFA D on the **fold-pair sequence** π_i = (w_i, w_{n−1−i}) | **No.** T/U read the word left to right against the walk, not against its own reversal; the fooling word u^{2j+1} has no analogue because the piece factorisation of u^{2j+1} is literally a (2j+1)-st power. |

So the published caps are not merely evaded by accident: **T(E′) is an explicit CF subset of Q of density
≍ n^{−1/4}**, so every cap of the form "CF ⊆ Q ⇒ O(2ⁿn^{−1/2})" is false, and the question is open precisely
because the four caps are all of that shape. The useful conclusion of §1 is negative: *do not look for a cap in
this family by strengthening any of the four.*

## 2. Theorem D: what actually caps the U/T family [written proof]

Fix C ≥ 2 and a **disjoint CF partition** σ_C of the first-passage piece set P = {za : z ∈ B} into C classes
(`balanced.md` §1: any such partition is sound, size-typing is one choice), and let
T_C(M) = Cyc(σ_C(M)) ∪ swap(Cyc(σ_C(M))) for M ⊆ A_C⁺. Let N(n, D) be the number of *canonical* words of length n
with D pieces, and for a canonical word let Φ(w) ∈ A_C^D be its type word. Write ν_{n,D} for the law of Φ under the
uniform measure on canonical words of length n with D pieces.

> **Theorem D (scale transfer).** For every n and every M ⊆ A_C⁺,
>
>   |T_C(M) ∩ Σⁿ| / 2ⁿ ≤ 2 · Σ_{D ≥ 1} P(Δ = D) · ν_{n,D}( Rot(M) ∩ A_C^D ) ≤ 2 · sup_{D ≥ 1} ν_{n,D}( Rot(M) ),
>
> with equality in the first inequality when M is closed under rotation. Here P(Δ = D) = C(n, (n+D)/2)/2ⁿ, the law
> of Δ itself.

*Proof.*
1. (Cycle lemma, `walk.md` Lemma 1 + §2.) Every w with Δ(w) = D ≥ 1 has exactly D canonical rotations, and all of
   them have the same type word up to rotation. Hence #{w : Δ(w) = D} = (n/D)·N(n, D), and the words of
   Cyc(σ_C(M)) with Δ = D are exactly the rotations of the canonical words whose type lies in Rot(M).
2. Therefore |Cyc(σ_C(M)) ∩ Σⁿ ∩ {Δ = D}| = (n/D)·N(n,D)·ν_{n,D}(Rot M) = 2ⁿ·P(Δ = D)·ν_{n,D}(Rot M).
3. Sum over D ≥ 1 and double for swap. ∎

**Corollary D1 (the T-half cannot create density).** If lim sup_n dens(T_C(M))(n) ≥ c > 0 then for every ε > 0
there are infinitely many n and some D ∈ [ε√n, ε^{−1}√n] with ν_{n,D}(Rot M) ≥ c/4.
*Proof.* ρ_n(D) = P(Δ = D | Δ ≥ 1) is the law of |Δ| conditioned to be positive; it puts mass ≤ O(ε) on
D ≤ ε√n and ≤ O(e^{−1/2ε²}) on D ≥ ε^{−1}√n. Choose ε so both are < c/4 and apply Theorem D. ∎
[MC check, `dist`: mean D/√n = 0.747, 0.801, 0.799, 0.783 at n = 200, 2·10³, 2·10⁴, 2·10⁵, against √(2/π) = 0.798.]

Since Rot(M) ⊆ Q_C is CF whenever M is, **Corollary D1 says the T-route turns "a positive-density CF subset of Q
at scale n" into "a positive-density CF subset of Q_C at scale √n", and nothing else.** It is a fixed point that can
be entered but not reached.

**Corollary D2 (the U-half is slice-bound).** U_C(M) ⊆ {Δ = 0}, so dens(U_C(M))(n) ≤ C(n, n/2)/2ⁿ = Θ(n^{−1/2}).
More generally any L whose certificate confines it to |Δ| ≤ f(n) has density O(f(n)·n^{−1/2}).

**Corollary D3 (finite mixed towers).** Every finite union of sets T_C(M) with M finite, U_C(M), and finite/regular
bases has density → 0. If M is finite with longest word L then ν_{n,D}(Rot M) = 0 for D > L, so by Theorem D
dens(T_C(M)) ≤ 2·P(Δ ≤ L) = O(L n^{−1/2}); U_C contributes O(n^{−1/2}) by D2; induction on the tower depth gives
MT_k → 0 for every fixed k. This **proves** the density claim that `balanced.md` §5 had to label
"modulo two outlines".

**Consistency check (and why Theorem D is the right abstraction).** For M = E′ = {Δ = ±1} one has
ν_{n,D}(E′) ≍ D^{−1/2}, so Theorem D gives dens(T(E′))(n) ≍ (√n)^{−1/2} = n^{−1/4}, and k-fold iteration gives
dens(T^k(E′))(n) ≍ n^{−2^{−(k+1)}} — exactly `walk.md` §2–§3, whose §3 was only an outline. Theorem D reproduces
both in one line and explains the exponent-halving: **each application of T replaces the length n by the type
scale √n.**

**Answer to the question posed.** Combining: for any finite mixture
L = ⋃_i T_{C_i}(M_i) ∪ ⋃_j U_{C_j}(M_j) with each M a fixed-alphabet CF subset of Q_{C},
dens(L)(n) ≤ Σ_i 2 sup_D ν(M_i) + O(n^{−1/2}). Positive density therefore requires one of the M_i to have positive
ν-measure at lengths D → ∞, i.e. the problem itself one scale down. **This is the cap, and the hypothesis that
bites is that the type alphabet A_C is a fixed finite set.** It is not a density bound — the family does reach
n^{−ε} for every ε — but a circularity, which is why no amount of enlarging C or stacking levels moves it.

## 3. The surviving gap, and two certificates in it

Theorem D is silent as soon as the type map depends on n. The smallest such map has **two classes with an
n-dependent threshold**: "piece of length > n/2" versus "the rest". That is BIG, and the weaker "unique maximum"
version is ULP.

**Soundness** is Lemma 0: a cyclic sequence that has a unique longest entry, or an entry longer than half the total,
is not a proper power. Checked **exhaustively**: every non-primitive word of length ≤ 21 is rejected by both.

```
n     non-primitive words   accepted by ULP   accepted by BIG
1..21        all                  0                 0
```
(`r8_density_pieces.py sound 21`; the counts of non-primitive words at n = 2…21 are 2, 2, 4, 2, 10, 2, 16, 8, 34, 2,
76, 2, 130, 38, 256, 2, 568, 2, 1036, 134 — 2 326 words in all, every one rejected by both certificates.)

**Density, exhaustive** (`dens`; dens(bal) and dens(prim) for calibration):

| n | 8 | 10 | 12 | 14 | 16 | 18 |
|---|---|---|---|---|---|---|
| ULP | .8750 | .8789 | .9111 | .9109 | .9285 | .9296 |
| BIG | .7812 | .6934 | .7793 | .7067 | .7727 | .7120 |
| \|Cut\| = 1 | .1562 | .1367 | .1230 | .1128 | .1047 | .0982 |
| balanced | .2734 | .2461 | .2256 | .2095 | .1964 | .1855 |

**Density, Monte Carlo** (`mc`, 600 samples; `dist`, 400 samples):

| n | 500 | 2 000 | 5 000 | 20 000 | 50 000 | 200 000 |
|---|---|---|---|---|---|---|
| ULP | .9967 | — | .9983 | — | 1.0000 | — |
| BIG | .6300 | .6100 | .6300 | .6400 | .6483 | .6575 |
| \|Cut\| = 1 | .0233 | — | .0033 | — | .0050 | — |

So **ULP is a sound rotation-closed certificate of density → 1**, and **BIG one of density ≈ 0.63**, both read off
the *same* canonical decomposition that T and U use. The limit for BIG is the law of max-jump/sum for an
α = 1/2 stable renewal (the piece-length law has P(|p| = 2s−1) = 2C_{s−1}4^{−s} ≍ s^{−3/2}, tail exponent 1/2), which
is non-degenerate; measured mean of max-piece/n is 0.636 at both n = 2·10⁴ and 2·10⁵. [density of BIG: proved
positive only as a limit statement about the stable law — labelled **computational** here.]

**Why these are not the old UMR.** `R2/r5_dense.md` Prop U shows that relaxing a unique-longest-*run* certificate to
compare against a **bounded** competitor set, or one confined to a window of width o(n/p), is unsound. BIG compares
one piece against the **total length of all the others at once**, so Prop U's hypothesis is not met, and BIG is
sound at every length (checked to 21). BIG is therefore the first positive-density sound certificate in this
repository that needs exactly **one** unbounded comparison, rather than a maximum over Θ(n) competitors
(UMR, `R2/r5_generic.md` Prop B), a counter along a fold (F_K, `R2/r5_dense.md`), a coupling of two Θ(n) counters
(L_A ⊆ G⁻, `R2/r6_build.md` Lemma SA), or a global count (D_k, `reports/r7_unifac.md` §2.4).

**On the fold region G⁻.** Combining U or T with G⁻ gains nothing: G⁻ is not known to be CF, L_A ⊆ G⁻ is *not* CF
(Prop N), and the operators cannot import it — a base M for T_C lives on the type word of length ≍ √n, where a fold
condition is finite-state and hence killed by Prop K. What G⁻ and BIG have in common is the shape of the missing
device: *one unbounded length comparison straddling a CF structure*. BIG is the cheapest instance of it found so far,
because the comparison is against a single contiguous block.

## 4. Is BIG context-free? Bounded slices cannot tell [computational]

Write L_big = {y v : y ∈ P, v ∈ P⁺ ∪ {ε}, |y| > |v|}; then Cyc(L_big) ∪ swap(·) is the Δ > 0 part of BIG, and the
whole of BIG is CF iff this piece is.

- **The comparison is visible in a bounded slice.** `slice 14 14`: for the words b^m a^{m+1}(baa)^k the canonical
  pieces are exactly (b^m a^{m+1}, baa, …, baa) and BIG holds **iff 3k < 2m+1** (verified for m, k ≤ 14, with the
  piece multiset checked at every point). The exponent set of the sub-slice, {(m, m+1, k) : 3k < 2m+1}, is *not*
  stratified: its cone is generated by (1,1,0), (1,3,0), (3,3,2), and every vector in it with at most two nonzero
  coordinates has k = 0, so each stratified component would have k bounded.
- **But the slice is shielded.** The ambient bounded language is b\*a\*(baa)\*, and off the tie j = m+1 the word is
  unbalanced, the T-decomposition changes, and BIG holds for *almost every* k. Same on the balanced side: for
  a^i b^j (ab)^k, BIG ⟺ **i > k** when i = j (verified i ≤ 8, k ≤ 9), while for i ≠ j every k ≤ 30 is accepted.
  A stratified component may therefore cross the diagonal (e.g. periods (1,0,1) and (0,1,0)) and still stay inside
  the slice. **So Ginsburg's theorem gives no contradiction, and BIG's CF status is OPEN** — the same verdict F_K
  and UMR received, for the same structural reason.

> **Lemma CF-BIG [OPEN, the exact remaining target].** Is there a context-free L ⊆ BIG with lim inf dens(L) > 0?
> Equivalently (it suffices): is {y v : y ∈ P, v ∈ P\*, |y| > |v|} context-free?

The visible obstruction is an arc-crossing one, and it is *not* a proof: the Dyck arcs inside the long piece y
separate y's prefix from its suffix, while the arcs that pay for v land in y's suffix; every non-crossing arc system
for the pair fails. A CFG is not obliged to realise the comparison by arcs, so this is an **[assessment]**.

## 5. What a positive answer would and would not give

- It would **not** refute the conjecture. By Theorem R / Cor R1 (`reports/balanced.md` §5), a CF L ⊆ Q meeting every
  primitive conjugacy class exists iff Q is CF; and by Cor R2 a *rotation-closed* L — which ULP, BIG, every T_C(M)
  and every U_C(M) are — meeting every class at length n must satisfy L ∩ Σⁿ = Q ∩ Σⁿ. Positive density is strictly
  weaker than that.
- It **would** kill the density intuition on the negative side outright: (Q½) is already false (`walk.md`), and
  DENSE-SOUND would then be settled affirmatively, which by `R2/r20_dense.md` Prop E makes FOLD vacuous and closes
  the ¬DENSE-SOUND route permanently.
- Note also the asymmetry Theorem D exposes: **density and coverage pull in opposite directions in this family.**
  U raises coverage (it closed all 62 of builder3's residual misses) while being pinned to a Θ(n^{−1/2}) slice; T
  raises density while losing coverage at each level, because it rescales n to √n.

## 6. Registry entry

1. **Aim:** decide whether a U-based or U/T-mixed construction can give a CF L ⊆ Q of positive density, after first
   checking which of the four published density caps applies.
2. **Proved:**
   - §1: none of Prop P, Theorem P_K, the k-gram barrier, Prop K applies to T_C or U_C; their hypotheses are listed
     exactly, and T(E′) refutes any O(n^{−1/2}) conclusion for the family.
   - **Theorem D** and Corollaries D1–D3: the exact density identity for T_C, the √n scale transfer, the
     Θ(n^{−1/2}) cap for U_C, and hence **density → 0 for every finite U/T-mixed tower** (this upgrades
     `balanced.md` §5 from "modulo two outlines" to a proof, and derives `walk.md` §3's exponent
     n^{−2^{−(k+1)}} in one line).
   - **Lemma 0** and the soundness of ULP and BIG at every length; exhaustive confirmation for n ≤ 21.
3. **Missing step:** Lemma CF-BIG (§4). Every known device for it needs one unbounded comparison straddling a CF
   structure, which is the same wall as FOLD-COUNTER (`R2/r6_build.md` §3) and Lemma CF-UF
   (`reports/r7_unifac.md` §2.4) — three independent targets, one missing device.
4. **Counterexamples / data:** BIG ⟺ 3k < 2m+1 on b^m a^{m+1}(baa)^k; BIG ⟺ i > k on a^i b^i (ab)^k; both slices
   shielded by their off-diagonal parts, so no non-CF proof via Ginsburg.
5. **Strength:** positive density is strictly weaker than "Q is CF" for rotation-closed families (Cor R2), so this
   is an honest intermediate target; Theorem D says the operator family is not the place to look for it.
6. **Reopen/kill:** the U/T family is **killed** for positive density by Theorem D (any fixed finite type
   alphabet). It reopens only with a type map whose classes depend on n — of which BIG is the minimal instance.

## 7. Status labels

| claim | label |
|---|---|
| §1 hypothesis table; T(E′) refutes every O(n^{−1/2}) cap for the family | written proof (one line each) |
| Lemma 0 (uniform soundness of Cut) | written proof (= walk.md L3 + balanced.md U3) |
| Theorem D (exact density identity for T_C) | **written proof** |
| Cor D1 (√n scale transfer), D2 (U slice cap), D3 (finite towers → 0) | written proof |
| T^k(E′) exponent 2^{−(k+1)} re-derived | written proof (given walk.md's ν_{n,D}(E′) ≍ D^{−1/2}) |
| ULP, BIG ⊆ Q | written proof; **exhaustive n ≤ 21, 0 acceptances of a non-primitive word** |
| dens(ULP) → 1, dens(BIG) ≈ 0.63 | computational (exhaustive n ≤ 18, MC to n = 2·10⁵); the limit for BIG is the stable-½ max/sum law, not proved here |
| BIG ⟺ 3k < 2m+1 and ⟺ i > k on the two bounded slices | computational (m,k ≤ 14; i ≤ 8, k ≤ 30) |
| bounded slices of BIG are stratification-compatible, so Ginsburg gives nothing | computational + written |
| Lemma CF-BIG | **OPEN** |
| main problem | OPEN |

**The step I trust least.** Not Theorem D itself (it is a cycle-lemma identity, and it reproduces walk.md's two
independently computed density exponents), but **Corollary D1's reading of it as a barrier**. Theorem D bounds
dens(T_C(M)) by sup_D ν_{n,D}(Rot M) for a *fixed* C and a *fixed* M. A construction that lets C grow with n, or
that takes an infinite union ⋃_C T_C(M_C) in which no single term carries positive density but the union does, is
not covered — I bounded each term, not the union, and the union of infinitely many CF languages need not be CF but
also need not be excluded by any argument given here. The second-least-trusted step is the claim that
dens(BIG) is bounded away from 0 as n → ∞: the Monte Carlo is flat at 0.61–0.66 over two decades and the stable-law
heuristic predicts a non-degenerate limit, but I did not prove that the limit is positive.
