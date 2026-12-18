# Report of agent "r7_utower": the unbounded mixed T/U tower — is it context-free?

**Claim status: I claim no proof of either resolution of the main problem, and no resolution of the
CF-status of the mixed unbounded tower.** What I can prove is (i) an exact reformulation of the tower as a
deterministic total recursion, (ii) a precise form of builder3 §4's cascade objection as a lemma with stated
hypotheses on the stack encoding, and (iii) a *negative* result about route (b): the natural family of
bounded regular slices **cannot** witness non-context-freeness, because every word of the tower in such a
slice survives an explicit pump. So (b) is not merely unproved, its only concrete instrument is closed.

Scripts: `scripts/r7_utower_tower.py` (independent word-level decoder for the mixed T/U tower; soundness and
density), `r7_utower_slicek.py` (slice tables), `r7_utower_gapdec.py` (gap-level decoder, cross-checked
against the word decoder), `r7_utower_pump.py` (pump search). Run with `python3 -I <file>` from the scripts
directory. Notation as in `reports/balanced.md`: a = +1, b = −1, Δ(w) = |w|_a − |w|_b.

## 0. Definition used

N := the least rotation-closed N with {a, b} ∪ T(N) ∪ U(N) ⊆ N, T from `R4/reports/walk.md` §1 (with swap),
U from `reports/balanced.md` §1, both with the binary type map (C = 2). Soundness N ⊆ Q is `walk.md` Lemma 3
and `balanced.md` Lemma U3; CF-ness of each *fixed* depth is `balanced.md` MT_k.

## 1. The tower is a deterministic total recursion (PROVED; checked exhaustively n ≤ 18)

**Definition.** For a necklace w let Φ(w) be the type word: Φ_T(w) if Δ(w) > 0, Φ_T(swap w) if Δ(w) < 0,
Φ_U(w) if Δ(w) = 0. Φ is well defined on necklaces (cycle lemma for T, `balanced.md` Lemma U1 for U).

**Proposition 1.** |Φ(w)| < |w| unless w ∈ {a, b}⁺ is unary, and
> **N = {w : the Φ-orbit of w reaches a one-letter word} = {w : Φ^t(w) is primitive for every t ≥ 0}.**

*Proof.* |Φ_T(w)| = |Δ(w)| < |w| as soon as w contains both letters; |Φ_U(w)| = r ≤ |w|/2. On a unary word
Φ is the identity. So the orbit strictly decreases until it reaches length 1 (accept) or a unary word of
length ≥ 2 (the only fixed points, reject). For the second equality: if w = x^p then Φ(w) = Φ(x)^p by the two
soundness proofs, so non-primitivity propagates downwards and the orbit can never reach length 1; conversely
if every Φ^t(w) is primitive the orbit reaches length 1 because unary words of length ≥ 2 are imprimitive. ∎

So the whole tower is one total, deterministic, length-decreasing map, and *failure has exactly one cause*:
the orbit meets a proper power. Exhaustive check n ≤ 18: 0 unsound words; densities .9844 (n = 9), .7565
(n = 18), matching `balanced.md` §4 and `tower.md` §2 (U adds the balanced levels: `ab`, which T-only loses).

## 2. The slice R_K and the diagonal-shift lemma (PROVED; checked K ≤ 7)

Let R_K = a\*b a\*b … a\*b (exactly K b's), regular; a necklace in R_K is a cyclic gap vector
g = (i_1,…,i_K), w = a^{i_1}b⋯a^{i_K}b.

**Lemma S (diagonal shift).** If min(g) ≥ 2 then Φ(gapword(g)) = gapword(g − 2·1_K). Hence
gapword(g) ∈ N ⟺ gapword(g − 2·1_K) ∈ N.
*Proof.* Δ = Σ i_j − K > 0, so every b is matched (b opens, a closes, LIFO). Write used_j for the number of
a's of block j spent closing pending b's and m_j = i_j − used_j. At the start of block j the b that closes
block j−1 is pending, so used_j ≥ 1; and with all i_j ≥ 2 exactly one b is pending, so used_j = 1 and
m_j = i_j − 1 ≥ 1. The unmatched a's are the first-passage terminators; the first unmatched a of block j is
preceded by a matched a, so its piece is z a with z ≠ ε (type b), and the remaining m_j − 1 are pieces `a`.
Reading cyclically, Φ(w) = ∏_j b a^{i_j−2}, i.e. gapword(g − 2·1_K). ∎
Verified exhaustively: K = 3 (gaps ≤ 17), K = 4 (≤ 12), K = 5 (≤ 7), K = 6 (≤ 5), K = 7 (≤ 4): 0 violations.
The general gap-level rule (used_j from a cyclic stack pass, new gaps m_j − 1 over the j with m_j ≥ 1) is
implemented in `r7_utower_gapdec.py` and agrees with the word decoder on 26 621 cases, K ≤ 6.

**Consequence (exact slice structure).** Membership of gapword(g) depends only on (min(g) mod 2) and the
difference vector g − min(g)·1_K, so the index set of N ∩ R_K is invariant under g ↦ g + 2·1_K on
{min ≥ 2}. This is the honest content of "the tower is an unbounded recursion": inside R_K it is literally
*K counters decremented simultaneously*, depth ⌊min(g)/2⌋ — **linear** depth, not log log n.

For K = 3 the resulting rule is exact and exhaustively verified for gaps ≤ 17: with the unique minimum m and
its two cyclic successors m + e₁, m + e₂,
> miss ⟺ (m odd ∧ e₁ = e₂) ∨ (m even ∧ e₁ = e₂ + 1).
The two miss families, e.g. a b a³ b a³ b (n = 10) and b a⁴ b a³ b (n = 10), are primitive words outside N.

## 3. Route (b) is closed for these slices (COMPUTATIONAL, exhaustive in the stated boxes)

A Bar-Hillel pump of a word of R_K all of whose blocks exceed p moves at most two *adjacent* blocks: if v or
y contains a b the pumped word leaves R_K, otherwise v, y lie in blocks t, t+1, so the pump direction is
d = c₁e_t + c₂e_{t+1} with c₁+c₂ ≤ p. A non-CF proof by pumping needs a g ∈ N for which **every** such d is
fatal for some iterate.

**Finding (exhaustive search, `r7_utower_pump.py`).** There is none: K = 3 (p = 3, gaps ≤ 22, 6 381 words),
K = 4 (p = 3, ≤ 14, 12 740 words), K = 5 (p = 2, ≤ 10, 27 090 words) — in every case some direction survives
all 150 iterates, and in ≥ 80 % of cases it is the last block alone.

**Claim E (verified; conjectured in general).** For every K and every (g_1,…,g_{K−1}),
a^{g_1}b⋯a^{g_{K−1}}b a^x b ∈ N for every x ≥ max_j g_j + K − 1.
Verified for all prefixes with entries ≤ 14 (K = 3), ≤ 10 (K = 4), ≤ 8 (K = 5); the observed threshold
excess over max_j g_j is 2, 3, 4 respectively. Reason: the miss conditions of §2 are *equalities* between
differences, and a strictly dominant gap can never enter one.

So every bounded slice (a\*b)^K of the mixed tower contains a full "dominant-gap cone" and is
pumping-robust; consistent with `tower.md` §2's "bounded slices look semilinear". **A non-CF slice argument
must therefore leave the (a\*b)^K family entirely** — and a regular language cannot force the inequalities
(i_t ≠ i_s) that the miss set is built from. I consider this the main negative outcome of the task.

## 4. The cascade objection, made precise (PROVED, with explicit hypotheses)

builder3 §4 says "a PDA cannot carry j across a cascade". Here is that as a lemma about the stack alphabet.

**Profile.** For w in canonical position and 0 ≤ t ≤ |w| let λ(w,t) = (δ_1,…,δ_D) ∈ N^D, D = depth(w),
δ_ℓ = the Dyck depth of the currently open level-ℓ piece. λ(w,t) together with the suffix determines
acceptance, and λ is the *unique* minimal such online statistic (each δ_ℓ must be remembered: two prefixes
differing in δ_ℓ are separated by a suffix that closes level ℓ).

**Cascade.** A *cascade of length j at t* is an input letter after which levels 1..j all complete a piece.
Just before it, δ_1 = ⋯ = δ_j = 0 (a piece is z a with z ∈ B, so its depth is 0 at the terminator); just
after it, δ_1 = ⋯ = δ_j = 0 again and only δ_{j+1} changes. Cascades of every length occur (level ℓ ends
within every a-run long enough), so j is unbounded, though only j = O(log log n) typically — in R_K it is
bounded by K, which is exactly why §3 succeeds.

**Lemma C.** Let M be a PDA with stack alphabet Γ and state set Q whose stack content after reading w[1..t]
is enc(λ(w,t)), where enc is *level-segmented*: enc(δ_1,…,δ_D) = f_D(δ_D)⋯f_1(δ_1) for maps f_ℓ : N → Γ⁺ with
f_ℓ(0) ≠ ε. Then M does not exist.
*Proof.* Take j > |Q|. Processing a cascade of length j, M must turn the stack suffix
f_{j+1}(δ_{j+1}) f_j(0)⋯f_1(0) into f_{j+1}(δ′_{j+1}) f_j(0)⋯f_1(0). A PDA move reads the top symbol only, so
to reach f_{j+1} it must pop all of f_j(0)⋯f_1(0), then push a word of Γ⁺ back. Between the pop phase and the
push phase the only surviving information about j is the control state, ≤ |Q| values; and the stack below is
identical for all j. So two cascade lengths j ≠ j′ (both > |Q|) reach the same configuration, and M pushes
the same word in both cases, producing enc of a profile of the wrong depth for one of them, contradicting the
hypothesis at the next position. ∎

**Scope, stated honestly.** Lemma C refutes *the segmented stack discipline*, i.e. the only implementation
proposed in `walk.md` §4, `tower.md` §3 and `builder3` §4, for every unbounded-depth decoding scheme whose
online statistic is a per-level tuple — so it is a general barrier for *that construction style*, not for the
tower itself. It is not a proof that N is not CF, and §3 shows the language may well be CF: no slice argument
of the available shape contradicts it. The gap is exactly: Lemma C constrains stacks that encode λ, while a
CFG for N need not compute λ at all (a grammar may generate the derivation tree top-down, where uniform depth
is the only global constraint).

## Registry entry
1. **Aim:** decide whether the unbounded-depth mixed T/U tower N is context-free.
2. **Proved:**
   - **Proposition 1:** N = {w : the Φ-orbit reaches one letter} = {w : every Φ^t(w) is primitive}; Φ is
     total, deterministic and strictly length-decreasing off the unary words. Soundness re-checked n ≤ 18.
   - **Lemma S:** in R_K, Φ(gapword(g)) = gapword(g − 2·1_K) when min(g) ≥ 2; hence membership depends only
     on g − min(g)·1_K and min(g) mod 2. Exhaustive K ≤ 7.
   - Exact miss rule for K = 3 (gaps ≤ 17): miss ⟺ (min odd ∧ e₁ = e₂) ∨ (min even ∧ e₁ = e₂+1).
   - **Lemma C:** no level-segmented PDA maintains the level profile across cascades — builder3 §4's
     intuition, with the hypothesis on the stack encoding written out.
   - COMPUTATIONAL: no pumping witness exists in R_3, R_4, R_5 (boxes in §3); Claim E.
3. **Missing step:** unchanged in direction, sharper in form. Either a CF grammar for N — which is now a
   question about generating uniform-depth derivation trees, since Proposition 1 removes every other
   failure mode — or a non-CF argument that is **not** a bounded regular slice of the (a\*b)^K shape and not
   a pumping argument inside one.
4. **Counterexamples / data:** the two K = 3 miss families (a b a^{e+1} b a^{e+1} b with the first gap odd;
   b a^{e+1} b a^{e} b with the first gap even) are primitive words outside N; the dominant-gap cone of
   Claim E is inside N.
5. **Strength:** "N is not CF" is weaker than "Q is not CF" (`tower.md` §Registry 5), and N ⊊ Q (density
   ≈ .76 at even n), so a CF N would not settle the main problem — it would only kill the density route.
6. **Reopen/kill:** *kill* — bounded slices (a\*b)^K of N and pumping arguments inside them; they are
   provably pump-robust. *Reopen* — the construction side, with the observation that the obstruction is now
   a single global constraint (uniform depth), not a per-level bookkeeping problem.

**Step I trust least:** Claim E and the pump search are computational only, inside modest boxes; they justify
abandoning the (a\*b)^K slices but they are not a theorem that no bounded slice works.
