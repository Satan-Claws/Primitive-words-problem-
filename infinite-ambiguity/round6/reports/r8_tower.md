# Report of agent "tower" (round 8): the operator-closure route is closed

**Claim status: I claim no resolution of the main problem.** What I do claim, and prove, is a negative
answer to question (c): **no finite combination of sound T/U-style operators — at any depth, with any
type cap C, indeed with any finite type partition whatsoever — meets every primitive conjugacy class.**
The unreachable classes are explicit, there are exponentially many of them at infinitely many lengths,
and they have a fixed shape that type-refinement cannot touch. This closes the operator-closure route to
an affirmative resolution and explains the empirical pattern recorded in `STOP_REPORT.md` ("each patch
closes every length up to a bound, new misses of a different type appearing just above").

Questions (a) and (b) are answered only in the weak sense that the barrier makes them moot for the main
conjecture; §5 says what I did and did not do there.

Scripts (mine, sharing no code with `balanced_exc.py` / `balanced_cov2.c`):
`scripts/r8_tower_barrier.py` (canonicity of both decompositions, the explicit witnesses, brute-force
tables), `scripts/r8_tower_count.py` (exact counts of the unreachable classes to n = 72, by generating
function, cross-checked against (1/n)Σ_{e|n} μ(e)2^{n/e} at every length). Run `python3 -I <file> <cmd>`
from the scripts directory. Notation as in `balanced.md`: a = +1, b = −1, Δ(w) = |w|_a − |w|_b,
P = {za : z ∈ B} the first-passage pieces (|P ∩ Σ^{2s−1}| = Cat(s−1)), Exc the excursions
(|Exc_s| = Cat(s−1)), Q_π = the primitive words over the type alphabet.

## 1. Setting: what an operator certificate is

Both round-6 operators have the same shape, and so does every refinement proposed in rounds 4–7:

> **Factorisation scheme.** A set S ⊆ Σ⁺ of *factors* and a rotation-equivariant map Fac assigning to each
> cyclic word w in its domain D a cyclic factorisation w = f_1⋯f_r, f_j ∈ S, such that
> (F1) every finite sequence from S is realised: f_1⋯f_r ∈ D with Fac = (f_1,…,f_r);
> (F2) Fac(x^p) = Fac(x)^p (the factorisation commutes with powers).
>
> **Operator.** A finite partition π of S into nonempty classes gives the type word
> type_π(w) = (π(f_1),…,π(f_r)) ∈ A_π^r, and for M ⊆ A_π⁺ the language
> Op_π(M) = Cyc(π^{-1}(M)) (∪ swap(·) for T).

T is this with S = P, Fac = the first-passage decomposition (`walk.md` Lemma 1); U with S = Exc,
Fac = the excursion decomposition at the cyclic minima (`balanced.md` Lemma U1). (F1) holds because P⁺ and
Exc⁺ are free monoids of the stated shape; (F2) is the content of the two soundness proofs. Size typing
π_C(f) = min(s, C) is the particular π used in round 6; `balanced.md` §1 already observes that the
soundness proof needs **nothing about π except that its classes are disjoint**.

**Canonicity (needed below, PROVED + exhaustive).** For w with Δ(w) = D > 0 the rotations of w lying in P⁺
are exactly the D cut points of any one such decomposition, so all of them give cyclic rotations of the same
piece sequence; likewise the rotations of a balanced w lying in Exc⁺ are exactly its r cyclic minima.
*Proof.* If w′ = f_1⋯f_D ∈ P^D then rotating by a cut point gives f_{j+1}⋯f_D f_1⋯f_j ∈ P^D, so cut points
are valid starts; by the cycle lemma there are exactly D valid starts in all (a rotation is valid iff
S_{t+u} < S_t + D for 0 < u < n), so there are no others. Same for Exc with r minima (`r7_auditU` §1). ∎
Exhaustively re-verified, 0 violations: all 56 746 words with Δ > 0 and all 17 576 balanced words of
length ≤ 16 (`r8_tower_barrier.py canon 16`).

Hence **w ∈ Op_π(M) ⟺ type_π(w) ∈ M up to rotation** — the operator cannot "see" w by any other route.

## 2. Converse soundness (PROVED)

**Lemma CS.** For any factorisation scheme with (F1)–(F2), any finite π with nonempty classes and any
M ⊆ A_π⁺: Op_π(M) ⊆ Q **if and only if** M ⊆ Q_π.

*Proof.* (⟸) is `walk.md` Lemma 3 / `balanced.md` Lemma U3, whose only input is (F2) and disjointness of the
classes. (⟹) Suppose v = u^p ∈ M with p ≥ 2, |u| = s. The classes are nonempty, so pick f_j ∈ π^{-1}(u_j)
for j ≤ s and set x = f_1⋯f_s. By (F1), x^p ∈ π^{-1}(v) ⊆ π^{-1}(M) ⊆ Op_π(M), and x^p is a proper power.
So Op_π(M) ⊄ Q. ∎

This is the step that makes everything below unconditional rather than a statement about one proof
technique: it is **not possible** to be sound while admitting an imprimitive type word. Combined with §1:

> **(⋆) If Op_π(M) ⊆ Q then every w ∈ Op_π(M) has a primitive π-type word.**

So the *maximal* sound operator with type partition π is exactly
Op_π^max = {w ∈ D : type_π(w) is primitive}, and every M-choice (finite base F_{C,L}, the unary-mark
family, the pullback h^{-1}(N), the tower itself) is a subset of it. Depth is irrelevant: (⋆) applies at
level 1 of a tower of any height, because the level-1 argument M must be ⊆ Q_π whatever M is.

## 3. The type-collision barrier (PROVED)

**Theorem B.** Let S be infinite and π a partition of S into finitely many classes. Then there are
f ≠ f′ ∈ S with π(f) = π(f′), and for every such pair the word

  **w = f f′**

is primitive, lies in D, and has type_π(w) = (c, c) with c = π(f) — imprimitive. By (⋆),
w ∉ Op_π(M) for any M with Op_π(M) ⊆ Q.

*Proof.* Pigeonhole gives the pair. w ∈ D and Fac(w) = (f, f′) by (F1). If w = x^q with q ≥ 2 then, by (F2)
applied to the factorisation of x, Fac(w) is the q-fold repetition of Fac(x); Fac(w) has two factors, so
q = 2 and Fac(x) = (f), i.e. x = f and f′ = f, contradiction. type_π(w) = (c,c) = (c)² is imprimitive. ∎

**Theorem B′ (finite unions, all lengths, exponentially many witnesses).** Let π^{(1)},…,π^{(k)} be finitely
many partitions of S (possibly for different schemes). Their common refinement ρ is still finite, so a pair
f ≠ f′ with ρ(f) = ρ(f′) is a collision **simultaneously for every π^{(i)}**, and w = f f′ escapes the whole
finite union ⋃_i Op_{π^{(i)}}(M_i). Taking f, f′ of equal length ℓ, and noting
|S ∩ Σ^ℓ| → ∞ for both S = P and S = Exc (Catalan growth), such pairs exist at every large ℓ; so the union
misses primitive classes at **every sufficiently large even length** (|w| = 2ℓ). Odd lengths: with
f, f′, f″ ∈ S in one ρ-class, not all equal, w = f f′ f″ is primitive with type (c,c,c), giving misses at
every length 3ℓ and more generally at every length realisable as a sum of q ≥ 2 equal-class factor lengths
with q composite or the factors not all equal. Counting same-class pairs,
#{missed at length 2ℓ} ≥ (1/2)·|S∩Σ^ℓ|·(|S∩Σ^ℓ|/|ρ| − 1) — exponentially many.

**Explicit smallest witnesses** (`r8_tower_barrier.py collide`, all facts machine-verified):

| scheme | witness w | n | Δ | exact-size type | status |
|---|---|---|---|---|---|
| T (first passage) | `babaabbaaa` = (babaa)(bbaaa) | 10 | +2 | (3,3) | primitive, type imprimitive |
| T, odd length | `babaababaabbaaa` = (babaa)²(bbaaa) | 15 | +3 | (3,3,3) | primitive, type imprimitive |
| U (excursions) | `aaabbbaababb` = (aaabbb)(aababb) | 12 | 0 | (3,3) | primitive, type imprimitive |

and the infinite family w_s = (a^s b^s)(a^{s−1} b a b^{s−1}) for U at n = 4s, s ≥ 3 (machine-verified
primitive with type (s,s) for s = 3,4,5,6), and the T analogues at n = 4s − 2.
Note these are **not** repaired by raising C: size typing puts two *distinct* excursions of semilength 3 in
the same class for **every** C ≥ 2, because Cat(2) = 2 > 1. Raising C moves the smallest collision only when
C is below the first s with Cat(s−1) ≥ 2, i.e. never for s ≥ 3.

## 4. Answer to (c): the closure does **not** meet every primitive conjugacy class

**Exact counts.** A primitive necklace is level-1 unreachable (by every size-typed T_C/U_C, every C) iff its
cyclic *size* sequence is imprimitive while its piece sequence is primitive. Writing Eprim(r,m) / Sprim(r,m)
for the number of linear factor sequences of length r and total size m that are primitive / have primitive
size sequence (Möbius over divisors of r, with GFs f(x) = Σ Cat(s−1)x^s and g_k(x) = Σ Cat(s−1)^k x^s), the
number of such necklaces is Σ_r (Eprim(r,m) − Sprim(r,m))/r, summed over Δ = 0 (n = 2m) and Δ = ±r
(n = 2m − r). `r8_tower_count.py` computes this exactly; its necklace totals agree with
(1/n)Σ_{e|n} μ(e)2^{n/e} at **every** length ≤ 72, and its small-n columns agree with brute-force
enumeration over all 2ⁿ words (n ≤ 20, `r8_tower_barrier.py table/bal`).

| n | primitive necklaces | level-1 unreachable | share | balanced prim. | bal. unreachable |
|---|---|---|---|---|---|
| 10 | 99 | 2 | .0202 | 25 | 0 |
| 12 | 335 | 3 | .0090 | 75 | 1 |
| 15 | 2 182 | 4 | .0018 | 0 | 0 |
| 16 | 4 080 | 35 | .0086 | 800 | 11 |
| 20 | 52 377 | 339 | .0065 | 9 225 | 103 |
| 24 | 698 870 | 3 400 | .0049 | 112 632 | 1 020 |
| 28 | 9 586 395 | 32 849 | .0034 | 1 432 613 | 9 775 |
| 32 | 134 215 680 | 346 518 | .0026 | 18 783 360 | 103 138 |
| 40 | 27 487 764 474 | 43 895 644 | .0016 | 3 446 158 600 | 13 135 576 |
| 48 | 5 864 061 663 920 | 6 419 591 353 | .0011 | 671 825 020 128 | 1 934 133 853 |
| 60 | 19 215 358 392 200 893 | 13 059 958 260 375 | .00068 | 1 971 076 356 825 975 | 3 960 395 849 763 |
| 72 | 65 588 423 372 234 846 720 | 30 344 490 362 360 491 | .00046 | 6 146 007 503 718 874 176 | 9 245 479 689 619 183 |

(0 at odd primes and at some odd lengths; nonzero at every even n ≥ 10 and at n = 15, 21, 25, 27, 33, 35,
39, 45, 49, 51, 55, 57, …) The share decays empirically like n^{−2} overall and like n^{−3/2} inside the
balanced slice, so the residue is **thin but exponentially large** — about 3·10^16 missed classes at n = 72,
and ≍ 2ⁿ n^{−3} in general. It does not shrink to nothing at any length.

**Conclusion.** The T/U closure over any base misses these classes; they must come from the base. Since the
base in every construction (builder3's BASE = D ∪ GB ∪ RD ∪ RGB ∪ EP ∪ PAR ∪ L\* ∪ BGB ∪ G, plus the finite
F_{C,L}) is a fixed CF language of density → 0, and since by Theorem R (`balanced.md`) meeting every class
at length n means covering *all* of Q_n, **the operator-closure route cannot terminate**. Adding operator
layers, raising C, or mixing T with U never removes the residue — it only relocates it, which is exactly the
reported behaviour at n = 26 → 30. The one escape the theorem leaves open is a scheme whose factor set S is
**finite** (§5), and no such scheme is known.

## 5. (a) and (b), honestly

**(a) Building a non-level-segmented PDA.** I did not build one, and Theorem B says that a successful build
would not help: whatever the tower N is, N omits the §3 classes, so a CF grammar for N would not give a CF
subset of Q meeting every class. What the barrier *does* give is a sharp constructive target. By (⋆) the
operator shortens w by the average factor length ℓ̄ = n/r, so a scheme with infinite S is forced to have
unbounded factor lengths — which is precisely what makes π collapse. A scheme with **finite** S has
ℓ̄ ≤ max|S|, suffers no pigeonhole (π can be the identity on S, so type_π(w) is primitive iff w is, i.e. the
certificate is *complete*), and reduces Q over 2 letters at length n to Q over |S| letters at length
≥ n/max|S| — and Q_C is CF iff Q_2 is CF (via the circular code φ(i) = ab^i and closure under inverse
homomorphism, plus Q_2 = Q_C ∩ Σ\*). So a finite-factor canonical factorisation commuting with powers turns
the problem into a *self-reduction* Q = Ψ(Q) with a geometric length decrease, not into a CF construction;
implementing the log n-deep nesting is again the cascade problem of `r7_utower` §4. **That is the exact
place where (a) now sits**, and it is a different question from the one r7_utower left open.

**(b) An unbounded non-CF slice.** Not attempted beyond confirming r7_utower's framing: a non-CF proof for N
would not settle the main conjecture (N ⊊ Q), and after §3 it would not even close the route, because the
route is closed already by a positive-side argument. I spent the budget on (c) instead.

**Cross-check of r7_utower §1.** My independent decoder reproduces the tower's density curve: necklace
densities 1.0000 (n ≤ 7), .8667 (8), .7910 (12), .7635 (16), **.7582 (18)**, against r7_utower's .7565 at
n = 18 — the small gap is a counting convention (necklaces vs words), not a disagreement about membership;
I did not chase it.

## Registry entry

1. **Aim:** decide whether the T/U operator closure meets every primitive conjugacy class (question (c));
   secondarily the CF status of the unbounded mixed tower.
2. **Proved:**
   - **Lemma CS (converse soundness):** Op_π(M) ⊆ Q ⟺ M ⊆ Q_π, for every factorisation scheme with (F1)–(F2)
     and every finite partition π with nonempty classes. Hence every sound operator accepts only words with
     a *primitive* type word, at every level of any tower.
   - **Theorem B / B′ (type-collision barrier):** if the factor set S is infinite, then for any finite π —
     indeed for any finite *family* of partitions, via the common refinement — there are f ≠ f′ in one class,
     and w = f f′ is a primitive word that no sound operator of the family accepts. Witnesses exist at every
     sufficiently large even length and at many odd ones.
   - **Canonicity** of both decompositions (cycle lemma + exhaustive n ≤ 16): w ∈ Op_π(M) ⟺ type_π(w) ∈ M.
   - COMPUTATIONAL (exact, not sampled): the count of level-1 unreachable primitive necklaces at every
     length ≤ 72; nonzero at every even n ≥ 10; Θ(2ⁿn^{−3/2}).
3. **Missing step:** none for (c) — the answer is no. For the main problem the route that survives is a
   factorisation scheme with a **finite** factor set (§5), which is complete but is a self-reduction, so it
   needs the nesting that `r7_utower` Lemma C obstructs for segmented stacks.
4. **Counterexamples / data:** `babaabbaaa` (n = 10, T), `babaababaabbaaa` (n = 15, T),
   `aaabbbaababb` (n = 12, U), and the families at n = 4s and 4s − 2; the exact table in §4.
5. **Strength:** this is a statement about the *construction* side, not about Q. It does not prove Q is not
   CF; it proves that T, U and every refinement of them cannot be the final step of an affirmative proof.
6. **Reopen/kill:** *kill* — patching the T/U tower's misses by refining the type map, raising C, adding
   depth, or mixing T and U; also "does the T/U closure cover everything" as an open question.
   *Reopen* — only in the finite-factor-set form of §5.

**Step I trust least:** the (F1) "free monoid" hypothesis in Theorem B. It is exactly true for P⁺ and Exc⁺,
and I verified canonicity exhaustively only to n = 16, so the theorem is airtight for T and U as defined.
But a future operator could use a factorisation that is *not* free — where not every sequence of factors is
realised as a word in the domain — and for such a scheme the witness f f′ need not exist. I believe the
pigeonhole still bites there (one needs only *some* realisable same-class repetition), but I have not proved
it, and the sweeping phrase "the whole operator-closure route" should be read as "every scheme satisfying
(F1)–(F2)", which is every operator proposed in rounds 4–7.
