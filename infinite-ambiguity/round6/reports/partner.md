# partner.md — can Theorem ET be extended from LeadMax to all of Q?

Target: a witness family W ⊆ Q, "two separated partners" in the sense of R2/r20_dense.md §2–3, with
"every CF L ⊇ W contains a power". **Outcome: no such extension. The route is blocked for a structural reason
that I can state exactly, and the two concrete witness proposals collapse into already-known families.**

Scripts (all < 1 min, 1 core): `scripts/partner_hamming.py`, `scripts/partner_insert_small.py`,
`scripts/partner_insert_big.py`, `scripts/partner_window.py`.

## 0. Summary

| # | statement | label |
|---|---|---|
| A | Hamming-near a square **and** a cube ⇒ Hamming-near a 6th power (quantified) | written proof + exhaustive check |
| B | One-insertion into a square **and** into a cube ⇒ one-insertion into a 6th power, or the degenerate period-2 family | computational, n ≤ 43 |
| C | Window lemma: two distinct non-primitive words of the same length differing only inside one interval I need \|I\| ≥ min period | written proof in the main cases; exhaustive n ≤ 16 |
| D | Fragility no-go: ET's Claim 1 has no analogue for Q; ET cannot be ported | written (uses C) |

## 1. Why ET does not port: fragility vs robustness (D)

Theorem ET works because its ambient predicate Φ = LeadMax_c is **fragile**: replacing the yield of one node by a
short word destroys Φ unless the node's yield is short (Claim 1). That is what forces the long one-sided spine.

For Φ = Q the surgery leaves Φ **only if the surgered word is a power**. Powers are a vanishing fraction of Σⁿ, so
Claim 1 is not merely harder — it is reversed: for a CF L ⊆ Q every short surgery inside the witness stays in Q,
giving no contradiction, and the whole ET engine (short pieces ⇒ many spine nodes ⇒ two disjoint V's) never starts.
An ET-style argument against L ⊆ Q must therefore make the surgery **produce a power**, and Lemma C below says how
expensive that is.

**Lemma C (window lemma)** [written proof in cases (i),(ii); exhaustive for n ≤ 16, `partner_window.py`].
Let x ≠ y with |x| = |y| = n, both non-primitive, with minimal periods p = per(x) ≤ q = per(y), and suppose
x and y differ only inside an interval I, |I| = s. Then s ≥ p.
*Proof.* Let D = {j : x_j ≠ y_j} ⊆ I, and suppose s < p ≤ q. Then every residue class mod p and every class mod q
meets I, hence meets D, at most once.
(i) p = q: pick j ∈ D. Since p ≤ n/2 the p-class of j has another element j′ ∉ I, and
x_j = x_{j′} = y_{j′} = y_j, contradicting j ∈ D.
(ii) p < q: pick j ∈ D and signs ε₁, ε₂ ∈ {±1} with j+ε₁p, j+ε₂q, j+ε₁p+ε₂q ∈ [0,n) \ I. Put c = x_j, c̄ = y_j.
Then x_{j+ε₁p} = c so y_{j+ε₁p} = c; y_{j+ε₂q} = c̄ so x_{j+ε₂q} = c̄; hence x_{j+ε₁p+ε₂q} = x_{j+ε₂q} = c̄ while
y_{j+ε₁p+ε₂q} = y_{j+ε₁p} = c, and that position is outside I, so c = c̄. ∎
The sign choice exists whenever q − p ≥ s and (j ≥ q or j + q < n); the remaining band 0 < q − p < s is only
checked by computation (n ≤ 16, no violation among all pairs of non-primitive words).

**Consequence (D).** In any ET-style argument against a CF L ⊆ Q, a *length-preserving* surgery that changes
primitivity must use a window of length ≥ the minimal period of the resulting power, i.e. ≥ n/k for exponent k.
So short pieces are useful only for witnesses that are near powers of **large** exponent. This is the same
phenomenon as Lemma W of `R4/reports/f2.md` (windows Ω(n/log n) for a·u·u) and sharpens it for equal lengths.
It also produces the exact tension that kills the route:

> short windows ⇐⇒ high exponent k ⇐⇒ the base u is short relative to n ⇐⇒ the witness family is a
> one-perturbation family of u^k, which is covered by the reflection/sign certificates L_ℓ of `R4/reports/cl1.md`
> whenever |u|_b is bounded, and otherwise is a subfamily of J (CL4).

There is no room left between "window too long for pumping" and "family already certified".

## 2. Candidate 1 of the brief ("close to a square and to a cube at once") collapses

**Lemma A** [written proof]. Let n = 6r, let w be at Hamming distance ≤ d₁ from a square s·s (|s| = 3r) and at
distance ≤ d₂ from a cube t·t·t (|t| = 2r). Then w agrees with an r-periodic word outside at most d₁ + 2d₂
residue classes mod r, and there is u ∈ Σ^r with Hamming distance d(w, u⁶) ≤ 3(d₁ + 2d₂).
*Proof.* On [0, n) put edges j — j+3r (j < 3r) and j — j+2r (j < 4r). Each of the d₁ square-mismatch positions lies
on exactly one +3r edge and each of the d₂ cube-mismatch positions on at most two +2r edges, so at most F = d₁+2d₂
edges carry an inequality; all other edges carry an equality for w. The graph splits into the r residue classes
mod r, each a connected 6-vertex graph (0–2–4–1–3–5 using steps 2r, 2r, 3r, 2r, 2r; 7 edges). Classes free of a bad
edge are constant for w. At most F classes are touched; inside such a class take the majority letter, which differs
from w in ≤ 3 of its 6 positions. ∎

Exhaustive check (`partner_hamming.py`), d₁ = d₂ = 1, n = 6, 12, 18: there are 14 / 52 / 152 such words
(12 / 48 / 144 primitive) and **every one of them is at Hamming distance exactly 1 from a 6th power** — far inside
the bound 9. So the two-exponent condition does not create a new family: it is the one-exponent near-power family
with exponent 6, i.e. a *subfamily* of the CL1–CL4 line, and the statement "every CF L containing it contains a
power" is therefore **strictly stronger than CL4**, not weaker. Same argument for any p, q ≥ 2 with
n/p + n/q ≤ n (all pairs except p = q = 2): one gets an lcm(p,q)-th power.

**Insertion version** [computational, `partner_insert_small.py` (n ≤ 25), `partner_insert_big.py` (n = 31, 37, 43)].
Here the collapse is not automatic — two deletions at distant positions p₁ ≠ p₂ leave the square and the cube
structure genuinely out of phase between p₁ and p₂ — so this is the one place where a real two-partner witness
could live. It does not. For n = 6r+1, let X_n = (one-letter insertions into a square) ∩ (one-letter insertions
into a cube).

| n | 7 | 13 | 19 | 25 | 31 | 37 | 43 |
|---|---|---|---|---|---|---|---|
| \|X_n\| | 30 | 54 | 192 | 402 | 1056 | 2370 | 5592 |
| primitive | 28 | 52 | 190 | 400 | 1054 | 2368 | 5590 |
| with no common deletion position | 14 | 0 | 38 | 0 | 62 | 0 | 86 |

Every primitive member with a *common* deletion position is a one-letter insertion into a word that is both a
square and a cube of length 6r, hence (Fine–Wilf, 3r + 2r ≤ 6r) into a 6th power u⁶, |u| = r. Every member with no
common deletion position (these occur only for odd r, and there are exactly 2n − O(1) of them) is a one-letter
insertion into a word of **period 2**, i.e. into (ab)^{3r} or (ba)^{3r} — exactly 2n of them at each such length
(14, 38, 62, 86 at n = 7, 19, 31, 43), a degenerate O(n)-sized family per
length, which cannot be a witness family (a CFL can contain a fixed regular set of that shape; e.g.
a(ab)^* ∪ (ab)^*a ∪ … is regular and inside Q).

So candidate 1 is dead in both the Hamming and the insertion reading.

## 3. Candidates 2 and 3

- "u^p with one block altered, the alteration compared with all other blocks": this is exactly I_ℓ / J of
  `R4/reports/cl1.md`. For bounded |u|_b it is **covered** by the CF certificate Cyc(L_ℓ) (Theorem 6 there); for
  unbounded |u|_b it is J and the target statement is CL4. Nothing between the two.
- "a run or factor that must differ from two separated copies": in the block encoding (a*b)^+ this is the
  predicate "the block vector has a unique maximum", UniqMax = {a^{x₁}b⋯a^{x_K}b : x₁ > x_i (i ≥ 2)}. UniqMax ⊆ Q
  (a σ_d-invariant vector attains its maximum twice) and UniqMax is rotation-dense inside the slice (a*b)^+,
  which is a complete slice by §5.2 of the task statement — so this looked like the best candidate.
  It is **already dead and already known to be dead**: UniqMax ⊆ LeadMax_a, so Theorem ET applies verbatim
  (strict version, g+1), and no CF L ⊆ UniqMax is rotation-dense. The point worth recording is the converse
  reading: ET kills the unique-maximal-block certificate *as a certificate for a complete slice of Q*, so no CF
  subset of Q can be dense in the slice (a*b)^+ by this mechanism. It kills a certificate class, not Q.

## 4. Status and the one-line gap

| claim | label |
|---|---|
| Lemma A (two exponents ⇒ one exponent, Hamming) | written proof; exhaustive n ≤ 18 |
| Insertion version collapses (table above) | computational, n ≤ 43 |
| Lemma C (window ≥ min period) | written proof, cases p = q and q − p ≥ s; exhaustive n ≤ 16 otherwise |
| Prop D (ET does not port to Q; fragile vs robust) | written, conditional on C |
| UniqMax certificate dead | corollary of Theorem ET (unaudited, per R2) |
| extension of ET constraining every CF L ⊆ Q | **not obtained** |

**Exact remaining gap.** Unchanged: CL4 ("every CFL containing J = {a·u·u : u ∈ (a*b)^+} contains a non-primitive
word"), which is stronger than "Q is not CF". Lemma C says why no pumping/surgery argument with o(n)-length
windows can prove it, and §2 says that enriching the witness with a second exponent gives no new leverage.

I did not work on UMR_cyc or unique-factor certificates (R2/r20_dense.md open list); no time was spent there.
