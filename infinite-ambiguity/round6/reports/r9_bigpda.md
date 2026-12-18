# r9_bigpda — the one-sided language L_big is NOT context-free; what that leaves of BIG

**New mechanism (stated first, as the rules require): run Ginsburg's stratification test on the *one-sided*
(non-rotated) language instead of on BIG.** Every earlier slice computation was done on BIG itself, which is
rotation-closed and therefore shielded (Theorem O); the shield is produced *by the rotations*, so it disappears
the moment one fixes the canonical rotation. On the fixed rotation the test is no longer vacuous, and it bites.

Scripts (all independent of `r8_density_pieces.py`, `r9_bignocf_core.py`, `r9_ulp_core.py`; one core, each run
under 70 s): `scripts/r9_bigpda_core.py` (cut set, BIG, L_big, 3-block slice; `verify`, `s3`, `s4`),
`scripts/r9_bigpda_slice4.py` (`form`, `dirs`), `scripts/r9_bigpda_delta.py` (`dcap`, `five`).

Cut rule: the brief's **forward** rule throughout (Δ > 0: t is a cut iff S_s > S_t for all s ∈ (t, t+n];
Δ = 0: cyclic minima; Δ < 0: the cuts of swap(w)). Independent reimplementation, cross-checked against an
O(n²) naive version for every word of length ≤ 13, and `BIG ∩ {Δ>0} = Cyc(L_big)` re-verified **exhaustively
for every word of length ≤ 18** (0 violations), together with soundness (all 1 154 non-primitive words rejected).

## Verdict

**The construction the task asks for does not exist.** `r9_bignocf` Lemma 1 and `r8_density.md` §4 both propose
L_big = {y v : y ∈ a·Dyck, v ∈ P\* , |y| > |v|} = {u : S_t ≥ 1 ∀t ≥ 1, max{t : S_t = 1} > |u|/2} as the object to
build a PDA for ("it suffices", r8 §4). **Theorem N1: L_big is not context-free.** So that sufficient condition
is refuted, and with it the whole "guess the first passage, push, verify it exceeds half" plan — no bookkeeping
trick rescues it, because the obstruction is in the language, not in the automaton. BIG itself stays **OPEN**:
CFLs are closed under Cyc but not under Cyc⁻¹, and §2 shows the gap is real *at the level of the slice*
(L_big ∩ a\*b\*a\* is not CF while BIG ∩ a\*b\*a\* is, by Cor S1′). I found **no** positive-density CF subset;
§4 says exactly which wall the natural constructions hit. I claim no resolution of the main problem.

## 1. Theorem N1: L_big is not context-free [written proof]

> **Lemma N0 [written proof; exhaustive i, j, k ≤ 26, 0 mismatches — `s3 26`].**
> For i + j + k ≥ 1,  a^i b^j a^k ∈ L_big ⟺ (**i = j+1, j ≥ 1, k ≤ 2j**) or i+j+k = 1.

*Proof.* L_big needs S_t ≥ 1 on [1,n], so i ≥ 1 and the valley i−j ≥ 1, i.e. j ≤ i−1. Level 1 is visited at
t = 1 and, on the descent, only if i−j ≤ 1; the final ascent never returns to 1. So if j < i−1 then
m := max{t : S_t = 1} = 1 and 2m > n forces n = 1; if j = i−1 the descent bottoms at level 1 at t = i+j = 2j+1,
which is the last visit, so m = 2j+1 and 2m > n = 2j+1+k ⟺ k ≤ 2j. ∎

> **Theorem N1.** L_big is **not** context-free. Equally, {y v : y ∈ P, v ∈ P\*, |y| > |v|} is not context-free
> (under either cut rule: the backward-rule version is its reversal, by `r9_bignocf` Lemma 0, and CF is
> reversal-closed).

*Proof.* L_big ∩ a\*b\*a\* is CF if L_big is. Its exponent set is, by Lemma N0,
E = {(j+1, j, k) : j ≥ 1, 0 ≤ k ≤ 2j} ∪ {(1,0,0), (0,0,1)}.
By Ginsburg's theorem a bounded CF language has an exponent set that is a finite union of **stratified** linear
sets — in particular every generator has at most two nonzero coordinates. Let u + ℕg₁ + … + ℕg_s ⊆ E be one
component and g ≠ 0 a generator. For large t the point u + tg has unbounded coordinates, so it lies in the main
family, whence **g₁ = g₂** (the relation i = j+1 is preserved) and 0 ≤ u₃ + tg₃ ≤ 2(u₂ + tg₂) for all t, whence
g₃ ≤ 2g₂. If g₂ = 0 then g₁ = 0 and g₃ ≤ 0, so g = 0. Otherwise g₁ = g₂ > 0, the support already has two
elements, and the stratification bound forces **g₃ = 0**. So in every component the third coordinate is constant;
a finite union therefore has k bounded. But (j+1, j, 2j) ∈ E for every j, so k is unbounded. Contradiction. ∎

Note what the proof uses: *one* comparison, but attached to a coordinate (the tail a^k) that no generator can
move. The rotation closure is exactly what removes this rigidity — see §2.

## 2. Why BIG does not inherit it, made explicit

Cyc does not reflect context-freeness, and here one sees the gap inside a single slice:

| language | ∩ a\*b\*a\* exponent set | CF? |
|---|---|---|
| L_big | {(j+1, j, k) : k ≤ 2j} | **no** (Theorem N1) |
| BIG = Cyc(L_big) ∪ swap(·) | {i+k ≤ 3j+1, j ≤ 3(i+k)+1} | **yes** (`r9_bignocf` Cor S1′) |

The rotations a^p b^j a^q, p+q = i+k, that re-enter the slice turn the rigid pair (i, k) into the single
quantity i+k, which (3,1,0) and (0,1,3) can both move. (Independently reconfirmed: `s3 26` reproduces Cor S1′
with 0 mismatches, so Theorem S1 is now verified by a second implementation.)

## 3. The 4-block slice a\*b\*a\*b\*: exactly solved, and Ginsburg is vacuous there too

> **Theorem S4 [written proof; exhaustive i,j,k,l ≤ 20 — 139 384 points of E, 0 mismatches — `form 20`].**
> Put n = i+j+k+l, Δ = i−j+k−l. For Δ > 0,
>
> **a^i b^j a^k b^l ∈ BIG ⟺ [ 2Δ−2 < n and (k ≤ l or i ≤ j) ] or [ i > j and k > l and 4·max(j,l)+2 > n ].**
>
> For Δ < 0 apply the same to (j,k,l,i) (swap, then rotate). For Δ = 0: BIG ⟺ i ≠ j or i ≠ k.

*Proof (Δ > 0).* By Lemma 1 of `r9_bignocf`, w ∈ BIG iff some rotation is in L_big; a rotation starting in a
b-block fails S₁ ≥ 1, so it starts at offset p in the first a-block, giving a^{i−p}b^j a^k b^l a^p (or, from the
second a-block, the same with (k,l,i,j)). Positivity needs p ≤ i−j−1 and p ≤ Δ−1. The walk has two valleys, so
the last visit to level 1 is: n−p if Δ−p = 1; else 2j+1 if i−p−j = 1; else 1. Maximising 2m−n over p gives the
two displayed clauses (p = Δ−1, condition n > 2p; and p = i−j−1, condition 4j+2 > n), and the (k,l,i,j) copy
gives the 4l+2 variant. Δ = 0: the cyclic minimum is unique unless i = j, and then the two pieces have lengths
2i and k+l = 2k. ∎

> **Lemma D (Δ-cap) [written proof; exhaustive n ≤ 17 — `dcap 17`, 0 violations].** w ∈ BIG ⟹ **2|Δ(w)| ≤ n+1.**

*Proof.* For Δ > 0 the cut set has exactly Δ elements (cycle lemma), so the Δ pieces partition n with one of
length L > n/2 and the rest ≥ 1 each: n ≥ L + (Δ−1) > n/2 + Δ − 1. Δ = 0 is trivial, Δ < 0 is swap. ∎

> **Corollary D′ (generator cap, any bounded slice).** If u + ℕg ⊆ E(BIG ∩ u₁\*…u_m\*) then, with
> w_g = u₁^{g₁}…u_m^{g_m},  **2|Δ(w_g)| ≤ |w_g|**. (Divide 2|Δ(u)+tΔ(g)| ≤ n(u)+t·n(g)+1 by t → ∞.)

> **Theorem NI.** On a\*b\*a\*b\* no generator has support {1,3} or {2,4}: such a g has w_g a power of a single
> letter, so |Δ(w_g)| = |w_g| > |w_g|/2, contradicting Cor D′. Since {1,3}/{2,4} is the *only* interleaving
> pattern available in four coordinates, **Ginsburg's second condition is vacuous on a\*b\*a\*b\***, and the
> slice cannot refute BIG by interleaving. [written proof]

This kills `r9_bignocf`'s **Target I** in its most natural instance, and Cor D′ constrains every other instance:
both members of an interleaving pair must be *near-balanced* blocks. A census of the genuine (unbounded-t)
≤2-nonzero directions confirms the picture — 28 of them, supports exactly {1,2}, {2,3}, {3,4}, {1,4}
(`dirs 6`); the one 3-nonzero extreme ray of the main region's cone, (1,1,2,0), is again shielded, being
⅓(3,1,0,0) + ⅔(0,1,3,0). [computational]

**And the search for interleaving pairs is hopeless in general**, which is worth recording:
|Δ(w)| = 1 ⟹ one cut ⟹ one piece of length n ⟹ w ∈ BIG. So **{|Δ| = 1} ⊆ BIG** is a CF subset present in every
slice, and it supplies interleaving pairs freely: on a\*b\*a\*b\*a\* the grid
a^s b^t **a** b^s a^t (base (0,0,1,0,0), generators (1,0,0,1,0) on {1,4} and (0,1,0,0,1) on {2,5}) lies in BIG
for all s,t — it has Δ ≡ 1. A scan found 76 010 such non-degenerate grids with s,t ≤ 8 (`five 8 4`), all of them
of this kind. Exhibiting an interleaving *subset* proves nothing; only a global argument of the Theorem N1 shape
(every generator misses a coordinate that is unbounded) can work.

## 4. The positive side: the nesting construction and the exact reason it has density 0

The CF-friendly way to pay for |y| > |v| is to nest: write the long piece as a·C₁…C_r with C_i = a·Dyck·b its
top-level components, and pair the i-th component with the (|v|+1−i)-th letter of v.

> **Prop C [written proof].** For every regular R ⊆ P\*, the language
> L_R = {a C₁…C_r v : C_i top-level Dyck components, v ∈ R, |v| ≤ r} is context-free and L_R ⊆ L_big ⊆ BIG ⊆ Q.
> *Grammar:* S → aF, F → CF | N_q, N_q → C N_{q′} x (x ∈ Σ, q′ the state of a DFA for reverse(R)), N_f → ε,
> C → aDb, D → Dyck. Soundness: |v| ≤ r ≤ |z|/2 so |az| > |v|, and z Dyck makes |az| the last visit to level 1.

The pairing arcs leave the component closers (depth 1, so crossed by no Dyck arc) and nest into v **in reverse
order**; therefore *any* arc internal to v would cross them. That is why R must be regular, and it is fatal.
A regular R ⊆ P\* has census Θ(k^d λ^k) on each residue class; λ = 2 would give R positive density in Σ^k,
impossible since |P\* ∩ Σ^k| ≍ 2^k k^{−1/2}. Hence λ < 2 and R is an exponentially thin part of P\*, so
dens(Cyc(L_R)) → 0 exponentially while dens(BIG) ≈ 0.63 — the rotation closure multiplies both by the same
n/Δ and cannot repair an exponential loss. The mass of BIG sits exactly on the words whose v has height ≍ √n.
**One stack cannot carry both v's height and the length comparison, and the two cannot be nested in either
rotation.** [assessment; the census step is a written proof]

Combined with Theorem N1 (the comparison is rigid once the rotation is fixed) my assessment is that **BIG is
not context-free**, and that the proof must come from a global stratification argument on a slice where the
rotations cannot re-parametrise, i.e. where two different blocks of the *same* letter must grow — exactly what
Cor D′ forbids for a single generator but not for a base point.

## 5. Registry entry

1. **Aim:** build a PDA/grammar for BIG via L_big, or a positive-density CF subset.
2. **Proved:** **Theorem N1** (L_big is not CF; so `r8_density.md` §4's "it suffices" reduction is refuted and
   the PDA plan is impossible); Lemma N0 (L_big on a\*b\*a\*, exactly); **Theorem S4** (BIG on a\*b\*a\*b\*,
   exactly, all three sign regions); **Lemma D** (BIG ⟹ 2|Δ| ≤ n+1) and **Cor D′** (every generator of every
   bounded slice is near-balanced); **Theorem NI** (no interleaving on a\*b\*a\*b\*: Target I dead there);
   **Prop C** (an explicit CF family inside BIG, with the exact reason it cannot reach positive density).
   Independent re-verification of `r9_bignocf` Lemma 1, Theorem S1 and Cor S1′, and of BIG's soundness, to n = 18.
3. **Missing step:** Lemma CF-BIG stays OPEN; the positive-density target is untouched.
4. **Counterexamples / data:** {|Δ|=1} ⊆ BIG makes interleaving grids free in every ≥4-block slice (76 010 found
   on a\*b\*a\*b\*a\*), so slice searches for interleaving pairs are worthless.
5. **Strength:** N1 is a negative result about a *route*, not about BIG; S4/NI close the natural 4-block slice.
6. **Reopen/kill:** **kill** (i) PDAs/grammars for L_big and for {yv : |y|>|v|} in either cut rule, (ii) the
   a\*b\*a\*b\* slice, (iii) searching for interleaving generator pairs as evidence. Reopen only with a *global*
   argument of the N1 shape, on a slice in which some unbounded coordinate is immovable by all generators.

## 6. Status labels

| claim | label |
|---|---|
| cut set / BIG re-implementation; BIG ∩ {Δ>0} = Cyc(L_big); soundness | written proof + **exhaustive n ≤ 18** |
| Lemma N0 (L_big on a\*b\*a\*) | written proof; exhaustive i,j,k ≤ 26 |
| **Theorem N1 (L_big is not CF)** | **written proof** (Ginsburg, necessity direction) |
| Theorem S4 (BIG on a\*b\*a\*b\*) | written proof; exhaustive i,j,k,l ≤ 20 (139 384 points) |
| Lemma D (2\|Δ\| ≤ n+1), Cor D′, Theorem NI | written proof; Lemma D exhaustive n ≤ 17 |
| direction census on a\*b\*a\*b\* (supports {1,2},{2,3},{3,4},{1,4} only) | computational (box ≤ 3, rays to t = 10⁹ via the closed form) |
| Prop C (L_R is CF, ⊆ BIG) | written proof |
| dens(L_R) → 0 for regular R; "one stack cannot do both" | written proof for the first; **assessment** for the second |
| BIG is not context-free | **conjecture** |
| Lemma CF-BIG, main problem | OPEN |

**The step I trust least.** Not Theorem N1's algebra but its *interface*: N1 refutes exactly the language that
r8 §4 and r9 Lemma 1 define, and those two define it with **different cut rules** (backward vs forward). I
checked that the two are reverses of each other and that CF is reversal-closed, so the refutation transfers; but
if some third report has yet another normalisation of "the first piece", N1 is about my stated L_big only — the
displayed set-builder form, re-verified against brute force to n = 18, is the definitive statement.
Second-least: Theorem S4's Δ = 0 branch, where the cut rule switches to the cyclic minima (the same tie
`r9_bignocf` flags); it is verified only to 20, and Theorem NI does not depend on it. Third: the direction
census searched generators with coordinates ≤ 3; a generator with a larger entry would not affect Theorem NI
(which is a written proof) but would change the shield picture.
