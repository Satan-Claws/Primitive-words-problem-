# r9_ufk — the (UF target): UF_k is **not** pump-immune. The negative route is open, not blocked

New mechanism (stated first, as the rules require): **doubled defects**. A cyclic word of the form
`ρ^a C ρ^c C` (one primitive root ρ, one connector C, a ≠ c) is primitive, yet *every* cyclic k-window of it
occurs at least twice, because the two copies of C carry identical k-neighbourhoods — the two ρ-runs differ in
length, but a window of length k cannot see the difference. This is neither ET (no fragility, no extremal tie)
nor Theorem B (no type partition) nor Theorem DK (no counting): it is a *uniqueness-killing* construction, and
it is realised by a **Bar–Hillel pumped family**.

Script: `scripts/r9_ufk_check.py` (T1–T4, ~5 min, 1 core). Definitions are exactly `r7_unifac` §0:
UF_k = {w : some cyclic k-factor occurs exactly once} ⊆ Q, k1(n) = ⌊log₂n⌋+1, k2(n) = ⌈2log₂n⌉.

## Verdict

1. **The (UF target) is a genuine sub-lemma, not a restatement of the main problem** [written proof, Prop RUN].
   UF_{k} ⊊ Q at every length n ≥ 4k+1, at both scales k1 and k2 (verified to n = 4097, T1). So "no CF
   rotation-dense L ⊆ UF_k" is strictly weaker than ¬DENSE-SOUND and does not imply "Q is not CF"; it is a
   legitimate target. (It had to be checked: the n ≤ 19 census of `r8_dk` §2 shows UF_{k2} ∩ Σⁿ = Q ∩ Σⁿ for all
   n ≤ 19, so small-n evidence alone would have suggested the target *is* the whole problem.)
2. **The main premise of the task sheet is false** [written proof + exhaustive test, Prop D, T3].
   "Pumping preserves UF_k (Lemma UF-R), so Theorem DK's mechanism does not transfer" is correct for *bounded*
   surgery and for `r8_dk`'s particular family T6, but **not in general**:
   > **Corollary PI⁻.** `L_F = {0^i 1 0^{i+1} 1 : i ≥ 1}` is an infinite **linear, unambiguous CF** language with
   > `L_F ⊆ Q` and `L_F ∩ UF_{k(n)}` **finite**, for k = k1 and for k = k2.
   `L_F` is literally a pumped family: u = ε, v = 0, w = 1, x = 0, y = 01, z_i = u v^i w x^i y. So iterated
   pumping *can* destroy UF_k while preserving primitivity. **The pumping route to the (UF target) is therefore
   not blocked**, contrary to `r7_unifac` §2.2's reading and to the premise of this task. What Lemma UF-R
   really gives is a *majority principle* (§2.3), not immunity.
3. **What a negative proof must now do is explicit** [written proof + MC, Theorem AN, Conjecture J].
   Along any pumped family the UF certificate is **anchored**: for large i every unique k-window of
   z_i = uv^iwx^iy starts at one of ≤ |u|+|w|+|y|+2(k−1) = O(k) positions out of n_i, all within k of a junction
   (Theorem AN). A negative proof must force a pumped family whose junction windows all repeat; by T3 **every**
   such family found is of the doubled-defect shape ρ^a C ρ^c C (390/390 distinct violating cyclic words,
   |parts| ≤ 2, 4 ≤ i ≤ 12). The missing step is Conjecture J (§3.2) plus a device forcing a grammar for a
   rotation-dense L into that shape. I did not close it.
4. **BIG does not certify UF_k, and neither do the Prop-D words** [written]. For w = 0^i 1 0^{i+1} 1, Δ = 2i−1,
   so the first-passage decomposition has 2i−1 pieces of total length 2i+3: the longest piece is ≤ 5 < n/2, so
   w ∉ BIG. The one-unbounded-comparison device of `r8_density` is *not* the device that certifies UF_k; it is
   simply disjoint from the known UF_k-violators near this shape. (Whether BIG ⊆ UF_k is untested.)

**Main target: OPEN.** I moved it from "blocked by surgery-immunity" to "open with a named mechanism".

## 1. Prop RUN — UF_k is a proper subset of Q [written proof; exhaustive T1]

> **Prop RUN.** Let w be a cyclic word, every maximal run of which has length ≥ k, and which has ≥ 2 maximal runs
> of each letter. Then every cyclic k-window of w occurs ≥ 2 times, i.e. **w ∉ UF_k**.

*Proof.* Every run has length ≥ k, so a window of length k meets at most two consecutive runs and is therefore
of the form c^s c̄^{k−s}, 0 ≤ s ≤ k. For s = k: each of the ≥ 2 maximal c-runs has length ≥ k and contributes an
occurrence of c^k at a distinct position. For 1 ≤ s ≤ k−1: c^s c̄^{k−s} occurs at every c→c̄ transition (the
c-run supplies s ≤ k letters, the c̄-run supplies k−s ≤ k), and there are ≥ 2 transitions. ∎

*Witness.* w = 0^k 1^k 0^k 1^{n−3k} with n ≥ 4k+1. The cyclic run-length sequence (k,k,k,n−3k) has no period
dividing 4 properly unless n = 4k, so w is primitive; and w ∉ UF_k. Hence **UF_k ∩ Σⁿ ⊊ Q ∩ Σⁿ for n ≥ 4k+1**.
Verified for k = k1(n) and k = k2(n) at n = 33 … 4097 (T1); exhaustive check of Prop RUN itself: 5188
(word, k) pairs, 0 violations.

Census (T2, exhaustive): |Q \ UF_{k1}| = 40, 144, 504, 1764, 4640 at n = 10, 12, 14, 18, 20; |Q \ UF_{k2}| = 0
for n ≤ 19 and 80 at n = 20 — those 80 are the rotations of 4 cyclic words, all of shape ρ^a C ρ^c C:
0^{10}10^81, (001)(0001)(001)³(0001) and their letter-swaps.

## 2. Prop D — doubled defects, and the failure of pump immunity

### 2.1 Prop D [written proof; 3000 random instances, 0 violations; exhaustive at n = 20]

> **Prop D.** Let ρ be primitive, C a word, a ≠ c ≥ 1, and let w = ρ^a C ρ^c C read **cyclically**,
> n = (a+c)|ρ| + 2|C|. If a|ρ| and c|ρ| are each ≥ k + |ρ| + |C|, then every cyclic k-window of w occurs at
> least twice: **w ∉ UF_k**.

*Proof.* Let W be the window at p, |W| = k.
(i) If W lies inside one of the two ρ-blocks, its value depends only on p mod |ρ|; both blocks have length
≥ k + |ρ|, so each residue class has a full window inside *each* block. ≥ 2 occurrences.
(ii) Otherwise W meets one of the two copies of C, say the first, at offset j = p − start(C) ∈ (−k, |C|). Then
W = (suffix of the preceding ρ-block, length α ≤ k) · (factor of C) · (prefix of the following ρ-block,
length β ≤ k). The preceding block is ρ^a and the following is ρ^c; at the *second* copy of C they are ρ^c and
ρ^a. Suffixes of ρ^a and ρ^c of any length ≤ min(a,c)|ρ| coincide (both are suffixes of ρ^∞), likewise
prefixes; and α, β ≤ k ≤ min(a,c)|ρ|. So the window at the same offset relative to the second C is the *same
string*, at a different position. ≥ 2 occurrences. ∎

The lengths a ≠ c are what keeps w primitive while being invisible to any window of length k ≤ min(a,c)|ρ|.

### 2.2 The pumped family [written proof]

Take ρ = 0, C = 1, a = i, c = i+1: **F_i = 0^i 1 0^{i+1} 1**, n_i = 2i+3.
- F_i is **primitive**: the two cyclic gaps between its 1's are i and i+1, so no nontrivial rotation fixes it.
- F_i ∉ UF_k for every k ≤ i (Prop D). Since k1(n_i), k2(n_i) = O(log i) ≤ i for i ≥ 10,
  **F_i ∉ UF_{k1(n_i)} ∪ UF_{k2(n_i)} for all large i** (verified i = 10 … 1000, T3).
- F_i = u v^i w x^i y with (u,v,w,x,y) = (ε, 0, 1, 0, 01): a Bar–Hillel family. L_F = {F_i} is linear,
  deterministic, unambiguous, and L_F ⊆ Q.

Hence **Corollary PI⁻** of the Verdict. Exhaustive test (T3): over all 16 464 families with every part of
length ≤ 2 and i ≤ 24, there are 9 276 (k2) and 12 368 (k1) instances with z_i primitive and z_i ∉ UF_k, and
they do *not* die out as i grows (512 per i at k2, flat from i = 10). The surviving long-i families
(|parts| ≤ 3, i ≤ 400, T3b) are of the same shape, e.g. (110, 1, 01, 11, 1).

### 2.3 What Lemma UF-R really says [correction to `r7_unifac` §2.2, sharpening `r8_dk` §1]

Lemma UF-R is a **majority principle**: if a word is reassembled from blocks of a *single* w ∈ AD_k plus μ
junk letters and one source contributes more than n′/2 + O(k) positions, the certificate is restored. This
covers bounded surgeries and both halves of an interchange swap (|y| ≤ n/2 − 2k from one side, |y| ≥ n/2 + 2k
from the other), so the only regime an interchange attack could use is |y| = n/2 ± O(k) — and there the
pigeonhole is silent, not favourable. It does **not** cover iterated pumping, because v^i is not a disjoint
block set; §2.2 shows the gap is real and not an artefact of the proof.

## 3. Theorem AN and the exact remaining step

### 3.1 Theorem AN (the certificate is anchored along every pumped family) [written proof]

> Let z = uvwxy, z_i = uv^iwx^iy, n_i → ∞, k = k(n_i) with k → ∞ and k = o(n). For all i with i|v| ≥ 2k and
> i|x| ≥ 2k, every position of z_i carrying a **unique** cyclic k-window is one of the
> ≤ |u|+|w|+|y|+2(k−1) positions that are outside the two blocks or within k−1 of a block's right end.

*Proof.* A window contained in v^i is determined by its start mod |v|, and i|v| ≥ 2k gives two start positions
in the block with that residue and a full window inside; so it occurs ≥ 2 times. Same for x^i. The rest is the
count in `r8_dk` Lemma PC. ∎

So on pumped families the UF certificate lives on an O(k)/n fraction of the positions — exactly the *anchored*
situation that `r7_unifac` Prop S1 shows is incompatible with rotation-density, and exactly the *fragility* that
Theorem ET needs. The reason this is not yet a proof: anchoring holds only along the pumped sub-family, which is
exponentially thin inside L, so Prop S1's density count does not transfer. **That, and not surgery-immunity, is
the real gap.**

### 3.2 Conjecture J (junction calculus) [conjecture; 390/390 exhaustive agreement]

> Let z_i = uv^iwx^iy be primitive for infinitely many i. If z_i ∉ UF_{k(n_i)} for infinitely many i, then the
> cyclic word z_i is of the Prop-D shape ρ^{a_i} C ρ^{c_i} C for one primitive ρ, one C, and a_i ≠ c_i.

Test: all 390 distinct violating cyclic words produced by the exhaustive family scan (|parts| ≤ 2, 4 ≤ i ≤ 12,
k = k2) are of that shape (`scripts/r9_ufk_shape.py`). Conjecture J would make the negative route concrete: a CF rotation-dense L ⊆ UF_k would have
**every** pumped family of a shape avoiding ρ^a C ρ^c C — a strong, local, grammar-level constraint, and the
first one in this campaign that bites on UF_k at all.

What is still missing (and is the honest statement of the gap): rotation-density gives |L ∩ Σⁿ| ≥ δ2ⁿ/n but no
access to any exponentially thin family, so it cannot by itself produce a word of L near the Prop-D shape.
Closing it needs either (a) Ogden marks that force both pump sites into two runs with ρ-equal connectors, or
(b) an interchange argument in the only open window |y| = n/2 ± O(k) (§2.3).

## 4. Status

| claim | label |
|---|---|
| Prop RUN; UF_k ⊊ Q for n ≥ 4k+1 at k1 and k2 ⇒ the (UF target) is a proper sub-lemma | **written proof** + exhaustive (T1, T2) |
| Prop D: ρ^a C ρ^c C (a ≠ c, blocks ≥ k+|ρ|+|C|) has no unique k-window | **written proof**; 3000 random, 0 violations |
| F_i = 0^i10^{i+1}1 primitive, ∉ UF_{k1} ∪ UF_{k2} for large i; L_F linear CF ⊆ Q | **written proof** + T3 (i ≤ 1000) |
| **Cor PI⁻: UF_k is NOT preserved by iterated pumping** (the task sheet's premise) | **REFUTED** |
| `r7_unifac` §2.2 / Cor UF-B | correct as a *majority* principle only (§2.3) |
| Theorem AN: unique windows of a pumped word are anchored at O(k) junction positions | **written proof** |
| Conjecture J (only Prop-D families escape UF_k) | conjecture; 390/390 (T3 + shape scan) |
| (UF target): no CF rotation-dense L ⊆ UF_k | **OPEN**, route re-opened (§3) |
| affirmative side ⇒ DENSE-SOUND | immediate (UF_k ⊆ Q) |
| main problem | OPEN |

**Least-trusted step.** Not Prop D or Cor PI⁻ — both are three lines and machine-checked at n up to 2003.
What I trust least is **Theorem AN's relevance**, i.e. the claim in §3.1 that anchoring along pumped families is
"the real gap": that is an assessment about where a proof must bite, and a mechanism that never looks at a
pumped family would escape it. Second-least trusted: Conjecture J is tested only for |parts| ≤ 3 and i ≤ 400;
a family with |v| ≠ |x| and different roots could in principle violate it, and I did not scan that regime
exhaustively. Prop D's primitivity side condition is stated only for the explicit families (F_i, and the four
n = 20 words), not proved for all ρ, C, a ≠ c.
