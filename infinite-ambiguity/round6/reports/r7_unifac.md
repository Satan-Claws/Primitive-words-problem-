# r7_unifac — the two classes left open by `R2/r20_dense.md` §3: unique-factor certificates and UMR_cyc

New mechanism (stated first, as the rules require): a **counting criterion for uniqueness** (Lemma UF-R below) in place of
ET's extreme-value step. It is not an extension of ET; it is used to prove that ET-type arguments **cannot** reach class (ii),
and to replace the "seam" diagnosis of class (iii) by the correct one.

Script: `scripts/r7_unifac_check.py` (output `scripts/r7_unifac_out.txt`, ~2 min, 1 core).

Notation. Σ = {a,b}. For k ≥ 1 and w ∈ Σⁿ, the *cyclic k-factors* are the n windows w[p…p+k−1] (indices mod n).
UF_k = {w : some cyclic k-factor occurs exactly once}; AD_k = {w : all n of them are distinct}; D_k(w) = #distinct ones.
UMR_cyc = {w : the longest cyclic b-run is attained by exactly one run}. All three are rotation-invariant;
UF_k ⊆ Q and UMR_cyc ⊆ Q (w = u^q ⇒ every cyclic occurrence repeats at distance n/q).

## Verdict

1. **(ii) Unique-factor certificates: ET cannot be extended, and no pumping/Ogden/Bader–Moura/interchange argument can
   either** [written proof; Lemma UF-R + Cor UF-B]. The reason is not a missing near-tie; it is that the certificate is
   *restored by the surgery itself*. The branch "extend ET to cover them" is therefore **closed negatively**.
   What is left is purely a construction problem, stated exactly in §2.4.
2. **(iii) UMR_cyc: the seam is NOT the essential obstruction** [written proof for the two negative parts; the cap is an
   assessment backed by MC]. Two independent facts:
   - a regular partition by wrap position cannot anchor the pieces, for a *counting* reason: anchored sets have density
     Θ(1/n) while UMR_cyc has density ≈ 0.71 (Prop S1);
   - even granting a complete solution of the seam, the repaired argument (Theorem ET-cyc) excludes only the words with an
     **exact tie** at the second run level, a set of density ≈ 0.35. ET's density engine needs the excluded event to have
     probability → 1 (for LeadMax it does: ε(g) ≈ 2^{−g}); exact ties never give that. So ET caps at
     dens Rot(L) ≲ 0.65 and can never contradict rotation-density.
   The real obstruction is the one named in `STOP_REPORT.md` §3: **an unanchored predicate is surgery-robust, and ET needs a
   fragile one.** Anchoring is what makes LeadMax fragile, and anchoring is exactly what no regular partition can supply.

Neither class yields to ET. Both are now *decided* in the sense asked: not by killing them, but by proving that the
negative mechanism available is inapplicable, and by naming the single remaining positive target (§2.4).

## 1. Scope of class (ii): the certificate set is maximal, not marginal

- For k = n, "some cyclic k-factor occurs exactly once" *is* primitivity, so UF_n = Q. The class is meaningful only with
  k = k(n) small; `R2/r20_dense.md` fixes the Hamming scale k ≈ 2 log₂ n.
- dens(UF_k) → 1 already at k = log₂ n, and dens(AD_k) → 1 for k ≥ 2 log₂ n + ω(1) (expected collisions ≤ n²2^{−k}).
  MC [T2]: at n = 1024, dens UF_k = 1.000 for k = 10 and k = 22; dens AD_22 = 0.92. Exhaustively at n = 16, k = 8 [T4]:
  UF_8 contains 65280 of 65536 words (exactly the words of period ∤ 8), all primitive.
- So among the sound certificate classes of `r20_dense.md` §3 this is the **largest** one: the constraint L ⊆ UF_k costs
  o(1) density. A proof that it has no rotation-dense CF subset is correspondingly close to ¬DENSE-SOUND.

## 2. Lemma UF-R and the barrier (class (ii))

### 2.1 Lemma UF-R (block survival) [written proof; MC-checked, 0 violations in 7884 surgeries, T3]

Let w ∈ AD_k. Let w′ ∈ Σ^{n′} be assembled from blocks S₁,…,S_r, each a cyclic factor of w, occupying **pairwise disjoint**
position sets of Z_n, together with μ further arbitrary letters, in any order. Let
P = {p ∈ Z_{n′} : the length-k window of w′ at p lies inside one block and is k consecutive positions of w}.
Then |P| ≥ n′ − μ − r(k−1), and

> **if 2|P| > n′ then some cyclic k-factor of w′ occurs exactly once; hence w′ ∈ UF_k ⊆ Q.**

*Proof.* The |P| windows are pairwise distinct strings: they are cyclic k-factors of w at distinct positions and w ∈ AD_k.
Fix p ∈ P and suppose its window also occurs at q ≠ p in w′. Then q ∉ P, else two candidates would coincide. A position q
carries one string, so it can serve as the repeat of at most one p ∈ P. There are n′ − |P| positions outside P, so at most
n′ − |P| candidates are repeated. If |P| > n′ − |P| some candidate is unique. ∎

(Consistency check: w′ = v² has every factor repeated, and indeed |P| ≤ n′/2 there — a block of length > n′/2 + k inside a
square contains two equal k-windows, contradicting AD_k.)

### 2.2 Corollary UF-B (surgery immunity) [written proof]

Take k = k(n) = O(log n). If r + μ = o(n/log n) then 2|P| > n′ holds for all large n, so **w′ ∈ UF_k**. In particular, for
every w ∈ L ∩ AD_k:
- every Bar-Hillel/Ogden pump w_t = αβ^tγδ^tε with |β|+|δ| ≤ (1−ε)n (r ≤ 5 blocks; for t ≥ 2 count each position of w once,
  the duplicated copies only enlarge the "outside P" set, and 2(n − r(k−1)) > n + (t−1)(|β|+|δ|) still holds);
- every interchange-lemma swap x_s y_t v_s with |y| ≤ (1/2 − ε)n (r = 2, μ = |y|);
- every Bader–Moura or linear-rectangle transplant with O(1) windows,

again lies in UF_k. So the surgery can never produce the required contradiction. Since AD_k is rotation-invariant of
density 1 − o(1), a rotation-dense L has all but an o(1) fraction of its rotation class inside AD_k: the immune part is
everything. **No ET-style argument reaches class (ii).** The threshold r + μ = Ω(n/log n) is exactly the window threshold
`R4/reports/f2.md` §2 found for interchange attacks on CL4 — the same wall, reached from the opposite side.

### 2.3 Why near-ties were the wrong diagnosis

`r20_dense.md` §2 says ET fails here because "near-ties vanish at the Hamming scale". That is true but not the obstruction:
even if near-ties were abundant, Lemma UF-R shows the predicate would still be restored after every bounded surgery. The
obstruction is robustness of the predicate, identical in kind to the one found for UMR_cyc in §3.

### 2.4 The exact remaining lemma for class (ii)

> **Lemma CF-UF.** There is a context-free L with Rot(L) of positive density and D_k(w) > n/2 for every w ∈ L,
> k = ⌈2 log₂ n⌉.

Soundness is immediate and holds at every length: w = u^q ⇒ D_k(w) ≤ n/q ≤ n/2 (so the hypothesis gives L ⊆ Q), and
D_k(w) > n/2 ⇒ some k-factor occurs once (Σ multiplicities = n). Exhaustively at n = 16, k = 8 this criterion already
certifies 65280 of 65536 words, all primitive [T4]. Nothing here is "unique run"-shaped, so ET and Cor ET do not touch it.

**Strength.** Lemma CF-UF ⇒ DENSE-SOUND, which by `r20_dense.md` Prop E makes FOLD vacuous and permanently closes the
¬DENSE-SOUND route. Its negation is implied by ¬DENSE-SOUND, hence is **weaker** than "Q is not context-free"; it is not
known to follow from it. Recommendation: the class should be attacked on the **positive** side only. The visible difficulty
is that every known CF device verifies at most one unbounded comparison per derivation, while D_k > n/2 is a global count;
no non-CF-ness proof is in sight, and §2.2 says none of the standard tools can supply one.

## 3. UMR_cyc (class (iii)): the seam is technical, the robustness is essential

### 3.1 Prop S1 (no regular partition anchors UMR_cyc) [written proof; MC]

ET's hypothesis is L ⊆ LeadMax_c, i.e. the champion run occupies a **fixed** position. Let A_r = {w : the maximal cyclic
b-run starts at position r}. By rotational symmetry dens(A_r ∩ Σⁿ) = E[#maximal runs]/n = Θ(1/n) — MC [T1]: at n = 512,
n·dens(LeadMax_b) = 1.28; at n = 4096 no hit in 1500 samples. Meanwhile dens(UMR_cyc) ≈ 0.71 at n = 512 and 4096 [T1].
Hence UMR_cyc ∩ Σⁿ cannot be covered by any fixed finite number k of anchored sets: k·Θ(1/n) < 0.7 for large n. A partition
by wrap position is regular with boundedly many classes and does not move the champion, so **its pieces are not anchored**
and ET does not apply piecewise. ∎ The partition is harmless (it preserves CF-ness and the ambiguity bound), simply useless.

### 3.2 Theorem ET-cyc (what ET does give, unanchored) [written proof of the spine part]

For w ∈ UMR_cyc with champion R₁ = [s, s+m) and other-run multiset S, let M = max S.
- *Fragility test.* Replacing the content of R₁ by a run of length v leaves the word in UMR_cyc iff max(S ∪ {v}) is
  attained once. If M is attained **once**, every v ≠ M is safe: the predicate is robust and ET's Claim 1 (short pieces)
  **fails outright** — the grammar may put arbitrarily long pieces inside R₁.
- If M is attained **≥ 2 times**, exactly the levels v ≤ M are unsafe, so Claim 1 holds in the form
  s < (m − M) + C; with m − M ≤ g this gives pieces < g + C and a spine of h ≥ m/(2(g+C)) nodes (both endpoints of R₁ may
  be used; one of the two families has half of them). Steps 4–6 of ET then run verbatim, with "R₂, R₃ both survive ⇒ two
  equal maximal runs ⇒ w₀ ∉ UMR_cyc" in place of ET's single-competitor contradiction.

So ET-cyc = ET under the extra hypothesis **"the maximum of the non-champion runs is attained at least twice, within g of
the champion"**.

### 3.3 The seam, exactly [written; one case open]

Pumping down joins the b-run ending at r_i to the b-run starting at r_j+1, a new run of length p_i + q_j, which can exceed
M and become a new *unique* champion. But r_k lies in a single run, so p_k + q_k ≤ M for every k. Hence **any pair with
p_i ≤ p_j, or with q_j ≤ q_i, is seam-safe** (p_i + q_j ≤ p_j + q_j ≤ M, resp. ≤ p_i + q_i ≤ M), and a merged run of length
exactly M only enlarges the tie. The only bad configuration is an antitone staircase along one nonterminal class
(p strictly decreasing and q strictly increasing); nothing yet excludes a grammar from realising it. This is a
**technical, not structural**, residue — and it is moot, by §3.4.

### 3.4 The cap (why the seam does not matter) [assessment; MC]

ET-cyc excludes only words satisfying the §3.2 hypothesis. Its density is bounded by P(unique champion, second level tied),
measured at 0.359 (n = 512) and 0.345 (n = 4096) [T1] — a constant, bounded away from 1, because it demands an **exact**
tie. Letting g → ∞ cannot raise it. Therefore even a complete repair of §3.3 yields only

> dens Rot(L) ≤ 1 − 0.35 + o(1) ≈ 0.65 for context-free L ⊆ UMR_cyc,

which does not contradict rotation-density. Contrast Cor ET on LeadMax, where the excluded event has probability
1 − ε(g), ε(g) ≈ 2^{−g} → 0. **The distinguishing feature is fragility, not the seam.**

### 3.5 Partial positive note [written proof]

Inside a 3-run bounded region the class *is* rigid: if L is CF then L ∩ b\*ab\*ab\*a is CF and bounded, so by
Ginsburg's stratification theorem its exponent set is a finite union of stratified linear sets. Periods maintaining
m = j + 1 must have equal first two coordinates, so they lie in {(1,1,0), (0,0,1)}; (0,0,1) is unbounded in the third
coordinate and breaks k ≤ j, and without it the third coordinate is bounded. Hence no CF subset of UMR_cyc contains
{b^{m}ab^{m−1}ab^{u+1}a : u ≤ m−2} for unbounded m. This is evidence for ET-cyc's conclusion, but only in the bounded-run
region, which carries density 0 — it cannot be bootstrapped to Σⁿ.

## 4. Status

| claim | label |
|---|---|
| UF_n = Q; dens UF_k → 1 at k ≈ log₂ n; dens AD_k → 1 at k ≈ 2log₂ n | written + MC/exhaustive (T2, T4) |
| Lemma UF-R (block survival, 2\|P\| > n′ ⇒ w′ ∈ UF_k ⊆ Q) | **written proof**; 0/7884 violations (T3) |
| Cor UF-B: no pump/Ogden/interchange/Bader–Moura argument can refute L ⊆ UF_k; threshold Ω(n/log n) | **written proof** |
| "extend ET to unique-factor certificates" | **closed negatively** |
| Lemma CF-UF (the one remaining target; D_k > n/2 is sound at every length) | open; soundness written |
| Prop S1: anchored sets have density Θ(1/n), UMR_cyc ≈ 0.71 ⇒ no regular partition anchors | written proof + MC (T1) |
| Theorem ET-cyc (ET runs unanchored under an exact tie at the second level) | written proof |
| Seam: safe whenever p_i ≤ p_j or q_j ≤ q_i; only the antitone staircase is open | written proof |
| ET-cyc density cap ≈ 0.65, so the seam is irrelevant | assessment + MC (T1) |
| main problem | OPEN |

**Least-trusted step.** The cap in §3.4 is a statement about *this* mechanism, not a theorem about all arguments: it assumes
any ET-style proof must obtain its long spine from Claim 1, i.e. from the fragility of the predicate at the champion. A
mechanism that produces a spine without a fragility test would escape it. Everything labelled "written proof" above is
independent of that assumption.
