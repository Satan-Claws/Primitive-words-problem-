# round 7 — agent `r7_pump`: the Gap Lemma (length-changing surgery on T)

**The Gap Lemma (CL5) is not proved and not refuted.** What is new: a rigidity theorem for
*length-changing* pumping (Theorem X), the length-changing analogue of Cor W2 (Cor X1), and an explicit
square-producing pump available at a positive-density set of T-words (Prop S). Together these show the
arithmetic obstruction that governs the length-preserving case **disappears** once the length moves, and
isolate the remaining gap as a purely derivational one.

Notation as in `cl5prove.md`: T = {1y0y}, w ∈ T ∩ Σⁿ, h = n/2, so w₀ = 1, w_h = 0 and w_j = w_{j+h} for
1 ≤ j < h. A decomposition w = αβγδε is recorded by A₁ = |α|, T₁ = |αβ|, A₂ = |αβγ|, T₂ = |αβγδ|;
b = |β|, e = |δ|, and for i ≠ 1 put Δ₁ = (i−1)b, Δ₂ = (i−1)e, W = αβ^iγδ^iε, N = |W| = n + Δ₁ + Δ₂.
"span" = T₂ − A₁ = |βγδ|.

Scripts: `scripts/r7_pump_scan_all.c`, `r7_pump_scan_span.c`, `r7_pump_propS_linear.c`,
`r7_pump_verifyX.py`.

---

## 1. Theorem X — rigidity of length-changing pumping [written proof; exhaustive n ≤ 14]

Define the *displacement* s(j) = 0 (j < T₁), Δ₁ (T₁ ≤ j < T₂), Δ₁+Δ₂ (j ≥ T₂); it is the shift sending a
position of w to its image in W (for i = 0 the positions inside β and δ are *deleted*; call the others
*surviving*). For surviving j ∈ [0,h) with j+h surviving put

  **D(j) = h + s(j+h) − s(j) ∈ {h, h+Δ₁, h+Δ₂, h+Δ₁+Δ₂ = N − h}.**

**Theorem X.** Let W = v^q with v primitive, q ≥ 2, P = |v| = N/q. Then D is constant on each maximal run
of surviving positions, there are at most **3** such runs when i ≥ 2 (at most 5 when i = 0), and:

  (a) if 0 and h both survive, then **P ∤ D(0)**, and the run containing 0 has length ≤ P;
  (b) every run of length ≥ P satisfies **P | D**.

*Proof.* W = v^q gives W_x = v̂(x mod P). For surviving j, w_j = W_{j+s(j)}, so the copy relation
w_j = w_{j+h} (1 ≤ j < h) reads v̂(x) = v̂(x + D(j)) with x = j + s(j). On a run I the map j ↦ j+s(j) is a
translation, so if |I| ≥ P the residues x cover all of Z_P and v̂(x) = v̂(x + D mod P) holds identically;
if D ≢ 0 (mod P) the cyclic word v̂ then has period gcd(D,P) < P, i.e. v is not primitive — contradiction.
That is (b). For (a): σ(0) = 0 and σ(h) = h + s(h) = D(0), while w₀ = 1 ≠ 0 = w_h, so
v̂(0) ≠ v̂(D(0) mod P), forcing P ∤ D(0); and if the run containing 0 had length ≥ P+1 then (b) applied to
j = 1,…,P would give v̂(x) = v̂(x+D(0)) for all x, contradicting that inequality. The run count: the
breakpoints of D in (0,h) come from s(j) at T₁, T₂ and from s(j+h) at T₁−h, T₂−h; for each of T₁, T₂ at
most one of the two lies in (0,h), so at most two breakpoints. ∎

**Verified exhaustively** (`r7_pump_verifyX.py`): all w ∈ T ∩ Σⁿ, all (A₁,T₁,A₂,T₂), i ∈ {0,2,3}, n ≤ 14
— 24 352 power-producing pumps, 0 violations of (a), (b) or the run count.

## 2. Corollary X1 — the band, the length-changing analogue of Cor W2 [written proof]

Fix span ≤ s and i ≥ 2 (so nothing is deleted). Because P | N, (a) says P ∤ h ⟺ P ∤ (N−h).

- **(I)/(III) βγδ inside one half** (T₂ ≤ h, or T₁ > h). Then the outer run has D = h or N−h, so by (a)
  it is shorter than P; the inner run is ≤ s; the run at 0 is ≤ P. Hence h < 2P + s, i.e.
  **P > (h − s)/2** and **q = N/P < 2N/(h − s)**. For i = 2 and s = o(n) this forces q ≤ 4, and the
  endpoints are pinned: T₁ ≤ P and h − T₂ < P, so with q = 3 (P ≈ n/3)
  **|αβ| ∈ (n/6 − s, n/3]** — the exact analogue of Cor W2's band, now for the *pumped* word.
- **(II) β and δ straddle the midpoint** (T₁ ≤ h < T₂) — this is the only shape a *linear* grammar can
  deliver, since there |αβ| and |δε| are both ≤ p. Then the middle run, of length ≥ h − span, has D = h,
  so **P | h or P > h − span**; and P ∤ h + Δ₁.

So bounded-span pumping is severely constrained, exactly as in the length-preserving case — but the
constraint is *not* an obstruction (§3), and it is not an obstruction at all for unbounded span:
`r7_pump_scan_all.c` gives **min span = 1** at every n ≤ 16 (e.g. w = 10^{n−1}, β = "1", i = 0 → 0^{n−1}),
so no lower bound on |β| + |δ| or on the span can be proved. The route does not die here.

## 3. Prop S — an explicit square pump at density 1/4 of T [written proof; exhaustive n ≤ 24]

**Prop S.** Let y start with 1 and end with 0 and put w = 1y0y ∈ T ∩ Σⁿ. Take
α = 1y0, β = w_{h+1} = "1", γ = w[h+2, n−1), δ = w_{n−1} = "0", ε = ε. Then αβγδε = w and

  **αβ²γδ²ε = (1y0)²** — a *square*.

*Proof.* Write y = 1 μ 0. Then 1y0 = 1·1μ0·0 = β·β·μ·δ·δ read as the block list, so
α β² γ δ² ε = (1y0)·(1 1 μ 0 0) = (1y0)(1y0). ∎  (Checked for every such y, n ≤ 24:
`r7_pump_propS_linear.c` part A, 0 failures.)

**Why this matters.** Prop D says the nearest non-primitive words to T are at Hamming distance 2 and are
cubes, because R1 (both letter counts odd) kills the distance-1 square (1y)². Prop S shows that **R1 is an
artefact of length preservation**: a single pumping step of a T-word reaches a square, and the two inserted
letters are one bit each. The q = 2 case, forbidden throughout Prop D / Theorem W, is in fact the dominant
one: in the bounded-span scan (`r7_pump_scan_span.c`, span ≤ 4, n = 20) 432 of 571 power-pumps have q = 2,
and *every* non-degenerate case-(I)/(III) hit has q = 2. **Targeting cubes is the wrong target for
length-changing surgery; the target is the square (1y0)².**

## 4. The remaining gap, stated exactly

With Prop S, CL5 reduces to a statement with no arithmetic content left:

> **(F)** For every CFG G with T ⊆ L(G) there are y ∈ 1Σ*0 and a repeated nonterminal
> A ⇒* βAδ, A ⇒* γ in a parse of w = 1y0y with β = w_{h+1} and δ = w_{n−1}
> (or any other decomposition whose pumped image is a proper power).

The span of Prop S's decomposition is h − 2 ≈ n/2, so it is *not* a Bar-Hillel-short pump; this is not an
obstacle, since every parse tree of a word of length n over N nonterminals has a repeated label on its
heavy path with span ≥ n·2^{−(N+1)}, so linear-span pumps always exist. The obstacle is **position**:
Prop S needs β and δ pinned at two prescribed places Ω(n) apart, and Ogden's lemma pins only *one* — its
two clauses are "βδ meets the marks" (one position) and "βγδ carries ≤ p marks" (a span bound). Bader–Moura's
excluded positions can forbid regions for βδ but still cannot separate β from δ. This is exactly barrier
**Bar4** of `R4/REGISTRY.md` (there stated for F_ins/CL1); the present work shows the CL5 instance of the
Gap Lemma has the *same* single obstruction, with everything arithmetic now removed.

A consistency check on how hard (F) is: in the linear regime (|αβ|, |δε| ≤ 3) the fraction of T-words
possessing *any* power-producing pump falls from 13/32 (n = 12) to 49/2048 (n = 24)
(`r7_pump_propS_linear.c` part B) — so for linear grammars one cannot hope to pick w and have every
admissible decomposition work; a linear-grammar proof would need the Theorem X case (II) dichotomy
(P | h or P > h − span) plus a choice of n with prescribed divisibility.

## 5. Status labels

- Theorem X, Cor X1, Prop S: **[written proof]**, exhaustively checked (n ≤ 14, n ≤ 24 resp.).
- "min span = 1, so no span/|βδ| lower bound exists": **[computational]**, n ≤ 16, exhaustive.
- "q = 2 is the dominant and the right target": **[computational]** for the frequency,
  **[written proof]** for availability (Prop S).
- (F) and hence CL5: **open**. The step I trust least is the claim in §4 that Ogden/Bader–Moura cannot
  separate β from δ — it is an **[assessment]** inherited from Bar4, not a theorem.
