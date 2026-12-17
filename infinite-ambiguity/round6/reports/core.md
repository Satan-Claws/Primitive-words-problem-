# Report of agent "core"/slice: EQ-2q without the ambiguity hypothesis, and the mirror-sync certificate

**Claim status: I claim no proof of either resolution of the main problem.**

Task: (a) drop polynomial ambiguity from the exact-match statements of `R2/r10_2q.md`, `R2/r11_eq2q.md` and
decide what remains of EQ-2q; (b) find B on which two coprime root exponents interact at every length, so the
gcd barrier of `R4/reports/uniform.md` Prop 2.1 / Cor 2.2 does not apply, and try to force a power by
recombining derivations of primitive words of different lengths.

Notation: Q = primitive words over {a,b}; row_N = {w : #a(w) = N}; γ(w) ∈ ℕ^N = cyclic gap vector (γ_i = #b
between the i-th and (i+1)-st a, cyclically, so the last gap is #trailing + #leading b's); m = |w|/2.
Script: `infinite-ambiguity/round6/scripts/core_mirror.py` (≈2 min, one core).

---

## 0. Summary

| item | status |
|---|---|
| **R1.** On row_{2q}, q odd prime: w ∈ Q ⟺ w is not a square **and** γ(w) is not cyclically 2-periodic (⟺ γ(w) is primitive over the alphabet ℕ). | [written proof]; = Lemma S of `R2/r11_eq2q.md` restated without the D-counter |
| **R2. Lemma M (mirror-sync).** The mirror fan of the standard coPow_2 certificate compares cyclic gaps at **even** index distance, so a *finite-state* annotation of that fan is sound for "γ not 2-periodic". | [written proof] + [computational: 0 violations, ≈520 000 words, #a ∈ {6,10}, \|w\| ≤ 20] |
| **R3.** Hence an explicit CFL L_C (annotated non-square grammar, unbounded ambiguity) with L_C ∩ row_{2q} ⊆ Q ∩ row_{2q} for every odd prime q: it excludes the two coprime exponents 2 and q in **one derivation**, uniformly in q. | [written proof] + [computational] |
| **R4.** L_C is **incomplete**: at #a = 6, \|w\| = 20 it misses 10 947 of 38 640 primitive words, and the deficit saturates as C → ∞, so it is a geometric (fan-radius) obstruction, not a finite-state one. | [computational, exhaustive] |
| EQ-2q for CFLs, any ambiguity | **OPEN**; the "annotate the coPow_2 grammar" family is exhausted with an explicit deficit (§4). |
| The two-coprime-exponent heuristic behind the R6 target of `uniform.md` §3 | **weakened**: coprime exponents interacting is not by itself an obstruction to CF-ness. [assessment] |
| B with coprime exponents at every length; forced power by recombination | **not obtained**; §6 gives the exact gap and one correction to the naive B. |

## 1. R1: what row_{2q} asks for

N = #a(w) = 2q, q odd prime. w = v^d ⇒ d | 2q, so d ∈ {2, q, 2q}.
* d = 2 ⟺ γ cyclically q-periodic ⟺ w is a square. (⇐ clear. ⇒: with
  w = b^s a b^{y_1} ⋯ a b^{y_{2q−1}} a b^t, q-periodicity says y_i = y_{i+q} (i < q) and y_q = s+t, whence
  w = (b^s a b^{y_1} ⋯ a b^{y_{q−1}} a b^t)^2, the b^t b^s joining to b^{y_q}.)
* d = q ⟺ γ cyclically 2-periodic; d = 2q ⟺ γ constant.

So **Q ∩ row_{2q} = row_{2q} ∩ NonSq ∩ Not2P**. Each factor is CF (NonSq: `devil.md` T1; Not2P: grammar G₂ of
`R2/r10_2q.md` §1); the whole difficulty is that an *intersection* is needed and the two certificates were
believed to cross (`r10_2q.md` §3 items 1–3, `r11_eq2q.md` §4).

Two reductions not in r10/r11: **odd lengths are free** (|w| odd ⟺ #b odd, squares have #b even, so there
primitivity ⟺ Not2P, and {|w| odd} is regular), and **q = 2 is free** (row_4 is regular, Q ∩ row_4 = NonSq ∩
row_4). EQ-2q is therefore exactly the even-length part of rows 2q, q odd prime.

## 2. R2: Lemma M (mirror-sync) — the new mechanism

The only non-crossing CF shape for "w ≠ vv" is S → AB, A → XAX | c, B → XBX | d, i.e. w = α c β γ d δ with
|α| = |β|, |γ| = |δ|, c ≠ d (two adjacent equal-length blocks admit only the mirror matching). So a derivation
is two **mirror fans**, about the position j of c and j+m of d, and *every* annotation of this grammar is a
finite-state property of the two synchronised scans t ↦ (w_{j−t}, w_{j+t}) and t ↦ (w_{j+m−t}, w_{j+m+t}).

Fix a centre c and radius r with 1 ≤ c−r, c+r ≤ |w|. Let L_1 < L_2 < ⋯ be the t ≤ r with w_{c−t} = a and
R_1 < R_2 < ⋯ the t ≤ r with w_{c+t} = a; K = min(#L,#R), o_k = L_k − R_k.

**Lemma M.** If γ(w) is cyclically 2-periodic then
(i) w_c = b ⇒ o_k is **constant** in k;
(ii) w_c = a ⇒ o_k = 0 for every even k ≤ K and o_k is constant over odd k ≤ K.

*Proof.* (i) Let c lie in gap i. Then L_k − L_{k−1} = γ_{i−k+1} + 1 and R_k − R_{k−1} = γ_{i+k−1} + 1; the
indices differ by 2k−2, **even**, and a 2-periodic γ depends only on the index mod 2, so the increments agree
and o_k = o_1. (ii) Let c = pos(a_i): L_1 = γ_{i−1}+1, R_1 = γ_i+1, L_k − L_{k−1} = γ_{i−k}+1,
R_k − R_{k−1} = γ_{i+k−1}+1; indices now differ by 2k−1, **odd**, so the increments alternate in opposite
phase and, with δ = γ_{i−1} − γ_i, the offsets run δ, 0, δ, 0, … ∎

Every increment runs between two a's of w, so only *internal* gaps are used and the wrap gap never interferes.

A finite control can (a) track the imbalance #L(≤t) − #R(≤t) while it stays in [−C, C], hence pair L_k with
R_k, and (b) observe, for each paired k, whether o_k = 0 and the **sign** of o_k — never |o_k|. Signs and
zero-ness are exactly what Lemma M constrains, so with

  Ψ_C(w,c,r) := [imbalance ≤ C] ∧ [ (w_c = b ∧ sign(o_k) non-constant) ∨ (w_c = a ∧ (some even-k o_k ≠ 0 ∨
                 sign(o_k) non-constant over odd k)) ]

we get **Ψ_C ⇒ γ(w) not cyclically 2-periodic**, i.e. w ≠ v^d with #a(v) = 2.

## 3. R3: the CFL L_C

  L_C := {w : |w| even, ∃ j ≤ m, w_j ≠ w_{j+m} and ( Ψ_C(w, j, j−1) ∨ Ψ_C(w, j+m, m−j) )}.

L_C is CF: index the nonterminals of the coPow_2 grammar by the state of the finite control for Ψ_C on the
corresponding fan (A_s → x A_{δ(s,(x,y))} y, base rule at the centre), the start rule choosing which fan
carries the certificate and enforcing c ≠ d. Ambiguity is unbounded (one tree per mismatch j and per
certificate instance).

**Proposition.** For every odd prime q, L_C ∩ row_{2q} ⊆ Q ∩ row_{2q}. *Proof.* The mismatch gives "not a
square"; Ψ_C gives "γ not 2-periodic", i.e. "not a q-th power"; by §1 these are the only failures. ∎

Where the two hypotheses sit: the mismatch is **power-exclusion for exponent 2**, the mirror-sync is
**power-exclusion for exponent q**, and both live in one tree. Completeness is not used here — §4 is where it
fails. [computational] `core_mirror.py`: 0 soundness violations over #a ∈ {6,10}, |w| ≤ 20, for all
C ∈ {1,2,4,100}; C = 100 is effectively C = ∞ in this range, so this tests Lemma M itself.

## 4. R4: the coverage deficit (exhaustive)

| #a, |w| | primitive | uncovered C=1 | C=2 | C=4 | C=100 |
|---|---|---|---|---|---|
| 6, 12 | 900 | 400 | 311 | 307 | 307 |
| 6, 16 | 7 952 | 3 368 | 2 441 | 2 385 | 2 385 |
| 6, 20 | 38 640 | 16 174 | 11 251 | 10 947 | 10 947 |
| 10, 16 | 7 952 | 1 181 | 416 | 218 | 208 |
| 10, 20 | 184 500 | 25 862 | 6 024 | 2 352 | 2 241 |

Raising C helps, then saturates: the deficit is **not** the finite-state restriction but the geometry of the
two fans. Their radii are j−1 and m−j, summing to m−1, and a certificate needs at least two paired a-events
inside one fan; words with one long gap (survivors at (6,12): γ = (0,0,0,0,2,4), (0,0,0,0,3,3), (0,0,0,0,4,2))
admit no mismatch position j whose fan sees two a's on both sides. My first guess — that the survivors are the
words whose only 2-defect is at the wrap gap — is **false**: 290 of the 307 survivors at (6,12) have an
internal 2-defect.

**Conclusion on EQ-2q.** Still open. New: (a) the D-counter of `r10_2q.md` is unnecessary, the sorting can sit
inside the non-square certificate itself; (b) the belief that the two arches must cross (`r10_2q.md` §3 item 1,
`r11_eq2q.md` §4) is **false in general** — they cross only for the words above; (c) any proof of ¬EQ-2q must
now also defeat L_C, and since ¬EQ-2q ⇒ Q not CF (r11 §3), it stays strictly harder than the main conjecture,
so the row-2q route should not be pursued from the negative side.

## 5. R5: effect on the gcd barrier of `R4/reports/uniform.md`

Cor 2.2 there demands a regular R with two coprime exponents in E(R), and §3 proposes R6 = (a(ab⁺)⁺)^6, with
Q ∩ R6 = R6 ∩ coPow_2 ∩ coPow_3, on the heuristic that two length-counting certificates cannot be nested in
one tree. Lemma M is a counter-heuristic: the fan certifying coPow_2 *already* compares at every **even**
index distance for free, so a coprime periodicity test can ride on the same fan at no crossing cost. For R6
the cube test compares blocks z_i vs z_{i+2} — again an even distance — so the mechanism transposes verbatim
with blocks z_i ∈ a(ab⁺)⁺ in place of gaps. I did not build that grammar or measure its coverage, so this is
[assessment]; but it shifts the expectation, and it identifies the real obstruction in §4 as *positional*
(fan radius / event count), which is quantitative and invisible to one-length counting arguments.

## 6. R6: the set B, and the recombination step

* **Correction to the naive B.** For B = {#a = #b} the exponents available at length n = 2m are the divisors
  of m. At n = 2^{j+1}, and at every n = 2p^k, only prime-power exponents occur, so gcd E ≥ 2 and
  `uniform.md` Prop 2.1 applies *length by length*: Q ∩ B ∩ Σ^{2^{j+1}} = B ∩ coPow_2 ∩ Σ^{2^{j+1}}.
  So "balanced" alone does **not** make coprime exponents interact at every length. The smallest fix is
  B = {#a = #b} ∩ {6 | |w|}; but whether Q ∩ B CF ⇔ Q CF for that B does **not** follow by composing §5(2)
  and §5(6) of the prompt, because σ(x) = ab, σ(y) = aabb does not control |σ(u)| mod 6. Unresolved.
* **Recombination.** Intended step: primitive w₁, w₂ ∈ L of *different* lengths whose derivations share a
  nonterminal A (A ⇒* x in w₁ = αxβ, A ⇒* y in w₂), conclude αyβ ∈ L is a power. Both hypotheses are needed:
  **completeness** supplies w₁, w₂ (all of Q ∩ B lies in L), **power exclusion** says αyβ ∈ L must be
  primitive. The step that fails is pinning A: nothing forces A to derive a designated factor, and the grammar
  may place its fans so that x and y differ only where it is free — the same failure as P2 of
  `R2/r11_eq2q.md` §3 and as G* × DFA(R) against the pump-to-the-diagonal lemma (`uniform.md` §1(1)). No
  mechanism found; I report no progress rather than a weakened version.

## 7. Status table and least-trusted step

| item | label |
|---|---|
| R1 (row_{2q} = NonSq ∩ Not2P; odd lengths and q = 2 regular-free) | written proof |
| Lemma M (i), (ii) | written proof + exhaustive check (0 violations) |
| L_C is CF, unbounded ambiguity, L_C ∩ row_{2q} ⊆ Q | written proof + computational |
| Coverage table §4 | computational (exhaustive) |
| "Two coprime exponents interact" is not by itself an obstruction (R6) | assessment |
| B = {#a = #b} has gcd E ≥ 2 at lengths 2p^k | written proof |
| EQ-2q; forced power by recombination | open / no progress |

**Least trusted:** the claim in §2 that *every* CF non-square certificate is two mirror fans, hence that §4's
deficit is a barrier for the whole "annotate coPow_2" family. The mirror is forced for two *adjacent*
equal-length blocks, but the position constraint only requires |β|+|γ| = |α|+|δ|, which also admits the
nested shape (α↔δ outer, β↔γ inner) and mixtures; I checked only the classical shape. A nested-shape scan is
centred at the word centre and might cover part of §4's residue. Second least trusted: the R6 transposition
in §5, which is an analogy, not a construction.

Files: this report; `infinite-ambiguity/round6/scripts/core_mirror.py` (reproduces §3 soundness and the §4
table; `python3 core_mirror.py`).
