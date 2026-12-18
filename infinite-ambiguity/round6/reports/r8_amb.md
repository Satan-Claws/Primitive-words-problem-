# r8_amb — the forced-ambiguity lever (Wich C_exp + recombination): **the route is vacuous, and the exponential branch is the whole conjecture**

Task: the first-wave target "Use the forced ambiguity" (`infiniteambiguityprompt.md` §9) — combine Wich's
exponential criterion C_exp with recombination (`R4/reports/multitree.md`) to force a non-primitive word.
Untouched in rounds 6–7.

**Routes reopened: none.** This report closes the target. Nothing from §6 / `R4/REGISTRY.md` is reopened; the
conclusion is that the route *reduces to* the already-blocked ordinary-pumping route.

Notation: Σ = {a, b}, Q = primitive words. G is reduced, ε-free and cycle-free, N its nonterminals,
am_G(A, γ) the number of derivation trees for A ⇒* γ, A_G(n) = max_{|w| ≤ n} am_G(S, w).

---

## 0. Verdict

| Claim | Status |
|---|---|
| **Lemma Y.** All 2^m hybrids of a C_exp pair have **one and the same yield**. The hybrid family is a single word. | [written proof] |
| **Lemma R.** For the two canonical C_exp shapes the *whole recombination closure* of that forest is exactly the ordinary (two-sided, independently iterated) pumping family of the loop at A. | [written proof + exhaustive check] |
| **Counterexample X.** An explicit cycle-free, exponentially ambiguous G_X with C_exp and ∅ ≠ L(G_X) ⊊ Q whose entire recombination closure is primitive. So "C_exp + recombination ⇒ a non-primitive word" is **false as a mechanism**. | [written proof + exhaustive check] |
| **Prop E.** Q context-free ⟹ some cycle-free grammar for Q is exponentially ambiguous (A_G(n) = 2^{Θ(n)}, C_exp holds). | [written proof + check] |
| **Cor E1.** "No exponentially ambiguous CFG generates Q" ⟺ "Q is not context-free". | [written proof] |
| **Cor E2.** Wich's dichotomy does **not** split the problem: the exponential branch carries 100 % of it, and step 3 (polynomial) is not half of step 4. | [written proof] |

Script: `scripts/r8_amb_check.py` (pure Python, < 5 s, 1 core). All checks PASS.

---

## 1. What C_exp actually says: the interface pins the material

Wich DLT'99 Def 2.7 (as recorded in `polynomial-ambiguity/round3/polysizeprimitiveprompt.md` §4.1):
C_exp holds for G iff there are A ∈ N and α, β ∈ (N ∪ Σ)* with **am_G(A, αAβ) > 1**, where αAβ carries no
useless and no ε-symbols; and (Thm 4.4) G is exponentially ambiguous iff C_exp holds.

Expanding every nonterminal of α and β by one fixed terminal tree (the same one in both trees, which preserves
structural distinctness) gives the terminal-interface form used in `R2/r17_gstruct.md` Lemma IF:

> **(C_exp-t)** there are A ∈ N, terminal U, V with UV ≠ ε, and two **distinct** pumping trees t₁ ≠ t₂ for
> A ⇒* U A V.

The phrase "same interface" therefore means **same U and same V**. This is the point on which the proposed
route turns, and it turns against it: the two trees do *not* "pump different material into the same interface".
They pump **identical** material; they differ only in internal tree structure.

## 2. Lemma Y (yield invariance) [written proof]

Let t₁ ≠ t₂ be as in (C_exp-t). Fix a context S ⇒* s A t and a closure A ⇒* z (s, t, z terminal; these exist
because G is reduced). For σ ∈ {1, 2}^m let T_σ be the tree obtained by composing t_{σ₁} ∘ ⋯ ∘ t_{σ_m} inside
the context and closing with z. Then

> the T_σ are 2^m pairwise distinct parse trees of G, and **yield(T_σ) = s U^m z V^m t for every σ**.

*Proof.* Composing pumping trees concatenates interfaces; every t_i has the same interface (U, V), so after m
compositions the hole sits between U^m and V^m regardless of σ. Distinctness is `R2/r17_gstruct.md` Lemma IF
step 3 (two σ's first differing at index j have A-nodes with the same span there, which would force t₁ = t₂). ∎

**Corollary Y1 (the target is empty, not hard).** The map σ ↦ yield(T_σ) is constant. There is exactly **one**
candidate word, and under L(G) = Q it is primitive by hypothesis. "Some hybrid yields a non-primitive word"
has no candidate to test. This is strictly worse than an ordinary pumping pair, which at least sweeps out
{s U^i z V^i t}_{i ≥ 0}: the *exact* interface match is precisely what removes all freedom.

## 3. Lemma R (the recombination closure) [written proof + exhaustive check]

`R4/reports/multitree.md` Lemma 1: grafting the subtree at a node (B, [k, l)) of one tree of x into a node
(B, [i, j)) of another gives a parse tree of x[0,i)·x[k,l)·x[j,n) ∈ L(G). For the forest F_m of
x_m = s U^m z V^m t put Graft(F_m) = { x_m[0,i)·x_m[k,l)·x_m[j,n) : (B,[i,j)), (B,[k,l)) items of F_m }.
Lemma Y says the hybrid *choice* adds no word, so everything must come from Graft. It does not:

**(i) Duplication witness.** For the canonical witness of Prop E (a fresh A° with copies of A's rules plus
A → A°) the item set of the enlarged forest is the base item set plus A°-items **at exactly the spans that
A already occupies**. Hence Graft(F_m) equals the graft set of the base grammar: the 2^{m+1} extra trees
contribute *not one* new word. [verified exhaustively for i ≤ 5 in `r8_amb_check.py`, part (2)]

**(ii) Left/right-recursive witness (Wich Cor 3.21).** If A ⇒⁺ Aβ and A ⇒⁺ αA, then on x = s U^i z V^j t the
A-items of the forest are exactly (A, |s| + a|U|, |x| − |t| − b|V|) for 0 ≤ a ≤ i, 0 ≤ b ≤ j. Grafting
(A, 4a, ·) into (A, 4a′, ·) gives s U^{a′+i−a} z V^{(j−b)+b′} t, so
Graft(F) = { s U^c z V^d t : 0 ≤ c ≤ 2i, 0 ≤ d ≤ 2j } — exactly the **two-sided pumping family of the same
loop**, with independent exponents and nothing else. [proved for G_X of §4; verified exhaustively there]

So in both shapes that Wich's own criteria produce, C_exp + recombination delivers exactly what the ordinary
pumping lemma already delivers for any CFL, and nothing else. That family is blocked: §6 "Families x^p y lie
inside DCFLs {r#a − s#b = ±1} ⊆ Q", and `R4/reports/periodic.md` Bar3/Bar4 (no iteration lemma forces the
power-producing pump). **The route collapses onto the blocked pumping route.**

## 4. Counterexample X [written proof + exhaustive check]

> G_X :  S → A,  A → aabb A | A ba | a.

- Cycle-free and reduced. A is both left- and right-recursive, so by Wich Cor 3.21 **C_exp holds**, with the
  explicit witness at interface (aabb, ba): A → aabbA → aabb(Aba) and A → Aba → (aabbA)ba are two distinct
  trees for A ⇒* aabb·A·ba.
- L(G_X) = { (aabb)^i a (ba)^j : i, j ≥ 0 }. Every such word has #a − #b = (2i+1+j) − (2i+j) = 1; a power v^q
  has q | #a and q | #b, so q | 1. **L(G_X) ⊆ Q**, for every i, j — this is Lemma O (`PA/poly_L.md`) with
  r = s = 1. [exhaustively re-checked to length 13]
- am((aabb)^i a (ba)^j) = C(i+j, i): trees ↔ interleavings of i left-pumps and j right-pumps; the A-spine
  spans recover the interleaving. With i = j = m, n = 6m + 1 and am = C(2m, m) ≍ 4^m = 2^{n/3 + o(n)}:
  **A_{G_X}(n) = 2^{Θ(n)}**, exponentially ambiguous. [checked 0 ≤ i, j ≤ 4; am = 924 at n = 37]
- Its full recombination closure (every pair of same-label forest items, over all words with i, j ≤ 3) stays
  inside L(G_X) and is therefore entirely primitive. [checked]

Consequently the mechanism "C_exp (exact interface match) + recombination ⇒ some word of the closure is
non-primitive" is **false**. Any proof must import language-level information (that L(G) ⊇ Q), exactly as
`R4/reports/multitree.md` concluded for ambiguity in general; the exponential refinement adds nothing.

Note also what Counterexample X settles about the one language-level consequence C_exp has: under the
Cor 3.21 shape it forces the **two-parameter** family { s U^i z V^j t : i, j ≥ 0 } ⊆ Q. That is satisfiable:
G_X realises it. So there is no contradiction to extract there either.

## 5. Prop E: the exponential branch is always inhabited [written proof + check]

> **Prop E.** If Q is context-free, there is a reduced, ε-free, cycle-free G\* with L(G\*) = Q,
> A_{G\*}(n) = 2^{Θ(n)}, and C_exp holding at an explicit witness.

*Proof.* Take any reduced ε-free cycle-free G with L(G) = Q (ε ∉ Q, so ε-freeness costs nothing). Q is
infinite, so some useful A has a loop A ⇒⁺ αAβ with S ⇒* sAt, A ⇒* z, and U = yield(α), V = yield(β),
UV ≠ ε (if UV = ε the loop would give A ⇒⁺ A). Build G\* by adding a fresh nonterminal A° carrying a copy of
every A-rule (right-hand sides unchanged, so still mentioning A), together with the single rule A → A°.
Then L_{G\*}(A°) = L_{G\*}(A) = L_G(A), so **L(G\*) = L(G) = Q**. G\* is cycle-free: A ⇒⁺ A in G\* would need
A → A° and A° ⇒* A, and erasing the A° root turns the latter into A ⇒* A in G. For every m, the word
x_m = s U^m z V^m t (of length O(m)) has a tree with m + 1 A-spine nodes, each of which may be expanded
directly or through A°, giving ≥ 2^{m+1} distinct trees; the upper bound 2^{O(n)} is automatic for cycle-free
grammars. So A_{G\*}(n) = 2^{Θ(n)}, and by Wich Thm 4.4 C_exp holds — explicitly at (A, α, β), with the two
trees "loop directly" and "A → A° then the copied loop". ∎

[Check, `r8_amb_check.py` part (2), on G₀ : S → A, A → abA | a, an *unambiguous* grammar for
{(ab)^i a} ⊆ Q: the duplicated G₀′ has the same language to length 13, am_{G₀′}((ab)^i a) = 2^{i+1} = 2^{(n+1)/2},
and its item set and its graft closure coincide with G₀'s.]

> **Cor E1.** "No exponentially ambiguous CFG generates Q" **⟺** "Q is not context-free".

(⇐ vacuous; ⇒ is Prop E contrapositive.) So that statement is *equivalent to the full conjecture*, not a
sub-lemma, and belongs in `STOP_REPORT.md` §6 beside row-2q, the fold bridge and "a CF subset of Q meeting
every class".

> **Cor E2 (the dichotomy does not split the problem).** By Wich's dichotomy,
> ¬CF(Q) ⟺ [step 3: no polynomially ambiguous grammar for Q] ∧ [no exponentially ambiguous grammar for Q],
> and by Cor E1 the second conjunct **alone** is equivalent to ¬CF(Q). Hence the first conjunct is redundant:
> splitting on the dichotomy puts 100 % of the difficulty into the exponential branch.

Two consequences worth keeping. (a) The brief's phrasing "a proof that no exponentially ambiguous grammar
generates Q would, combined with step 3, close the conjecture" is true but misleading: such a proof closes it
**without** step 3. (b) Step 3 is implied by ¬CF(Q) and the converse is unavailable through the dichotomy, so
proving step 3 in full would leave step 4 exactly where it is. Step 3 keeps its value as §1D item 3 (a
published-level result in its own right), not as half of step 4. — This does **not** contradict the
polynomial campaign's "Exponential form: Negative ⇔ every cycle-free grammar for Q satisfies C_exp"
(`round3/polysizeprimitiveprompt.md` §5.2): there "Negative" is the negative resolution of *step 3*, for which
the equivalence is just Thm 4.4. Read as a statement about step 4 it would be false, by Prop E.

## 6. What remains on the other side

Nothing new is unblocked here; the point is the opposite. After this report the honest statement of the
ambiguity-structure attack is:

- **Exponential branch:** closed as a *source of leverage* (Lemma Y, Lemma R, Counterexample X) and equivalent
  to the whole conjecture as a *target* (Cor E1). Do not spend a round on it.
- **Polynomial branch (step 3):** the only branch where the dichotomy gives usable structure
  (`PA/poly_P.md` Lemma 3P: simple-ring SCCs, amb(w) a sum of vector partition functions over laminar
  skeletons), and the only branch that is weaker than the conjecture. Its exact gap is Lemma G\*
  (`PA/POLY_FINAL.md` §2); it is the subject of `polynomial-ambiguity/round3/`.
- Consistent with `STOP_REPORT.md` §8: the sharpest live target remains Bar4 in its CL5 form (pinning two
  pumped blocks Ω(n) apart), which is a *control* problem about one tree, and is untouched by anything above.

## 7. Step I trust least

**Lemma R(ii) in general form.** I proved and checked that the recombination closure is exactly the ordinary
pumping family for the two canonical C_exp shapes (duplication; left-and-right recursion, Wich Cor 3.21). For
an *arbitrary* C_exp witness t₁ ≠ t₂ the two trees may carry same-label nodes at genuinely different spans, and
then Graft(F_m) can be strictly larger than the pumping family. I claim only that whatever extra words appear
are a consequence of the grammar being ambiguous on x_m — which `R4/reports/multitree.md` already confines to
L(G) — and not a consequence of C_exp. Lemma Y, Counterexample X and Prop E do not depend on Lemma R(ii) and
are the load-bearing results; Cor E1/E2 depend only on Prop E.

Second least trusted: the passage from Wich's sentential interfaces α, β ∈ (N ∪ Σ)* to terminal interfaces
(U, V) in §1. It is routine (expand identically in both trees, which preserves structural distinctness) and it
is the same step `R2/r17_gstruct.md` Lemma IF takes, but I did not re-derive Def 2.7 from the paper.

## 8. Files

- `infinite-ambiguity/round6/scripts/r8_amb_check.py` — all checks, PASS.
- Used: `R4/reports/multitree.md` (Lemma 1), `R2/r17_gstruct.md` (Lemma IF),
  `PA/POLY_FINAL.md` §1, `PA/poly_L.md` (Lemma O), `R4/reports/periodic.md` (Bar3, Bar4),
  `polynomial-ambiguity/round3/polysizeprimitiveprompt.md` §4.1 (Wich Def 2.7, Thm 4.4, Cor 3.20/3.21).
