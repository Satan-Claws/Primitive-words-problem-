# round6 — agent `cl5prove`: CL5, the spine-pair/interchange route

**CL5 is not proved.** What follows is new: a *rigidity theorem for length-preserving recombination*
(Theorem W), the exact "repair distance" from T to the powers (Prop D), and a precise statement of why
the Theorem ET spine mechanism does not transfer.

Script: `infinite-ambiguity/round6/scripts/cl5prove_window.py` (exhaustive, ~20 s, 2 parts).

Notation. T = {1y0y : y ∈ {0,1}\*}. For w of even length n put m = n/2 and
S(w) = {j ∈ Z_n : w_j ≠ w_{j+m}} (the *antipodal mismatch set*; S = S + m, so |S| is even).
Every w ∈ T has w_0 = 1, w_m = 0 and S(w) = {0, m}. ODD = {|w|_0, |w|_1 both odd} ⊇ T (R1 of `R4/reports/cl5neg.md`).

---

## 1. Prop D (repair distance) [written proof; exhaustively checked n ≤ 32]

Let n be even and let q_min(n) be the least odd q ≥ 3 with q | n and n/q even (undefined iff n = 2^k).

**Prop D.** The Hamming distance from T ∩ Σⁿ to the non-primitive words of ODD ∩ Σⁿ equals
q_min(n) − 1; for n = 2^k there is no non-primitive word in ODD ∩ Σⁿ at all. If 6 | n the distance is 2,
and the words realising it are **exactly** the cubes

  (1 α 0 α)³,  |α| = n/6 − 1,

each at distance 2 from the T-word 1Y0Y with Y = α0α1α, the two flips sitting at absolute positions
2n/3 and 5n/6 — i.e. **both in the second copy, exactly n/6 apart, one 0→1 and one 1→0** (so letter
counts are preserved and R1 is respected).

*Proof.* P = v^q non-primitive. P_0 = 1, P_m = 0 would force 0 ∈ S(P); for any P, d(P, T) =
#{j ∈ [1,m) : P_j ≠ P_{j+m}} + [P_0≠1] + [P_m≠0]. If q is even then d = |v| divides m, S(P) = ∅ and
P is a square, whose letter counts are even, so P ∉ ODD. Hence q is odd, |v| =: d is even, m ≡ d/2 (mod d),
S(P) is d-periodic and |S(P)| = q·|S(v)| with |S(v)| ≥ 2 even. The pairs {j, j+m} ⊆ S(P) number
q·|S(v)|/2 ≥ q; all but the pair {0,m} cost 1 each, so d(P,T) ≥ q − 1 ≥ q_min − 1, with equality iff
|S(v)| = 2, 0 ∈ S(v), P_0 = 1, P_m = 0, i.e. v = 1α0α (v_0 ≠ v_{d/2}, v_t = v_{t+d/2} otherwise). ∎

So **R1 is exactly what makes the problem hard**: without it the nearest non-primitive neighbours of T are
at distance 1 (flip position m of 1y0y to get the square (1y)²); with it the nearest are at distance 2 and
the two flips are Ω(n) apart. This is the CL5 instance of Lemma W of `R4/reports/f2.md`.

## 2. Theorem W (window rigidity for length-preserving recombination) [written proof; exhaustive n ≤ 28]

Any *graft at a single nonterminal* between two derivations of equal-length words is a single-window
transplant: if a nonterminal A spans the interval I in a tree for w₁ and the **same** interval I in a tree
for w₂, the grafted word is P with P|_I = w₂|_I and P|_{Iᶜ} = w₁|_{Iᶜ}. The same shape is produced by the
interchange lemma (Ogden–Ross–Winklmann) and by the `linear`-grammar rectangle decomposition
L ∩ Σⁿ = ⋃_{A,i,j} {x ζ y}. Theorem W constrains all of them.

**Theorem W.** Let w₁, w₂ ∈ T ∩ Σⁿ, let I = [i,k) ⊆ [0,n), and let P be the transplant above. If P is
non-primitive, P = v^q, then q is odd ≥ 3, d = |v| = n/q is even, and, writing e = d/2 = n/(2q), the set

  B = { r ∈ {0,…,2q−1} : re ∈ I }

contains **exactly one** of {r, r+q} for every r = 1,…,q−1. Consequently B is one of
[1,q−1], [q+1,2q−1], [0,q] or [u,u+q−1] (0 ≤ u ≤ q); in particular |B| ∈ {q−1,q,q+1} and

  **m − 2e < |I| < m + 2e,  i.e. | |I| − n/2 | < n/q ≤ n/3,**

and the endpoints are pinned to the lattice eZ: i ∈ ((u−1)e, ue], k ∈ ((u+q−1)e, (u+q)e] in the generic case.

*Proof.* P_0 = 1 and P_m = 0 whichever of w₁, w₂ supplies them, so 0 ∈ S(P); as in Prop D, q is odd, d even,
S(P) is d-periodic and contains 0 and d/2, hence S(P) ⊇ eZ_n. Take any pair {j, j+m} ⊆ S(P) with
{j,j+m} ≠ {0,m}. If both lie outside I, P_j = w₁(j) and P_{j+m} = w₁(j+m) and w₁ ∈ T gives
w₁(j) = w₁(j+m), contradicting j ∈ S(P); likewise if both lie inside I (via w₂). So I splits every such
pair. Apply this to the q pairs {re, (r+q)e} ⊆ eZ_n. Since I is an interval and the re increase, B is
contiguous, and the elementary case analysis of contiguous B ⊆ [0,2q) splitting all pairs except possibly
{0,q} gives the listed shapes. ∎

**Corollary W1.** If n = 2^k then **no** word that agrees with a T-word at position 0 and with a T-word at
position m is non-primitive — the mixing pattern need not even be an interval. (A non-primitive word of
2-power length is a square, so P_0 = P_m, impossible.) Every length-preserving recombination argument is
therefore dead at 2-power lengths and must choose n with an odd divisor q ≥ 3 and n/q even.

**Corollary W2 (barrier for interchange).** In the interchange lemma one chooses the parameter controlling
|x|. If it is chosen so that |x| ∉ (n/6, 2n/3), *no* cross word can be non-primitive, by Theorem W with
q = 3 (the widest window band). Only windows of length ≈ n/2, lattice-aligned to n/(2q), can ever work.
Conversely a usable window exists: every binary derivation tree has a node whose yield length lies in
[n/3, 2n/3], which is inside the q = 3 band.

**Computation.** `cl5prove_window.py` Part 1 enumerates, for every even n ≤ 28, every non-primitive
P ∈ Σⁿ and every interval I, those (P,I) that are single-window transplants of two T-words, and checks the
alignment conclusion. **0 violations**; |B| − q ∈ {−1,0,1} always; n = 8, 16 produce no transplant at all
(Cor W1). Part 2 confirms Prop D for n ≤ 32 (witness counts 2^{n/6−1} at distance 2).

## 3. Why the Theorem ET spine mechanism does not transfer (exact gap)

Theorem ET (`R2/r20_dense.md` §2, audited in `R2/audit_et.md`) needs **Claim 1**: a node whose yield lies in
the distinguished region has yield length < C + g + 1, proved by replacing its subtree by a shortest word
and using that the result is still in the certificate set. Here the only hypothesis is T ⊆ L ⊆ Q, and
"primitive" is not a local extremal condition: replacing any subtree of a derivation of a T-word yields a
word of L, about which the hypothesis says nothing. So the spine of the defect leaf m carries no a priori
piece-length bound, h ≥ m/(C+g) fails, and the "many pumping pairs with pairwise disjoint V" step has no
starting point. ET's mechanism is a *two-partner* argument (two separated near-competitors); T carries a
**single** defect pair {0,m}, which is exactly the one-partner class listed as OPEN in `R2/r20_dense.md` §3.
This is a mechanism mismatch, not a repairable detail.

The recombination side is likewise blocked quantitatively: the T-words within Hamming distance 2 of a power
are the 2^{n/6} words 1Y_α0Y_α, a fraction 2^{−n/3+o(n)} of T ∩ Σⁿ. Any argument that only locates *some*
pair inside a subset of T ∩ Σⁿ of density 1/poly(n) (interchange, the linear rectangle decomposition, plain
pigeonhole on nonterminals) cannot be made to land on them; and Theorem W shows that when it does not land
on them it must instead produce a power far from both parents, which forces the ≈ n/2 window alignment above.

## 4. Weakest lemma that would finish CL5 by this route

**Lemma G (graft lemma).** There is n with 6 | n such that every CFG G with T ⊆ L(G) has two derivation
trees of words w₁, w₂ ∈ T ∩ Σⁿ containing occurrences of one nonterminal A spanning the **same** interval
I, with I satisfying the alignment of Theorem W for q = 3 (e = n/6), and with w₁|_{Iᶜ}, w₂|_I the two halves
of a cube (1α0α)³.

Lemma G ⇒ CL5 ⇒ CL4 ⇒ Q not CF. Status: **open, and not weaker than CL5** — its content is the
coincidence of the window with the two defect positions, which is the whole difficulty. I could not find a
genuinely weaker sufficient lemma; Theorem W says what any such lemma must look like.

## Registry entry
1. **Aim:** prove CL5 with the ET spine-pair mechanism plus interchange across T.
2. **Proved:** Prop D (repair distance q_min−1; distance-2 witnesses are exactly the cubes (1α0α)³, flips
   at 2n/3 and 5n/6); Theorem W (window rigidity, | |I| − n/2 | < n/q and lattice alignment);
   Cor W1 (all length-preserving recombination dead at n = 2^k); Cor W2 (interchange windows outside
   (n/6, 2n/3) can never yield a power). All exhaustively verified, n ≤ 28 / 32.
3. **Missing step:** Lemma G above; equivalently CL5.
4. **Counterexamples / obstructions found:** ET's Claim 1 has no analogue under the hypothesis L ⊆ Q;
   the distance-2 T-words have density 2^{−n/3+o(n)}, defeating every 1/poly-density pigeonhole.
5. **Strength:** Lemma G is not weaker than "Q not CF".
6. **What would reopen the route:** a multi-interval version of Theorem W for *length-changing* surgery
   (pumping a pair (U,V) with |UV| > 0), where q need no longer divide n — that is the one escape Theorem W
   does not cover and the only place the spine pairs could still bite.

**Status labels:** Prop D, Theorem W, Cor W1, Cor W2 — [written proof] + [computational] cross-check.
CL5 — [conjecture], open. Main problem — OPEN.
