# Round 6–9 stop report: is Q context-free?

Sessions 2026-12-17 and 2026-12-18. Round 6: 08:03–10:35 UTC, six agents. Round 7: 10:43–11:47 UTC, six agents, one of them
an adversarial audit of round 6's main construction (one agent crashed on its output limit and was relaunched; it left no
files). Round 8: 2026-12-18, six agents. Round 9: 2026-12-18, six agents (one relaunched after an output-limit
crash that left no files). No candidate claimed an outcome of the task's §1D, so no §9 gated audit was
triggered in any round.
Task: `infiniteambiguityprompt.md`. Approach log: `REGISTRY.md`. Reports: `reports/`. Scripts: `scripts/`.
`R4/` = `../claude_round4-5_2026-11-18/`, `R2/` = `../../polynomial-ambiguity/round2/reports/`.

**The problem is not resolved.** Neither resolution of §3 is proved. No route was unblocked. Everything below is new in this round
unless stated otherwise; every quantitative claim was re-checked independently by the coordinator (`scripts/coord_*.py`), and the
checks caught one false corollary (§5).

## 1. Strongest rigorously proved statements

**(a) Operator U — a sound, context-free decomposition for balanced words** [written proof; soundness exhaustive to n = 24].
`reports/balanced.md` §1, audited in `reports/r7_auditU.md` (no fatal flaw; soundness independently re-tested on **all 2,102,814
non-primitive words of length ≤ 40**, decoded at every minimum rotation, with 0 primitive type words). Cut a balanced cyclic word at the positions where its walk attains the cyclic minimum. The pieces are
excursions a·Dyck·b, the factorisation is unique and canonical, and the number of pieces r ≥ 1 **always** — where `R4/reports/walk.md`'s
T-operator requires Δ ≠ 0 and so does nothing on balanced words. With τ_C(s) = Exc_s for s < C and τ_C(C) = Exc_{≥C}, set
U_C(M) = Cyc(τ_C(M)). Then

> M context-free with M ⊆ Q_C  ⟹  U_C(M) context-free and U_C(M) ⊆ Q.

*Proof.* w = x^p ⟹ Δ(x) = 0 ⟹ the walk is d-periodic ⟹ x is Dyck ⟹ E_{j+s} = E_j ⟹ the type word is a p-th power. ∎
It is **independent of `walk.md` Lemmas 2–3**, and the same argument refines T to a size-typed T_C.
*Correction (r7_auditU):* the first version of this report added "so it does not inherit their audit caveats". That overstated the
point: `R4/reports/audit5.md` CONFIRMED Lemmas 1–3 and its gaps were in the **density** claims (the T^k exponent outline, a constant
typo, G's lower bound checked only by computer). What U actually avoids is that density outline, not a defect in Lemmas 2–3. Exact count [proved; checked m ≤ 8]: #{w ∈ Σ^{2m} : Δ = 0 with r cyclic minima} = (2m/(2m−r))·C(2m−r, m); so
Cyc(a·Dyck·b) ⊆ Q is CF of density ≍ 2ⁿn^{−1/2}, half the balanced slice.
**Effect:** the balanced misses that stopped the previous campaign (2 necklaces at n = 26, 60 at n = 28) are now covered; 30 fresh
misses appear at n = 30, none balanced, all closed by T_8. The documented pattern — each patch closes every length up to a bound,
new misses of a different type appearing just above — continues.

**(b) Prop D (exact repair distance from T to the non-primitive words)** [written proof; exhaustive n ≤ 32, coordinator-verified n ≤ 24].
`reports/cl5prove.md`. With T = {1y0y} and ODD = both letter counts odd,

> dist(T ∩ Σⁿ, NonPrim ∩ ODD ∩ Σⁿ) = q_min(n) − 1, q_min(n) = least odd q ≥ 3 with q | n and n/q even (none iff n = 2^k).

For 6 | n the distance is 2 and the nearest non-primitive words are **exactly** the cubes (1α0α)³ with |α| = n/6 − 1, the two flips
sitting at 2n/3 and 5n/6. This explains the role of R1 of `R4/reports/cl5neg.md`: restricting to ODD is precisely what removes the
distance-1 squares.

**(c) Theorem W (window rigidity on T)** [written proof; exhaustive n ≤ 28]. `reports/cl5prove.md`. Every length-preserving graft at one
nonterminal — equally the interchange lemma and the linear-grammar rectangle — is a single-window transplant of two T-words. If the
result is v^q then q is odd ≥ 3, n/q is even, and with e = n/(2q) the window satisfies | |I| − n/2 | < n/q ≤ n/3 with endpoints pinned
to eZ. **Cor W1:** for n = 2^k no mixing of two T-words is ever non-primitive (coordinator-verified exhaustively at n = 8, 16).

**(d) Theorem C (no combinatorial obstruction to refuting CL5)** [written proof, every length]. `reports/cl5refute.md`. With
M_c(w) = {j : w_j ≠ w_{c−j}} and t_c = |M_c|/2: w = v^q ⇒ q | |M_c| for every axis (Lemma D, the reflection analogue of R2). Hence
C** = {w ∈ ODD : for every odd prime p | m there is an axis c with p ∤ t_c} contains no non-primitive word, and **T ⊆ C**, proved for
every length** by an F_p[Z_n] argument. **Prop NS:** {(a, b) : gcd(a, b) ∈ 2^ℕ} is not semilinear, so by Parikh the count test is not
context-free — killing the hope named in `R4/reports/cl1.md`.

**(e) Theorem C_slice (the h = 1 two-scale Dickson obstruction fails for every n, 210 included)** [written proof; hypothesis verified
exactly for n = 6, 10, 12, 15, 30, 42, 210]. `reports/slice.md`. With A_n = (Σ_p V_{n/p})^⊥ = {f : spec(f) ⊆ {k : gcd(k, n) = 1}} of
dimension φ(n) (coordinator-verified, including dim = 48 at n = 210): for any g and any δ outside Q·proj(g), a stratified cover exists.
With `R4/reports/kk.md` Theorem A (one-scale), **both the one-scale and the h = 1 two-scale routes to a non-CF Kászonyi–Katsura slice
are now closed for every n.**

**(f) Row characterisation and an exponent-uniform certificate** [written proof + computational]. `reports/core.md`. On row_{2q}
(#a = 2q, q an odd prime), w ∈ Q ⟺ w is not a square and the cyclic gap vector is not cyclically 2-periodic (coordinator-verified for
#a = 6 and #a = 10). This yields an explicit CFL L_C of **unbounded ambiguity** with L_C ∩ row_{2q} ⊆ Q for every odd prime q, excluding
the coprime exponents 2 and q in one derivation uniformly in q. Its completeness fails and saturates (10,947 of 38,640 primitive words
uncovered at #a = 6, |w| = 20).

**(r8) Theorem DK — the (D_k) target, proved** [written proof; coordinator-verified]. For k = o(n) there is no **infinite**
context-free L with D_k(w) > |w|/2 for every w ∈ L. Bar-Hillel: inside v^i a length-k window is determined by its start mod
|v|, so D_k(u v^i w x^i y) ≤ |z| + 2k − 2 independently of i while the length grows. Rotation-density and ambiguity are both
irrelevant. Consequence: Lemma CF-UF is false; see §7 for the correction this forces.

**(r8) Theorem B — no operator with a finite type partition is complete** [written proof; coordinator-verified]. For any
factorisation scheme (S, Fac) with (F1)–(F2) and any finite partition π of S, two distinct same-class factors f ≠ f′ give
w = f f′ primitive with type (c, c) imprimitive, so no sound operator of that π accepts it. With Lemma CS
(Op_π(M) ⊆ Q ⟺ M ⊆ Q_π) this holds at every level of any tower, and a finite union of schemes has a finite common
refinement, so one w escapes all of them at once.

**(r8) Theorem D — T transports density, it does not create it** [written proof]. |T_C(M) ∩ Σⁿ|/2ⁿ = 2 Σ_D P(Δ=D)·ν_{n,D}(Rot M),
and |Δ| concentrates on D ≍ √n, so every finite U/T tower has density → 0. Hypothesis: a fixed finite type alphabet.

**(r8) Theorem B1 — R6 solved exactly** [written proof; coordinator-verified on all 832,046 words with |w| ≤ 30]. For
w = z₁⋯z₆ ∈ (a(ab⁺)⁺)⁶: w ∈ Q ⟺ ¬(z₁=z₄ ∧ z₂=z₅ ∧ z₃=z₆) ∧ ¬(z₁=z₃=z₅ ∧ z₂=z₄=z₆), because the cyclic `aa`-count is
exactly 6 and so k | 6.

**(r8) ULP and BIG — two sound certificates outside both new barriers** [written proof; coordinator-verified on all 2,326
non-primitive words to length 21]. ULP = "the longest canonical piece is attained once" (density → 1); BIG = "some canonical
piece is longer than n/2" (density ≈ 0.67). Soundness is immediate from (F2). Neither is an Op_π for finite π, so Theorems B
and D do not apply. **The CF status of BIG is open and is the sharpest constructive question on the board.**

## 2. The exact remaining gap

All four negative mechanisms stalled at the same wall, which this round can now state precisely.

> **Gap Lemma (length-changing surgery on T).** There is a constant-free statement to prove: for every context-free G with
> T ⊆ L(G), some w ∈ T admits a pumping decomposition w = αβγδε, βδ ≠ ε, whose pumped image αβ^iγδ^iε (i ≠ 1, so of length n′ ≠ n) is a
> proper power. Equivalently: drop the words "length-preserving" from Theorem W.

Notation: Σ = {0, 1} here, T = {1y0y : y ∈ Σ*}, NonPrim = {v^q : q ≥ 2}; "pumping decomposition" is the ordinary Bar-Hillel one for a
fixed grammar of L(G); a word is a *proper power* if it equals v^q for some q ≥ 2.

**Why this is the gap, not a restatement.** Theorem W settles every *length-preserving* surgery: the window must be central to within
n/3 and its endpoints lie on the lattice eZ, and for n = 2^k no such surgery ever produces a power. Prop D shows the targets are a
2^{−n/3+o(n)} fraction of T, so no 1/poly-density pigeonhole (interchange, rectangles) can reach them. Theorem C shows the obstruction is
not combinatorial: a sound covering certificate for T exists.

**Round 7 update — the target is the SQUARE, not the cube, and the route is not arithmetically blocked.** `reports/r7_pump.md` Prop S
[proved; coordinator-verified over all 8,191 cases]: for every y ∈ 1Σ*0, the word w = 1y0y ∈ T with β the first letter of the second copy
of y and δ its last letter satisfies **αβ²γδ²ε = (1y0)²** — a square, reached by inserting two letters. So the "odd q ≥ 3, distance 2,
cubes" picture of Prop D is an artefact of length preservation. Minimum span is 1 at every n ≤ 16, so no lower bound on |β| + |δ| exists
and witnesses are abundant. Theorem X [proved; exhaustive n ≤ 14] constrains where any successful pumping can sit (P ∤ D(0); at most three
constant runs; P | D on every long run), and Cor X1 gives the band at q = 3.

**So the obstruction is now located precisely, and it is not arithmetic.** It is a *control* problem: force a grammar to place β and δ at
two prescribed positions Ω(n) apart. Ogden's lemma pins one of them; Bader–Moura excludes regions but cannot separate β from δ. This is
the CL5 instance of **Bar4** (`R4/REGISTRY.md`). That this is genuinely the only obstruction is an [assessment], not a theorem.

**Strength.** The Gap Lemma is CL5, hence **strictly stronger** than "Q is not context-free" (CL5 ⇒ CL4 ⇒ Q not CF, via φ: 0 ↦ ab,
1 ↦ aab; `R4/reports/cl1.md` P3). It is therefore sufficient but not necessary.

**Why the alternatives are no easier.** ¬EQ-2q ⇒ Q not CF (`reports/core.md` §6), so row-2q is not a sub-lemma. The bridge from the fold
set to all grammars is equivalent to the whole problem (`R2/r17_bridge.md`). A CF subset of Q meeting every conjugacy class exists iff Q
is CF (prompt §4.4, already known).

## 3. Registry of approach families

See `REGISTRY.md` for the full entries. In brief:

| Family | Mechanism | Outcome | Where it stalled |
|---|---|---|---|
| Partner principle beyond extremal runs | one pumped quantity, one partner interval | **closed** | Q is surgery-robust; ET needs a fragile predicate. Lemma A collapses "near two exponents at once" into J, making the target stronger than CL4 |
| CL5, negative | ET spine pairs instead of Ogden marks | **not proved**; Prop D, Thm W extracted | Under T ⊆ L ⊆ Q a subtree swap yields an arbitrary word of L, so no piece-length bound exists and disjoint-V pairs never appear |
| CL5, affirmative | reflection / fold mismatch counts | **not refuted**; class **closed** | The covering certificate exists and is sound (Thm C) but provably not CF (Prop NS) |
| Balanced gcd ≥ 2 core | completeness + power exclusion on row_{2q} | EQ-2q **open** | Completeness of the mirror-fan certificate saturates; geometric, not arithmetic |
| KK slices | two-scale (flag) Dickson obstruction | **closed for h = 1, every n** | Stratified covers exist for every δ outside a measure-zero direction; soundness of the criterion itself unproved |
| Balanced construction | canonical decomposition of balanced words | **operator U**; no resolution | New misses reappear one length above each patch (n = 30) |
| **(r7)** Length-changing pumping on T | pump to a square, not a cube | **not proved, not refuted**; target reframed | Cannot force β and δ to two prescribed far-apart positions (Bar4) |
| **(r7)** Window combinatorics | Fine–Wilf on bi-infinite extensions | **Lemma C closed and sharpened** to \|I\| ≥ n/3 + 1 | Two-window and unequal-length strengthenings are **false**, with counterexamples |
| **(r7)** Unbounded mixed U/T tower | U makes the decoding map total | **undecided** | Bounded (a*b)^K slices provably cannot witness non-CF-ness; the cascade objection is a theorem about one construction style only |
| **(r7)** Nested certificate shape on row_{2q} | reflection vs shift pairing | **adds nothing** | It generates the even-length non-palindromes, so it accepts 56 of 64 squares at n = 12 |
| **(r7)** Audit of operator U | adversarial verification | **SURVIVES** | Soundness re-tested on all 2,102,814 non-primitive words to length 40 |
| **(r7)** Unique-factor certificates | counting criterion instead of ET's extreme-value step | **ET cannot be extended** (closed) | Surgery *restores* the certificate: the same Ω(n/log n) wall as `R4/reports/f2.md` |
| **(r7)** UMR_cyc | anchor the seam by a regular partition | **seam is not the obstruction** | Anchored sets have density Θ(1/n) against 0.71, so no finite partition anchors it |
| **(r8)** (D_k) target | Bar-Hillel on the window count | **PROVED** (and the round 7 gloss on it corrected) | Nothing — it is settled. But it yields nothing about DENSE-SOUND; see §7 |
| **(r8)** Bar4, counting attack | pigeonhole witness demands against position classes | **closed** | max_σ \|SAFE(σ)\| = \|T ∩ Σⁿ\|: the grammar may route all of T through one safe tuple. Cardinality never becomes identity |
| **(r8)** Operator closure (T, U, towers) | finite type partition at any depth | **closed** | Theorem B: f f′ is missed for two distinct same-class factors; Theorem D: density → 0. Two sides of the same hypothesis |
| **(r8)** Forced ambiguity (Wich C_exp) | two pumping trees, same interface, then recombine | **closed** | Identical interface ⇒ identical yield, so the 2^m hybrids give **one** candidate word. Cor E1: the exponential case is the whole conjecture |
| **(r8)** Unbounded slice R6 | coprime root exponents, gcd barrier inapplicable | **solved exactly; ruled out** | Q ∩ R6 is co-sparse (99.94 % primitive), so no iteration lemma bites |
| **(r8)** Positive-density CF subset | unbounded comparison instead of a finite partition | **open, and newly concrete** | ULP and BIG are sound and dense; is BIG context-free? |
| **(r9)** Coverage of ULP/BIG | Theorem B with finiteness dropped | **CLOSED** | Theorem U1: any *non-injective* type map misses [f f′]. Length collides, so both miss classes whatever their CF status |
| **(r9)** PDA for BIG via L_big | guess the first passage, push, compare to n/2 | **impossible** | Theorem N1: L_big is not CF (Ginsburg on the fixed rotation). BIG = Cyc(L_big) still open, since Cyc does not reflect CF |
| **(r9)** Bar4 residue classes | cross-length grafts via position residues | **unnecessary** | Lemma R\* needs only the nonterminal; the pigeonhole is k-way. Round 8 measured the wrong closure |
| **(r9)** Forced slack outside T | what a CF superset of T must add | **exponential but useless** | Same order 2^{n/2} as T itself, so no pigeonhole follows. Theorem MON names the trap instead |
| **(r9)** UF_k predicate target | DK-style mechanisms, now applicable | **open** | Pumping does destroy UF_k (Prop D), so the route is live again; anchoring holds only on a thin sub-family |

## 4. Witness families and counterexamples

- Nearest non-primitive words to T, for 6 | n: exactly the cubes (1α0α)³, |α| = n/6 − 1, at distance 2, flips at 2n/3 and 5n/6.
- For n = 2^k there is no non-primitive word in ODD at all, so T is unreachable there by any surgery.
- Balanced misses: n = 26 and 28 now covered; 30 misses at n = 30 (|Δ| ∈ {2, 6}, level-1 type word `bb`), all closed by T_8.
- {(a, b) : gcd(a, b) ∈ 2^ℕ} meets b = a/2 in {(2^{k+1}, 2^k)}: not semilinear, so no CF coprimality-style count test.
- Counterexamples to Cor W2 as published by the agent: see §5.

## 5. Corrections made this round

1. **Cor W2 was false as stated** (found by the coordinator's independent check, `scripts/coord_w2_check.py`). It claimed a transplant
   window outside (n/6, 2n/3) can never produce a power. Counterexamples sit exactly on the upper endpoint: at n = 12,
   w₁ = 101000001000, w₂ = 100010000010, I = [0, 8) gives (1000)³ (4 such pairs); at n = 18, I = [0, 12) gives (100000)³ (16 such pairs).
   The correct band, from Theorem W's own inequality with q ≥ 3, is **(n/6, 5n/6)**, which has 0 violations. Theorem W and Cor W1 stand.
2. **"Arches must cross"** (`R2/r10_2q.md` §3, `R2/r11_eq2q.md` §4) is false in general.
3. **The gcd heuristic for balanced words** is weakened: B = {#a = #b} has gcd E ≥ 2 at every length 2p^k, so "balanced" alone does not
   secure coprime interaction at every length.
4. **One result was reported as new but is already known:** "a CF L ⊆ Q meeting every primitive conjugacy class ⟺ Q is CF" is prompt §4.4,
   proved in `OC/campaign/round1/E_constructive.md` Lemma 0. Its corollary for rotation-closed L is the genuine refinement.
5. **Filing:** the `core` agent overwrote `reports/slice.md`; the slice report was recovered from the task transcript and both are intact.

### Round 7 corrections
6. **My own overstatement** about operator U and the earlier audit's caveats — see §1(a); corrected in the registry, the index and the PR.
7. **`reports/core.md` §4's diagnosis was wrong** (`reports/r7_nested.md`): the coverage deficit does **not** saturate in finite-state
   power. Adding counting mod M takes it from 10,947 to 7,364 uncovered at (#a, n) = (6, 20). The true floor is **10.6 %**, flat in n, and
   it falls to 0.47 % at #a = 10 — so it is a q = 3 phenomenon, not a general barrier. `core.md` §2's least-trusted assumption, by
   contrast, is **vindicated**: the nested shape realises the wrong pairing and no mixture helps.
8. **The tower definition must bound ⋃_C** (`reports/r7_auditU.md`): unbounded, it degenerates into an equal-length comparison of two
   excursions whose CF status is unestablished. The code already fixes C = 8.
9. **Data error in `reports/balanced.md` §4:** the 𝒰 column is mixed; 𝒰 misses **140** at n = 30, not 162. No U claim is affected.
10. **Two plausible strengthenings of the window lemma are FALSE** (`reports/r7_window.md`): the two-window version fails on x = 0ⁿ versus
    y = (0^{n/2−1}1)², which differ in 2 positions; the unequal-length version fails on (a^k b)² → (a^{k+1}b)².

### Round 8 corrections

- **The round 7 gloss on the (D_k) target was backwards, and it was the coordinator's error.** See §7. Proving the target
  establishes nothing about DENSE-SOUND; it was refuting it that would have, and Theorem DK shows no refutation exists.
- **`r7_unifac` §2.2's inequality overreaches for the count D_k**, though it is correct for the predicate UF_k: UF_k survives
  the pumping that kills D_k > n/2. Class (ii) is therefore **not** closed; the residual target is *no CF rotation-dense
  L ⊆ UF_k*.
- **"23–26 % of position tuples are safe at every n"** (`r8_bar4`): the coordinator measures a lower and decreasing fraction
  (18.0 %, 14.3 %, 12.6 % at n = 8, 10, 12) on a larger tuple set. Nothing depends on it — one safe tuple already refutes the
  mechanism — but it is not a constant.
- **BIG's density is ≈ 0.67, not 0.63** by the coordinator's Monte Carlo at n = 1500. The constant is unsettled; only
  "bounded away from 0" is used.
- **A cut rule that is not shift-invariant breaks (F2)** and will falsely report ULP as unsound. See §6.

### Round 9 corrections

- **"Pumping preserves UF_k, so Theorem DK's mechanism cannot transfer"** — the coordinator wrote this into the round 9
  brief and it is **false**. F_i = 0^i 1 0^{i+1} 1 is a Bar-Hillel family of primitive words leaving UF_k permanently.
  Cor UF-B is a *majority* principle; its hypothesis w ∈ AD_k is what F_i violates.
- **"The cycle-lemma forward rule is the correct cut rule"** — also the coordinator's, also wrong. The forward rule and the
  backward first-passage rule are *different cut sets*, exact mirror images for Δ ≠ 0, and **both** are shift-invariant,
  satisfy (F2) and are sound.
- **`r8_bar4` §5, "any CL5 proof must constrain L(G) outside the recombination closure of T"** — **withdrawn**. Lemma R\*
  makes the closure equal to L(G_τ) after trimming, so there is no outside.
- **`r8_density` §4's "it suffices" reduction** ({yv : y ∈ P, v ∈ P*, |y| > |v|}) — **refuted** by Theorem N1.

## 6. What the next round should not do

- Do not pursue row-2q, the fold-to-all-grammars bridge, or "a CF subset of Q meeting every class" as if they were sub-lemmas: each is
  equivalent to or stronger than the full problem.
- Do not revisit one-scale or h = 1 two-scale KK obstructions, reflection-count certificates for CL5, or ET beyond extremal runs.
- Testing a construction only to larger lengths is not progress; the miss pattern has now repeated across four campaigns.
- Do not re-derive the fan-shape bookkeeping on row_{2q} by hand: the row is letter-bounded, Ginsburg–Spanier applies, and the
  incompatibility was already computed exhaustively in `OC/campaign/round1/E_constructive.md` §3 (`reports/r7_nested.md` §5).
- Do not look for a non-CF witness for the mixed tower inside bounded (a*b)^K slices: `reports/r7_utower.md` §3 rules them out.

### Added by round 8

- **Do not treat "no exponentially ambiguous CFG generates Q" as a step.** By Cor E1 (`reports/r8_amb.md`) it is *equivalent*
  to "Q is not CF": duplicating a nonterminal makes any grammar for Q exponentially ambiguous. Wich's dichotomy therefore
  does not split the problem, and step 3 is not half of step 4.
- **Do not build another operator with a finite type partition.** Theorem B (`reports/r8_tower.md`) and Theorem D
  (`reports/r8_density.md`) close that family from the coverage and density sides respectively.
- **Do not reimplement a canonical decomposition with a cut rule that is not shift-invariant.** It breaks (F2), on which
  every soundness proof in the family rests. The cycle-lemma rule (t is a cut iff S_s > S_t for all s ∈ (t, t+n]) is correct;
  "cut at the last global minimum" is not, when the letter counts differ.

### Added by round 9

- **Do not look for a covering certificate that reads the piece sequence through a non-injective map.** Theorem U1: it
  misses [f f′] for every colliding pair. A covering union forces injectivity, and then the certificate is Q itself.
- **Do not try to prove CL5 by a monotone, CF-preserving transformation.** Theorem MON: such a proof would already prove
  the conjecture, since L = Q is an instance of the sandwich. This kills the bounded-language/Ginsburg route outright.
- **Do not search for interleaving generator grids in ≥ 4-block slices of BIG.** {|Δ| = 1} ⊆ BIG makes them free; 76,010
  were found and they prove nothing.

## 7. The (D_k) target: proved in round 8, and the round 7 gloss corrected

Round 7 offered this as the one target weaker than the full conjecture:

> **(D_k target).** There is no context-free rotation-dense L with D_k(w) > n/2 for all w ∈ L.

**It is now proved** — in a stronger form, by Theorem DK (`reports/r8_dk.md`): for k = o(n) there is no *infinite* CF L with
D_k(w) > |w|/2 throughout. Rotation-density and ambiguity are both irrelevant; three lines of Bar-Hillel suffice, because a
pumped word's k-windows become periodic and D_k(z_i) stays bounded by |z| + 2k − 2 while the length grows.

**Two corrections go with it, and the first was mine, not round 7's.**

1. §7 as written said "proving it would establish DENSE-SOUND". That is backwards. `reports/r7_unifac.md` §2.4 has the
   implication the right way round: CF-UF ⇒ DENSE-SOUND, so ¬DENSE-SOUND ⇒ (D_k target). The target is *implied by*
   ¬DENSE-SOUND, so proving it yields nothing about DENSE-SOUND; it was *refuting* it that would have, and Theorem DK shows
   no refutation exists. The description of it as "the best-value target on the board" rested on that mis-gloss.
2. What Theorem DK genuinely gives is the closure of a **construction** route: Lemma CF-UF is false, so no CF rotation-dense
   L with D_k > n/2 can be built, and `r7_unifac` §2.4's recommendation to attack class (ii) "on the positive side only" is
   spent. Class (ii) itself is **not** closed: the predicate UF_k survives the pumping that kills the count, so the residual
   target is *no CF rotation-dense L ⊆ UF_k*, with UF_k a predicate rather than a count.

**There is now no target on the board weaker than the conjecture itself.** That is the honest position after round 8.

## 8. Where a round 10 should start

Round 9 closed the affirmative side and withdrew one of round 8's conclusions. What is actually left:

**1. The one new tool: Ginsburg on the fixed rotation.** Rotation-closure had been shielding these languages from every
bounded-slice argument — Cor S1′ shows BIG ∩ a\*b\*a\* is CF, while Theorem N1 shows the *unrotated* L_big is not. Fixing
the rotation removes the shield. This has not been tried anywhere else in the repository, and the natural next targets are
ULP, UMR_cyc and the fold languages.

**2. BIG's CF status, now worth less but still open.** Theorem U1 means a positive answer cannot refute the conjecture; it
would give a positive-density CF subset of Q, open since round 4–5. The prescribed route is dead (N1) and bounded slices
are vacuous (NI, Lemma D), so a new idea is required.

**3. The UF target, reopened.** UF_k ⊊ Q and pumping destroys UF_k, so Theorem-DK-style mechanisms apply after all. The
question is whether some CF rotation-dense L ⊆ UF_k exists.

**4. On CL5, the requirements are now sharp.** Any proof must be **non-monotone in L** (Theorem MON) and must defeat a
k-way nonterminal pigeonhole (Lemma R\*), not the position-tuple version. No mechanism meeting both is known.

**Do not** spend a round on: operator or tower certificates of any kind (Theorems B, D, U1); the counting attack on Bar4 in
either form; bounded slices of BIG; monotone transductions of a T-sandwich; unique-factor *counts*; R6; or C_exp plus
recombination.
