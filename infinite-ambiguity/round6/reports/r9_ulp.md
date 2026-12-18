# r9_ulp — ULP: ET does not transfer, and the Theorem-B collision barrier does

**New mechanism (stated first, as the rules require): Theorem B needs only that the type map is *non-injective*,
not that it is finite.** Every soundness and converse-soundness step in `r8_tower.md` §1–§2 is insensitive to the
size of the type alphabet, so the collision barrier applies verbatim to the *unbounded-comparison* certificates
ULP and BIG, which were introduced precisely to escape it. That settles the coverage question (2) negatively for
the whole family, which is the part of the task that matters more.

**I claim no resolution of the main problem.** CF-status of ULP stays OPEN; what I prove is that ET cannot decide
it, and I give the exact reason, with a new exactly-characterised bounded slice as the concrete remaining target.

Script: `scripts/r9_ulp_core.py` (self-contained; shares no code with `r8_density_pieces.py`, `r8_tower_*.py`,
`r9_bignocf_core.py`). Commands `sound N`, `miss N`, `wit N`, `ties N T`, `slice4 N`, `slice6 N`; one core, each
run well under a minute.

## 0. Setting

Σ = {a,b}, a = +1, b = −1, Δ(w) = |w|_a − |w|_b, S the prefix walk extended by S_{t+n} = S_t + Δ.
**Canonical cut set** (shift-invariant form, brief warning (i)):

- Δ > 0: t is a cut iff S_s > S_t for every s ∈ (t, t+n]; there are exactly Δ of them (cycle lemma).
- Δ = 0: t is a cut iff S_t is the cyclic minimum; r ≥ 1 of them.
- Δ < 0: the cuts of swap(w).

Π(w) = the cyclic sequence of pieces between consecutive cuts; S = the piece set (a free monoid base,
|S ∩ Σ^{2s−1}| = Cat(s−1) for the first-passage scheme — recomputed here: 1, 1, 2, 5, 14 at lengths 1,3,5,7,9).
(F1) every finite sequence from S is realised; (F2) Fac(x^p) = Fac(x)^p. Both are `walk.md` L1/L3 and
`balanced.md` U1/U3.

Certificates compared throughout (all read **only** Π(w), all rotation-closed):

| name | definition on the cyclic length sequence (L_1,…,L_r) of Π(w) |
|---|---|
| **BIG** | max L_i > n/2 |
| **ULP** | max L_i attained exactly once |
| **UMIN** | min L_i attained exactly once |
| **GCD1** | gcd of the multiplicities of the length multiset = 1 |
| **PRIMLEN** | (L_1,…,L_r) is primitive as a cyclic word over ℕ |

**Lemma 1 (inclusions).** BIG ⊆ ULP ⊆ GCD1 ⊆ PRIMLEN and UMIN ⊆ GCD1. [written proof: max > n/2 forces
multiplicity 1; multiplicity 1 forces gcd 1; a q-th power of a length sequence has every multiplicity divisible
by q.] All five are therefore sound as soon as PRIMLEN is, and PRIMLEN is sound by (F2).

**Verification of soundness, exhaustive.** Every non-primitive word of length ≤ 22 — 4 376 of them, enumerated as
x^p with x primitive — is rejected by all five. 0 acceptances (`r9_ulp_core.py sound 22`). This extends the
coordinator's n ≤ 21 check by one length and to three further certificates.

## 1. CF status of ULP: Theorem ET provably does not apply [written proof + computation]

ULP is the *piece-length* analogue of **UMR_cyc** (unanchored unique longest run), not of LeadMax. ET
(`R2/r20_dense.md` §2) needs L ⊆ LeadMax_c, i.e. the champion sits at a **fixed position**. Two independent
obstructions, both quantified.

**(a) ULP cannot be anchored, and the quantitative margin is far worse than for UMR_cyc.**
Let A_r = {w ∈ ULP : the champion piece starts at position r}. The champion is unique, so each w ∈ ULP lies in
exactly one A_r, and by rotation-equivariance of Cut all the A_r have the same density; hence
dens(A_r ∩ Σⁿ) = dens(ULP)(n)/n. With dens(ULP) → 1 (`r8_density.md` §3: .9967, .9983, 1.000 at n = 5·10²,
5·10³, 5·10⁴) this is (1+o(1))/n. So k anchored pieces cover density k/n → 0 against **1**, for every fixed k.
This is `r7_unifac.md` §3.1's Prop S1 with 0.71 replaced by 1 and with the anchored density *exactly* computed
rather than estimated: anchoring is not merely useless for ULP, it is maximally useless. ∎

**(b) The tie mechanism is empty for ULP — this is the structural obstruction, and it is new.**
ET's Claim 1 ("pieces of the derivation inside the champion are short") is proved by replacing a subtree by a
shortest word and using that the champion may not drop below its near-competitors. For ULP the replacement is
*free*: by (F1) any piece may be replaced by any other piece, and if the champion is shrunk below the
second-longest piece the word is **still in ULP**, with a new unique champion. So Claim 1 fails outright unless

> (ET-hyp) at least two *other* pieces have length ≥ m − g, where m is the champion's length,

exactly as in `r7_unifac.md` §3.2 for UMR_cyc. Now the decisive difference:

> **Lemma 2 (no ties at the top).** The piece-length law of the canonical decomposition is heavy-tailed with
> tail exponent ½ (P(|p| = 2s−1) = 2·Cat(s−1)4^{−s} ≍ s^{−3/2}), so the number of pieces is ≍ √n while the top
> order statistics are at scale **n** with a continuous (stable-½) limit law. Exact or near-exact ties among the
> top pieces therefore have probability → 0.

Measured (`ties n 400`, i.i.d. uniform words):

| n | P(ULP) | P(2nd level tied \| ULP) | P(ET-hyp), g = 0 / 1 / 2 / 4 / 8 |
|---|---|---|---|
| 200    | .990 | .075 | .000 .000 .005 .005 .023 |
| 2 000  | 1.000 | .028 | .000 .000 .000 .000 .000 |
| 20 000 | .998 | .013 | .000 .000 .000 .000 .000 |

Contrast `R2/r20_dense.md`: for runs, P(ET-hyp) = 1 − ε(g) with ε(g) ≈ 2^{−g}, *stable in n* (.59 … .02 at
n = 1024 … 65536). **The exact reason ET transfers to run certificates and not to piece-length certificates:
run lengths live at scale log n with a geometric law, where ties have constant probability; canonical piece
lengths live at scale n with a continuous law, where ties have vanishing probability.** Consequently even a
complete ET-style theorem for ULP (including a full repair of the §3.3 seam, which for pieces does not even
arise, since replacing a piece cannot merge its neighbours) would give

  dens Rot(L) ≤ 1 − o(1)   for CF L ⊆ ULP,

i.e. nothing at all — weaker than `r7_unifac.md` §3.4's cap of ≈ 0.65 for UMR_cyc, which was already vacuous.
**ET and every known variant of it are dead on ULP, provably, and not for a technical reason.** ∎

**Verdict (1): CF status of ULP is OPEN**, and the negative route that killed Lyndon/L_U is closed on it.

## 2. A new exactly-characterised bounded slice of ULP [computational; one half proved]

`r8_density.md` §4 could only describe BIG on bounded slices sub-slice by sub-slice. For ULP the *whole* slice
is computable in closed form.

> **Prop SL.** ULP ∩ a⁺b⁺a⁺ = a⁺b⁺a⁺ (the 3-block slice is entirely inside ULP), and
>
>   a^i b^j a^k b^l ∈ ULP ⟺ ¬(i = k ∧ j = l) ∧ ¬(i = k ∧ j > i ∧ l > i) ∧ ¬(j = l ∧ i > j ∧ k > j).
>
> [computational: 0 mismatches over all 16⁴ = 65 536 exponent tuples in {1,…,16}⁴, `slice4 16`; 3-block slice
> checked over {1,…,14}³.]

*Proof of the second excluded region, written.* Let i = k = m and j, l ≥ m+1. Then Δ < 0; swap and read
w′ = b^m a^j b^m a^l with Δ′ = j + l − 2m > 0. The walk from the unique global minimum at t = m rises j, falls m
to j−2m, rises l. A position m+u (0 ≤ u ≤ j) is a cut iff −m+u < j−2m, i.e. u ≤ j−m−1; so the first stretch
gives j−m cuts, the last of which opens a piece running to the dip at t = 2m+j, of length (2m+j) − (j−1) = **2m+1**.
Symmetrically the second stretch gives l−m cuts and a final piece of length (n+m) − (2m+j+l−m−1) = **2m+1**.
All other pieces have length 1. So the maximum 2m+1 ≥ 3 is attained exactly twice, and w ∉ ULP. ∎
(The two long pieces are the *same word* a^{m+1} b^m, separated by j−m−1 and l−m−1 unit pieces; w is primitive
iff j ≠ l. This is the §3 collision phenomenon in its purest visible form.)

**Why this does not yet give a non-CF proof [assessment].** If ULP were CF, Prop SL's exponent set E would, by
Ginsburg's stratification theorem, be a finite union of stratified linear sets (each period with ≤ 2 nonzero
coordinates, no two periods crossing at positions p<q<r<s). The natural crossing witness is
{(m, m, m+1, m+1)}, whose covering set wants the two periods (1,0,1,0) and (0,1,0,1) — supports {1,3} and {2,4},
the unique crossing pair in four coordinates. **But E is co-thin** (its complement is three codimension-1
regions), so a component is not forced to keep i < k and j < l and may use cancelling periods instead; I could
not close this. The same shielding defeated BIG in `r8_density.md` §4. What is new here is that the target is
now *exact* rather than sub-slice-wise, so the remaining question is a finite, purely combinatorial one:

> **Lemma SL-STRAT [OPEN, the exact remaining target for (1)].** Is
> E = {(i,j,k,l) ∈ ℕ_{≥1}⁴ : Prop SL holds} a finite union of stratified linear sets?
> A negative answer proves **ULP is not context-free**.

## 3. Coverage: the Theorem-B collision barrier extends to unbounded comparisons [written proof]

### 3.1 Which classes ULP misses — exact characterisation

ULP is rotation-closed, so it contains whole primitive classes or none of one.

> **A primitive class [w] is missed by ULP ⟺ the maximum of the canonical piece lengths of w is attained at
> least twice.**

Exhaustive enumeration by Lyndon words, one per primitive necklace (`miss 22`); "PRIMLEN-miss" = classes missed
by *every* certificate that reads only piece lengths (§3.3):

| n | prim. necklaces | ULP-miss | ULP∪UMIN-miss | GCD1-miss | PRIMLEN-miss | ULP-miss share |
|---|---|---|---|---|---|---|
| 7 | 18 | 2 | 0 | 0 | 0 | .111 |
| 8 | 30 | 2 | 2 | 2 | 0 | .067 |
| 9 | 56 | 4 | 4 | 0 | 0 | .071 |
| 10 | 99 | 9 | 6 | 6 | **2** | .091 |
| 11 | 186 | 18 | 10 | 0 | 0 | .097 |
| 12 | 335 | 24 | 24 | 24 | **3** | .072 |
| 13 | 630 | 44 | 34 | 0 | 0 | .070 |
| 14 | 1 161 | 95 | 66 | 50 | **22** | .082 |
| 15 | 2 182 | 164 | 114 | 22 | **4** | .075 |
| 16 | 4 080 | 277 | 255 | 149 | **35** | .068 |
| 17 | 7 710 | 458 | 360 | 0 | 0 | .059 |
| 18 | 14 532 | 994 | 790 | 597 | **214** | .068 |
| 19 | 27 594 | 1 754 | 1 196 | 0 | 0 | .064 |
| 20 | 52 377 | 3 125 | 2 712 | 1 571 | **339** | .060 |
| 21 | 99 858 | 5 246 | 4 522 | 306 | **84** | .053 |
| 22 | 190 557 | 11 368 | 9 126 | 4 988 | **1 988** | .060 |

Smallest ULP misses: n = 7, `baabaaa` = (aab)(a)(aab), lengths (3,1,3); and its swap. **ULP misses
exponentially many classes at every length ≥ 7** — its word-density tends to 1, but 1 − dens(ULP) ≍ the share
above, so the miss count is ≍ 2ⁿ·(1−dens(ULP))/n, still exponential at every n. *Density → 1 is no evidence at
all for coverage.*

The PRIMLEN column is an **independent recomputation** of `r8_tower.md` §4's "level-1 unreachable" table
(n = 10: 2, 12: 3, 15: 4, 16: 35, 20: 339 — agreeing at every length ≤ 22), by a different method (Lyndon
enumeration + direct decomposition vs. generating functions). That is a strong cross-check of both.

> **Prop PR (prime lengths).** For n prime, PRIMLEN misses nothing. [written proof: if the length sequence is
> u^q, q ≥ 2, then q | n, so q = n, so every piece has length 1 and w ∈ {aⁿ, bⁿ}, not primitive. Δ = 0 is
> impossible for odd n.] This explains the zeros at n = 11, 13, 17, 19 and shows the barrier below is **not**
> uniform in n — it bites exactly at composite lengths.

### 3.2 Theorem U1 — Theorem B with "finite" replaced by "non-injective"

Recall `r8_tower.md`: an **operator certificate** is Op_π(M) = Cyc(π^{-1}(M)) for a partition π of the factor
set S and M ⊆ A_π⁺; **Lemma CS** says Op_π(M) ⊆ Q ⟺ M ⊆ Q_π, and **(⋆)** every w ∈ Op_π(M) has a primitive
π-type word. **Neither proof uses finiteness of π anywhere** — Lemma CS picks one representative per class, and
(⋆) is pure (F1)/(F2). Theorem B used finiteness *only* to produce a colliding pair by pigeonhole.

> **Theorem U1.** Let π be any partition of S (finite or infinite) and L = Op_π(M) ⊆ Q sound. For every pair
> f ≠ f′ ∈ S with π(f) = π(f′), the word **w = f f′** is primitive, lies in the domain, and w ∉ L. More
> generally L misses every w whose π-type word is imprimitive.
>
> *Proof.* By (F1), Fac(w) = (f, f′). If w = x^q with q ≥ 2 then by (F2) Fac(w) is a q-th power, so q = 2 and
> x = f = f′, contradiction; so w is primitive. type_π(w) = (c,c) is imprimitive, so by (⋆) w ∉ L. ∎

**This applies to ULP and BIG.** Both read the piece sequence only through π_len : f ↦ |f|, and π_len is
non-injective since |S ∩ Σ^{2s−1}| = Cat(s−1) ≥ 2 for s ≥ 3. So the "unbounded comparison" that let them escape
Theorem D (`r8_density.md` §2) and Theorem B buys **nothing** for coverage. Explicitly verified: the pair
f = `aaabb`, f′ = `aabab` gives w = `aaabbaabab` (n = 10), primitive, pieces of lengths (5,5), rejected by ULP,
BIG, UMIN, GCD1, PRIMLEN and by all their swaps.

**Count.** Taking f ≠ f′ of equal length 2s−1 gives at least Cat(s−1)(Cat(s−1)−1)/2 distinct primitive classes at
n = 2(2s−1), all missed. Verified exactly: **1** class at n = 10, **10** at n = 14, **91** at n = 18 — equal to
Cat(s−1)(Cat(s−1)−1)/2 for s = 3,4,5. Since Cat(s−1) ≍ 4^s s^{−3/2}, this is ≍ 2ⁿ n^{−3} classes, matching
`r8_tower.md` §4's asymptotic — and the *same* residue, now shown to be unreachable by the n-dependent type maps
that were introduced to escape it.

### 3.3 PRIMLEN is the ceiling, and it is still not enough

By Lemma CS the **maximal** sound certificate reading only piece lengths is Op_{π_len}(Q_{π_len}) = **PRIMLEN**.
So ULP, BIG, UMIN, GCD1 and *every other* length-based device, singly or in finite union, are subsets of PRIMLEN,
and the PRIMLEN column of §3.1 is a lower bound on what any of them misses. Answer to the first half of (2):

> **No finite union of length-based sound certificates covers every primitive conjugacy class**, because their
> union is ⊆ PRIMLEN and PRIMLEN itself misses ≍ 2ⁿ n^{−3} classes at every even n ≥ 10 and at odd composite
> n ≥ 15. [written proof: Lemma CS + Theorem U1; table exhaustive to n = 22.]

### 3.4 Finite unions of arbitrary type maps: the dichotomy

> **Theorem U2.** Let L = ⋃_{i≤k} Op_{π_i}(M_i) ⊆ Q on the first-passage scheme, and let ρ = ⋀_i π_i be the
> common refinement. If ρ is **not injective** on S, then L misses [f f′] for every ρ-colliding pair.
> *Proof.* A ρ-collision is simultaneously a π_i-collision for every i; apply Theorem U1 to each term. ∎
>
> **Corollary U2′ (counting criterion).** If |ρ(S ∩ Σ^{2s−1})| < Cat(s−1) for infinitely many s, then L misses a
> primitive class at length 2(2s−1) for each such s. In particular any finite list of per-piece statistics whose
> joint range at length ℓ is sub-exponential in ℓ (length, height, number of runs, Parikh vector, number of
> returns, any fixed finite set of such) collides, and the union is dead.
>
> **Corollary U2″ (the dichotomy).** Hence a covering finite union forces ρ to be injective on S. But for
> injective ρ, type_ρ(w) *is* Π(w), and "type_ρ(w) primitive" *is* "w primitive" (the piece code S⁺ → Σ* is
> injective and (F2) makes the correspondence exact). So the certificate is Q ∩ domain itself, and its CF-ness is
> the whole problem — a `STOP_REPORT` §6 non-sub-lemma, not a step towards one.

**The honest gap in U2.** Injectivity of ρ is *necessary* for coverage but I have not shown it is sufficient to
rule out every intermediate design. Indeed it is **not** sufficient in the other direction either: taking
distinct primes q_1,…,q_k and r = ∏q_i, a sequence (f_0,…,f_{r−1}) whose π_i-type is invariant under the shift by
r/q_i for each i is primitive (the f_x are pairwise distinct as soon as ρ is injective and the types differ) while
*every* π_i-type is imprimitive — so such a union misses it too. Whether such a sequence is realisable depends on
how each π_i collides, and I did not characterise that; this is the one place where the barrier is conditional.

### 3.5 Answer to (2)

- **Which classes ULP misses:** exactly those whose canonical piece-length multiset has a repeated maximum;
  exhaustive table to n = 22 above; exponentially many at every n ≥ 7.
- **Is there a finite union of this family that covers every class?** **No**, for every family whose type maps
  are jointly non-injective — which includes every length-based family (ceiling PRIMLEN), every finite-partition
  family (Theorem B), and every family of boundedly many sub-exponential-range piece statistics (Cor U2′). The
  only escape is an injective type map, and then the certificate is literally Q again (Cor U2″).
- **Can a Theorem-B-style collision argument be pushed to unbounded-comparison certificates?** **Yes — it was
  never about boundedness.** The hypothesis that bites is non-injectivity of the type map. `r8_density.md` §3
  proposed ULP/BIG precisely because their comparison is unbounded and n-dependent; that escapes Theorem D (a
  *density* cap) but not Theorem B (a *coverage* cap), because the comparison is still a function of the type
  word. **Density and coverage are blocked by two different hypotheses, and no certificate in this family
  escapes both.**

## 4. Status labels

| claim | label |
|---|---|
| Lemma 1 (inclusions), soundness of all five certificates | written proof; **exhaustive n ≤ 22, 4 376 proper powers, 0 acceptances** |
| §1(a) ULP cannot be anchored, dens(A_r) = dens(ULP)/n | written proof |
| §1(b) ET-hyp has vanishing probability; ET and ET-cyc give ≤ 1−o(1) for ULP | written proof of the implication; **computational** for the probabilities (MC, n ≤ 2·10⁴) |
| Lemma 2 (scale separation runs vs pieces) | assessment (stable-½ heuristic + MC); the *conclusion* that ET is vacuous needs only the MC |
| Prop SL (3-block slice; 4-block characterisation) | **computational** (0/65 536 mismatches to exponent 16); the i=k, j,l>i half **written proof** |
| Lemma SL-STRAT | **OPEN** |
| ULP's miss characterisation + table to n = 22 | written proof + exhaustive |
| Prop PR (prime lengths) | written proof |
| **Theorem U1** (collision barrier for non-injective π) | **written proof** |
| counts 1 / 10 / 91 at n = 10 / 14 / 18 = Cat(s−1)(Cat(s−1)−1)/2 | written proof + exhaustive |
| PRIMLEN = maximal length-based certificate; no length-based union covers | **written proof** |
| Theorem U2, Cor U2′, Cor U2″ | written proof |
| §3.4 last paragraph (realisability of the CRT pattern) | **conjecture** |
| CF status of ULP; main problem | **OPEN** |

## 5. Registry entry

1. **Aim:** decide ULP's CF status; decide whether ULP or any finite union of this family covers every primitive
   conjugacy class.
2. **Proved:** Theorem U1 — the `r8_tower.md` collision barrier needs only a non-injective type map, so it
   applies to the unbounded-comparison certificates ULP and BIG; PRIMLEN is the ceiling of all length-based
   certificates and still misses ≍ 2ⁿn^{−3} classes; Cor U2′/U2″ give the dichotomy for finite unions. ET and
   ET-cyc are proved vacuous on ULP (anchoring margin 1/n vs 1; tie probability → 0 vs ≈ 2^{−g} constant).
   Prop SL gives the first *exact* bounded-slice description of one of these certificates. Prop PR.
3. **Missing step:** Lemma SL-STRAT (stratification of the 4-block exponent set) would decide ULP negatively;
   §3.4's CRT realisability would make the finite-union barrier unconditional.
4. **Counterexamples / data:** `baabaaa` (smallest ULP miss, n = 7); `aaabbaabab` = (`aaabb`)(`aabab`)
   (smallest length-type collision, n = 10, missed by all five certificates and all their swaps); miss tables
   to n = 22, cross-validating `r8_tower.md` §4.
5. **Strength:** this closes **coverage** for the whole canonical-decomposition certificate family, which per
   Theorem R (`balanced.md` §5) is the only route by which such a family could settle the problem affirmatively.
   It leaves positive *density* (Lemma CF-BIG) untouched, and that is now the only thing these certificates can
   still be good for.
6. **Reopen/kill:** **killed** — ULP, BIG and every certificate reading the piece sequence through a
   non-injective map, as a coverage route, at any finite union. ET on ULP: **killed**. Reopens only for an
   injective type map, which is the whole problem.

**The step I trust least.** Not Theorem U1 (it is `r8_tower.md`'s own proof with one hypothesis deleted, and the
deletion is visibly unused). It is **Prop SL's characterisation beyond the verified range**: I proved only the
{i = k, j, l > i} half in writing, and the other two excluded regions and — more importantly — the claim that
*nothing else* is excluded rest on 65 536 tuples with exponents ≤ 16. A single extra excluded family at larger
exponents would change E and could make Lemma SL-STRAT trivial or vacuous. Second-least trusted: §3.4's last
paragraph, where realisability of the CRT type pattern is asserted abstractly and not constructed; without it the
finite-union barrier is conditional on non-injectivity of the common refinement rather than unconditional.
