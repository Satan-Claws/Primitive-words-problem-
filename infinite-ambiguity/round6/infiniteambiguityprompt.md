
You are a theoretical computer science researcher working on an open problem in formal language theory.

# Open problem: can an infinitely ambiguous grammar generate the primitive words?
## 0. Kickoff (do this first)


Clone https://github.com/ajax711/Primitive-words-problem-


Work in the repository branch `claude/magical-allen-ch9hzl`. All paths below are relative to its root.

This is **round 6** of the infinite-ambiguity line (rounds 4–5 are in `R4/`). Write all new files under
`infinite-ambiguity/round6/`. Read every earlier campaign, but do not modify it.


**Path prefixes**
- `R4/` = `infinite-ambiguity/claude_round4-5_2026-11-18/` (previous infinite-ambiguity campaign; registry `R4/REGISTRY.md`)
- `IA/` = `infinite-ambiguity/codex_2026-11-17_to_11-18/unbounded-investigation/` (Codex campaign)
- `PA/` = `polynomial-ambiguity/claude_2026-11-18_to_11-19/reports/` (polynomial-ambiguity campaign)
- `OC/` = `context-free/old_campaigns/claude_2026-11-07_to_11-08/`
- `OA/` = `context-free/old_campaigns/openai_2026-11-09_to_11-17/`
- `RESULTS_INDEX.md` lists every result in the repository with its file and status. Read it first.

## 1. The problem in one paragraph

Does there exist a context-free grammar G whose language is exactly the set Q of primitive words over {a, b}?
G must accept every primitive word and reject every non-primitive word. No bound on the ambiguity of G is imposed.

The conjectured answer is **no** (Dömösi–Horváth–Ito, open since 1991).

Unambiguous grammars (Petersen 1996) and finitely ambiguous grammars (Lean-checked, this repository) are already
excluded. Any grammar that remains must be infinitely ambiguous. **This round attacks that remaining case, which
is the full conjecture.**

## 1A. Where this round sits in the larger problem

**The big question.** Is Q context-free? Conjectured **no**.

**Decomposition by ambiguity.** If a grammar G with L(G) = Q exists, each step below narrows what G must look like.

| Step | Statement | Status |
|---|---|---|
| 1 | No unambiguous grammar generates Q | [published] Petersen 1996 |
| 2 | No finitely ambiguous grammar generates Q | [Lean-checked] `finitely-ambiguous/` |
| 2½ | Every cycle-free grammar for Q has A_G(L) = Ω(√(log L / log log L)) (Theorem P) | [written proof] `PA/POLY_FINAL.md` §1 |
| 3 | No polynomially ambiguous grammar generates Q | open; the subject of `polynomial-ambiguity/round3/` |
| 4 | **No infinitely ambiguous grammar generates Q, i.e. Q is not context-free** | **open: primary target of this round** |

**Why step 4 is the whole problem.** Any grammar can be made infinitely ambiguous without changing its language,
for example by duplicating a nonterminal (`R4/reports/multitree.md`). So "some infinitely ambiguous grammar
generates Q" is *exactly* "Q is context-free". Steps 1–2 are therefore not just side facts: they tell you what any
grammar for Q is forced to look like. The hypothesis you may exploit is:

> G is a cycle-free CFG with L(G) = Q. Then G is not finitely ambiguous (step 2), its ambiguity grows at least as in
> Theorem P (step 2½), and every finite-ambiguity sub-structure is ruled out on the slices R_m.

Unbounded ambiguity is **proved as a consequence** of L(G) = Q; it is not an assumption. What is *not* known is
whether any such G exists.

**Primary task.** Step 4, in either direction, exactly as specified in §3.

**Permitted detour.** If a concrete idea settles step 3 (polynomial ambiguity) instead, you may pursue it.
- "Concrete" means a specific lemma or construction whose first step can be checked, not a general intuition.
- Record the idea in one line in the registry before spending effort on it.
- If it stalls, record where and return to step 4.
- Do not duplicate the polynomial-ambiguity campaign; read `polynomial-ambiguity/round3/` first if it exists.

## 1B. Results already available

Every available result is in §4 with its status label, and indexed in `RESULTS_INDEX.md` (§§1–10). Use them; do
not reprove them.

## 1C. Routes already tried

Every route already tried is in §6 with the reason it is blocked, and in `R4/REGISTRY.md` and
`RESULTS_INDEX.md` §4. Avoid these unless you have a specific new mechanism, and state that mechanism in one line
in the registry before reopening the route.

## 1D. What counts as a successful outcome

Any one of the following ends the round, once it has passed a gated audit (§9):

1. **A proof that no CFG generates Q** (Q is not context-free). This settles the conjecture.
2. **An explicit CFG or PDA G with L(G) = Q**, with both inclusions proved for every word, including ε, unary
   words and lengths 1 and 2. This refutes the conjecture.
3. **A proof that no polynomially ambiguous grammar generates Q** (step 3), reached through the permitted detour.
   This does not settle step 4 but is the next published-level result; return it.
4. **A non-context-free regular slice**: an explicit regular R with Q ∩ R proved not context-free. This implies 1.

Partial results are recorded in the registry but do not end the round (§7).

## 2. Notation and definitions

**Words and primitive words**
- Σ = {a, b}. Σ* is the set of finite words, including ε. Σ⁺ = Σ* \ {ε}.
- w ∈ Σ⁺ is *primitive* if w ≠ uⁿ for every u ∈ Σ⁺ and every n ≥ 2. ε is not primitive.
- Q is the set of primitive words. Q is closed under cyclic shift (conjugacy) and reversal.

**Grammars**
- A CFG is G = (V, Σ, R, S); *cycle-free* means no A ⇒⁺ A. Every CFL has a cycle-free grammar.
- amb_G(w) is the number of derivation trees for w; A_G(n) = max_{|w| ≤ n} amb_G(w).
- *finitely ambiguous*: sup_w amb_G(w) < ∞. *polynomially ambiguous*: amb_G(w) ≤ C|w|^k.
  *infinitely ambiguous*: sup_w amb_G(w) = ∞.

**Slices**
- A *slice* is Q ∩ L(D) for a DFA D. Q CF ⇒ every slice CF. A non-CF slice proves Q not CF.
- A *bounded slice* lies in w₁* ⋯ w_r*. R_m = a(ab⁺)^{m−1} a (ab⁺)^{m−1} is the slice of `finitely-ambiguous/PROOF.md`.

**Anti-misreading clauses**
- The statement is **inherent**: it quantifies over *all* grammars with L(G) = Q. A result about one grammar or one
  natural family proves nothing.
- "Q is not CF" is the target. Ambiguity lower bounds are tools, not the target.
- Bounded slices of Q are often CF (§4.3). Showing a slice is "hard" or "ambiguous" is not a non-CF proof.

---

## 3. The problem, exactly

Determine whether there is a CFG G with L(G) = Q.

**Negative resolution.** For every CFG G over {a, b}, L(G) ≠ Q. Equivalently, every cycle-free grammar with
L(G) ⊇ Q generates some non-primitive word, or every one with L(G) ⊆ Q misses some primitive word.

**Affirmative resolution.** An explicit G (or PDA) with L(G) = Q, soundness and completeness proved for every word.
This would refute a 35-year-old conjecture and must be audited with that in mind.

Assume a complete resolution exists, but do not assume in advance which way it goes.

Do **not** replace the target by:
- an ambiguity lower bound of any rate (already the subject of steps 2–3);
- a restricted-class theorem (linear, metalinear, FR, finite index, deterministic, unambiguous);
- non-context-freeness of a language that is not a slice of Q (unless a rational transduction *from* Q to it is
  given, in the correct direction).

---
## 4. What is known

Status labels, to be kept in every output: **[published]**, **[Lean-checked]**, **[audited report]** (written proof
plus independent audit), **[written proof]** (not audited), **[computational]**, **[assessment]**, **[conjecture]**.

### 4.1 Published
- **[published]** Petersen (TCS 161, 1996): Q is not an unambiguous CFL. Q is not deterministic CF; Q is not linear
  (S. Horváth 1995).
- **[published]** Lyndon words are not CF (Berstel–Boasson); unbordered words are not CF (Rampersad–Shallit–Wang
  2011). Confirm exact statements before use.
- **[published]** Kászonyi–Katsura: Q ∩ (ab*)ⁿ CF for n with ≤ 3 prime-power factors (cited second-hand in
  `context-free/reports/scout.md`; verify before relying on it). n = 210 is the first open case.
- **[published]** Wich (DLT 1999): exponential/polynomial dichotomy of ambiguity for cycle-free grammars.

### 4.2 What any grammar for Q must look like (exploit these)
1. **[Lean-checked; audited] Not finitely ambiguous.** On R_m some word has ≥ ⌈m/2⌉ trees.
   `finitely-ambiguous/PROOF.md`, `finitely-ambiguous/lean/FiniteAmbiguity/Main.lean`. Do not reprove.
2. **[written proof] Theorem P.** A_G(L) = Ω(√(log L / log log L)) (`PA/POLY_FINAL.md` §1).
3. **[written proof] Structure on slices** (`PA/poly_P.md`): under polynomial ambiguity, strongly connected components
   are simple rings and amb(w) is a sum of vector partition functions over laminar skeletons (Lemma 3P). Under
   *exponential* ambiguity this structure is lost; Wich's criterion C_exp then holds (two pumping trees with the
   same interface).
4. **[written proof] Recombination** (`R4/reports/multitree.md`): swapping subtrees between competing parses of
   one word stays inside L(G). All language-level barriers (§6) still apply under infinite ambiguity.
5. **[written proof] Ogden ceiling** (`R4/reports/ogden.md`): L is CF iff ∃N such that every word has a tree with
   ≤ N labels generating only words of L. So every iteration lemma is a weakening of "Q CF".

### 4.3 Slices: what is CF, what is not
- **[audited report]** On R = a(ab⁺)*a(ab⁺)* every non-primitive word is a square, so Q ∩ R = R ∩ coPow₂ is CF
  (`R4/reports/uniform.md`). The finite-ambiguity slices cannot refute CF-ness.
- **[audited report] gcd barrier.** If the non-primitive words of regular R have root-exponent gcd d ≥ 2, then
  Q ∩ R = R ∩ coPow_d is CF. A non-CF slice needs coprime exponents interacting.
- **[audited report]** coPow_k = Σ* \ {u^k} is CF for every k (`context-free/reports/devil.md`).
- **[audited / written proof]** Many bounded slices are CF: F₆, Q ∩ (ab*)^{2q}, P₁₅ covers, every m with ω(m) ≤ 2
  via L_m CF ⇔ L_{rad(m)} CF (`RESULTS_INDEX.md` §5).
- **[audited report]** Kászonyi–Katsura near-constant region is covered by stratified subsets for every n, including
  210, so one-scale Dickson obstructions fail (`R4/reports/kk.md`).
- **[written proof]** Every bounded CF slice of Q has finite index (`context-free/reports/finiteindex.md`).
- **[assessment]** A non-CF slice, if one exists, must be unbounded or must have n with ≥ 4 prime-power factors.

### 4.4 CF subsets of Q (the affirmative side)
- **[written proof]** Q CF ⇔ some CF P ⊆ Q meets every primitive conjugacy class (CFLs are closed under cyclic
  shift; `OC/campaign/round1/E_constructive.md` Lemma 0).
- **[audited report] T-operator** (`R4/reports/walk.md`, `R4/reports/audit5.md`): first-passage substitution plus
  cyclic shift maps CF subsets of Q to CF subsets of Q; gives L ⊆ Q CF with density ≍ n^{−1/4}, refuting Q½.
- **[audited soundness; computational coverage] 𝒰** (`R4/reports/builder3.md`): a CF 𝒰 ⊆ Q containing every
  primitive word of length ≤ 25 and 27; misses 2 necklaces at length 26, 60 at 28, all balanced.
- **[written proof; computational]** N_∞ tower: sound, Monte Carlo density ≈ 0.947; CF status open
  (`R4/reports/tower.md`). Positive-density CF L ⊆ Q: open.
- **[written proof]** Fold languages Φ_R, F_r are not CF; their union U has density → 1 (`R4/reports/fold.md`).

### 4.5 The sharpest open lemmas (negative side)
- **CL5 [conjecture]** (`R4/REGISTRY.md` cl1 → CL5, `R4/reports/cl5neg.md`): every CFL containing
  T = {1y0y : y ∈ {0,1}*} contains a non-primitive word. CL5 ⇒ CL4 ⇒ Q not CF (via φ: 0 ↦ ab, 1 ↦ aab).
  Proved partial facts: P1–P5, Theorem 9, Lemma R (rigidity), R1 (WLOG L ⊆ ODD), R2 (factor-count certificates
  need unboundedly many runs). CL1–CL3 are **refuted**.
- **Gap G_sp** (`OC/campaign/round3/M_gapG.md` §6): true ⇒ OG(Q), killing all closure+Ogden routes; false ⇒ Q not CF.
- **MP_c not CF for all c < 2** (`OC/campaign/round3/L_mp.md`); proved for 1 < c < 5/4.
- **Kászonyi–Katsura counterexample**: any n with Q ∩ (ab*)ⁿ not CF proves Q not CF.

You may pursue these, refute them, or replace them.

---

## 5. Equivalent forms (each keeps the full problem)

1. Q_k CF ⇔ Q_2 CF for every alphabet size k.
2. Q CF ⇔ Q ∩ (ab*)⁺ CF ⇔ Q ∩ (a⁺b)⁺ CF ⇔ Q ∩ {#a = #b} CF ⇔ Q ∩ (ab + abb)* CF.
3. Q CF ⇔ some CF P ⊆ Q meets every primitive conjugacy class.
4. Q CF ⇔ finitely many CF pairs (L_i, M_i) with L_i·M_i ⊆ Q cover a conjugate of every primitive word
   (`R4/reports/crossing.md`; its Lemma 4 is false as stated).
5. OG(Q) ⇔ colour-loop Ogden for every s (`OC/campaign/round2/H_og.md`).
6. Q ∩ {m divides |w|} CF ⇔ Q CF.

Use them to change viewpoint, not to reprove things.

---

## 6. Traps and blocked routes (do not reopen without a materially new mechanism, stated in one line)

Full list: `RESULTS_INDEX.md` §4 and `R4/REGISTRY.md`. The main ones:

**Counting and analytic**
- Rectangle / fooling-set / communication arguments at one length: Q ∩ Σⁿ is a union of O(n) balanced rectangles.
- Interchange lemma: Q satisfies it. Generating functions: 2-ambiguous CFLs already have Q-like series; supports
  of ℕ-algebraic series are exactly CFLs (circular).
- Density / growth: E′ = {|w|_b = |w|_a + 1} is DCF with growth 2 inside Q; Q½ is refuted.

**Closure and transductions**
- Every rational-transduction image of Q has a semilinear Parikh image; {ww}, {aⁿbⁿcⁿ}, primes, MIX are not images.
- Intersecting with a non-regular language and calling it closure.

**Pumping**
- Ogden within a fixed run structure (holds for large p); defect-only markings; colourings cannot block synchronised
  loops; Gap G dense markings proved true; Corollary M3 flawed.
- Families x^p y lie inside DCFLs {r#a − s#b = ±1} ⊆ Q.

**Certificates and constructions**
- Bounded-size certificates need ≥ ω(n)+1 positions; single linear-functional certificates hit the cyclotomic
  barrier; universal-mismatch, unbordered, Lyndon, bounded-border languages are not CF.
- Fixed context xSy at the start symbol; fixed-K unique cyclic motif; primitive-factor concatenation.
- Testing candidates only to small length: a sound family covered every class to length 21 and failed at 22.

**Slices**
- R_m and any slice with gcd barrier d ≥ 2; one-scale Dickson families; prime-power and ω ≤ 2 block counts;
  near-constant regions of KK slices.

**Near-power witnesses**
- CL1, CL2, CL3 (refuted). Local surgery on a·u·u needs windows Ω(n / log n) (Lemma W, `R4/reports/f2.md`).
- Thue–Morse / cube-free near-powers: every one of 19,771 instances has an escaping window (`R4/reports/thue.md`).

---

## 7. What does not count

- Reproving that Q is not finitely ambiguous, not linear, not unambiguous, not FR, not deterministic.
- Ambiguity lower bounds of any rate (unless they reach step 3 via the detour).
- Restricted-class theorems, unless every grammar for Q is proved to fall in the class.
- Non-CF results for languages that are not slices of Q or transduction images in the correct direction.
- Bounded slices shown hard, ambiguous or large; many are CF.
- Pumped words asserted (not proved) primitive or non-primitive. Check exponent 0, conjugacy across block
  boundaries, and the exact Fine–Wilf bound p + q − gcd(p, q).
- Ogden with marks chosen after the decomposition.
- For the affirmative: grammars correct only up to some length, or with coverage checked only by computer.
- Reductions to unproved statements as strong as "Q is not CF" (e.g. CL5, G_sp presented as proved).
- Computation presented as proof.

---

## 8. Permitted tools

CFG normal forms; Bar-Hillel product with a DFA; pumping, Ogden, interchange lemmas; Parikh's theorem and
semilinear sets; Ginsburg–Ullian / Ginsburg stratified sets for bounded languages; Chomsky–Schützenberger and
algebraic series; Wich's results; combinatorics on words (Lyndon–Schützenberger, Fine–Wilf, conjugacy, Lyndon
factorization, critical factorization); geometry of numbers. Local results may be used with their status labels.

Public search only for ordinary mathematical background, named theorems and checking citations. Do not search for
a solution to this exact problem.

---

## 9. How to use agents

Up to **6** aggressive concurrent agents.

- **Concise, distinct tasks.** Each agent targets one precise lemma, obstruction, construction or audit. Never give
  two agents the same question.
- **No repeated background.** Pass file paths and section references, not file contents or this prompt.
- **No reopening.** Do not reopen a route in §6 without new evidence, stated in one line.
- **Compact returns.** At most about 250 words plus formulas: *claim / status label / proof or exact gap / file refs*.
- **Shared registry.** One file, `infinite-ambiguity/round6/REGISTRY.md`: approach families and status, proved lemmas
  with labels, blocked routes with reasons, computed tables. Agents append at most a few lines.
- **Reports and scripts.** `infinite-ambiguity/round6/reports/<task>.md`, `infinite-ambiguity/round6/scripts/`.
  Computational agents return tables and certificates, not logs.
- **Early stopping.** An agent that reaches a blocked lemma stops and reports one line.
- **Balance.** About one third of agents on the affirmative / constructive side, two thirds on the negative side.
  Group by mechanism (slices, pumping/Ogden, near-power witnesses, structural use of ambiguity, construction).
  If several agents converge on one mechanism, redirect some.
- **Synthesis.** After each wave the root writes at most 15 lines in the registry, then launches the next wave.
  Do not stop after one failed wave.
- **Commits.** Commit and push agent outputs after each wave.

**Audits are gated**
- Audit only a candidate that claims an outcome of §1D, or closes a named lemma (CL5, G_sp, a KK counterexample,
  coverage of 𝒰 for all lengths), and that has passed the proposer's own check against the checklist.
- One auditor per candidate; a second only if the first reports a disputed step. Auditors report the first fatal
  flaw and stop. Never audit negative findings, summaries or exploratory computations.

**Audit checklist**
- inherent statement (all grammars), not one grammar;
- slice is regular and the identity Q ∩ R = … is exact;
- transductions in the correct direction;
- primitivity of pumped words proved, including exponent 0 and conjugacy across boundaries;
- Ogden marks fixed before the decomposition;
- language preservation when moving between arbitrary CFGs and CNF;
- affirmative: soundness and completeness for every length, including ε, unary words, lengths 1 and 2;
- computation presented as proof; circular use of an equivalent form (§5);
- unrefereed or second-hand claims used without reconstruction.

**Suggested first-wave targets** (choose and adapt; one agent each)
- **CL5, negative.** Prove that every CFL containing {1y0y} contains a non-primitive word, using Lemma R and R1–R2
  of `R4/reports/cl5neg.md`. Or construct a CFL L ⊇ {1y0y} with L ∩ powers = ∅ (refuting CL5, which also kills CL4).
- **Use the forced ambiguity.** Combine Theorem P / C_exp structure with recombination (`R4/reports/multitree.md`)
  to show some recombined tree yields a non-primitive word.
- **Non-CF slice.** An unbounded regular R, or n with ≥ 4 prime-power factors (210, 2310), with coprime root
  exponents, and a full non-CF proof of Q ∩ R.
- **Affirmative.** Extend 𝒰 (`R4/reports/builder3.md`) to cover the balanced necklaces it misses at 26 and 28, or
  prove 𝒰-type unions with the T-operator cannot cover all classes.
- **Affirmative.** Is N_∞ (`R4/reports/tower.md`) CF? If yes, does T-operator closure of it meet every class?
- **A genuinely new mechanism** not listed in §6.

---

## 10. Termination

Return when any outcome of §1D is obtained and the argument has survived a gated audit.

Spend at least **1** hour before considering stopping. If after **2** hours no route has been unblocked, stop and
return:
1. the strongest rigorously proved statement, with proof and status label;
2. the exact remaining gap, as one precise lemma with all notation defined, and whether it is weaker, equal or
   stronger than "Q is not CF";
3. the registry of approach families, with where and why each stalled;
4. witness families and counterexamples found.

Before that point, do not return partial results, reductions, restricted-class theorems, ambiguity bounds or
summaries.
