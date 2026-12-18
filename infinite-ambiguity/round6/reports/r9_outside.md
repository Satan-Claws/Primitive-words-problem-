# round 9 — agent `outside`: the forced slack of a CF superset of `T`, and a barrier on how it can be used

**Outcome.** The forced slack is now quantified exactly (Lemma E, Theorem SLACK): for a fixed Bar–Hillel
constant `p`, all but `poly(n)·2^{O(p)}` of the `2^{n/2−1}` words of `T ∩ Σⁿ` are pushed **out** of `T` by
every pumping decomposition a grammar could use, so `L(G) \ T` has `2^{n/2 − O(log n)}` words in every
window of `p` consecutive lengths, and all of them are `p`-local inflations of `T`-words. That answers
part 1 of the task. Part 2 does **not** follow from it, and part 3 is answered with an exact formula.

The second result is a **barrier that was not on the board** and that kills the first mechanism I tried
(bounded languages / Ginsburg stratification, in fact every rational transduction):

> **Theorem MON.** The hypothesis `T ⊆ L` is *vacuous* for any argument that factors through a monotone,
> CF-preserving operation. So r8_bar4 §5's "a proof of CL5 must constrain `L(G)` outside the recombination
> closure of `T`" must be strengthened: the constraint must also be **non-monotone in `L`**.

Scripts: `scripts/r9_outside_slack.py`, `scripts/r9_outside_super.py`, `scripts/r9_outside_mu.py`,
`scripts/r9_outside_wit.py`.
Notation as in `r7_pump.md` / `r8_bar4.md`: `T = {1y0y}`, `n = 2h` even, `|T ∩ Σⁿ| = 2^{h−1}`,
`Q` = primitive words, CL5 = "no CF `L` with `T ⊆ L ⊆ Q`".

---

## 1. Theorem MON — the slack cannot be used monotonically  [written proof, trivial]

> **Theorem MON.** Let `Φ` be any operation on languages that is (a) **monotone** (`A ⊆ B ⟹ Φ(A) ⊆ Φ(B)`)
> and (b) **CF-preserving** (`A` CF `⟹ Φ(A)` CF). Suppose a proof of CL5 has the shape
> *"for every CF `L` with `T ⊆ L ⊆ Q`, the language `Φ(L)` is not context-free"*.
> Then that proof already shows `Φ(Q)` is not CF, hence `Q` is not CF, **without using `T` at all**.

*Proof.* `Q` satisfies `T ⊆ Q ⊆ Q`. If `Q` were CF then `L := Q` is an admissible instance, so the proof's
conclusion gives `Φ(Q)` not CF, contradicting (b). ∎

The hypotheses are satisfied by: intersection with a fixed regular set; homomorphism; inverse homomorphism;
**every rational transduction**; `Cyc`; and any composition of these. Consequently:

- **The bounded-language / Ginsburg route for CL5 is dead on arrival.** Concretely, take
  `R_m = (1 0^*)^m`. A word `1 0^{a_1}⋯1 0^{a_m}` is a proper power iff `a` is `(m/q)`-periodic for some
  `q | m`, `q ≥ 2`, so `Q ∩ R_m` is the slice `E_m` of `R4/reports/kk.md`; and
  `T ∩ R_m = {(c_0,…,c_{t−1}, c_t+c_0+1, c_1,…,c_t)}`, `m = 2t+1`, which is a two-fold copy set and is not CF
  for `m ≥ 7` [standard; the canonical period set has the crossing pairs `(1,t+1)` and `(2,t+2)`]. The sandwich
  `T ∩ R_m ⊆ L ∩ R_m ⊆ Q ∩ R_m` is therefore **wide**, and by Theorem MON a contradiction from it requires
  `Q ∩ R_m` itself to be non-CF — i.e. a Kászonyi–Katsura counterexample. `Q ∩ R_m` is CF for every `m` with
  `ω(m) ≤ 3` (`infiniteambiguityprompt.md` §literature; `kk.md`), so every odd `m ≤ 1154` is already excluded.
  This is **strictly harder** than the main conjecture, not easier.
- Same verdict for "`L` restricted to `ODD`", "`L` under the `0 ↦ ab, 1 ↦ aab` coding of `cl1.md` P3",
  and for any slice-plus-Parikh argument.

**What survives.** Mechanisms that are non-monotone in `L`, i.e. that use *individual derivations* of
`T`-words (pumping, Ogden, Lemma R recombination — all closed by `r8_bar4`), or that use `L ⊆ Q` and `T ⊆ L`
in a genuinely entangled way. Theorem MON + Lemma R together fence the remaining space from both sides.

## 2. Lemma E — escaping back into `T` forces a short period  [written proof]

Fix `w = 1y0y ∈ T`, `n = 2h`, and a decomposition `w = αβγδε` with `b = |β|`, `g = |γ|`, `e = |δ|`,
`b+g+e ≤ p`, `b+e ≥ 1`. Put `U = |αβ|`, `V = |αβγδ| + b + e` (so `V − U = b+g+2e ≤ 2p`), and
`z = αβ²γδ²ε`.

> **Lemma E.** If `z ∈ T` then `b + e = 2s` is **even**, `1 ≤ s ≤ p/2`, and `w` has period `s` on the whole
> of `[1, n)` except the ≤ `2p` positions coming from `[U, V)`. Explicitly `w_r = w_{r+s}` for every
> `r ∈ (h, n−s)` with `r − h ∉ [U, V)` and for every `r ∈ (h−s, n)` arising from `t ≥ V`.

*Proof.* `|z| = n + b + e`, and `T` has only even lengths, so `b+e = 2s`. Put `h' = h+s`. The index map is
`z_t = w_t` for `t < U`; `z_t = w_{t−b}` for `U+b ≤ t < V−e`; `z_t = w_{t−2s}` for `t ≥ V`.
(i) For `t ∈ [1, U)` with `t + h' ≥ V` — the range is `[max(1, V−h−s), U)` — we get
`w_t = z_t = z_{t+h'} = w_{t+h'−2s} = w_{t+h−s}`. Since `t ∈ [1,h)`, membership `w ∈ T` gives `w_t = w_{t+h}`,
so `w_{t+h−s} = w_{t+h}`: period `s` at `t+h`.
(ii) For `t ∈ [V, h')` we get `w_{t−2s} = z_t = z_{t+h'} = w_{t+h−s}`, and `w_{t−2s} = w_{t−2s+h}`, so again
`w_{t−2s+h} = w_{t−s+h}`: period `s`.
The two ranges together omit only `t ∈ [U, V)`, of length ≤ `2p`. ∎

**Corollary E1 (counting the escapes).** The number of `w ∈ T ∩ Σⁿ` admitting *any* decomposition with
`b+g+e ≤ p` whose pump `αβ²γδ²ε` lies in `T` is at most `n·p³ · (p/2) · 2^{p/2} · n · 2^{2p} = poly(n)·2^{O(p)}`
(choose the decomposition, the period `s`, the periodic pattern, the window position and its ≤ `2p` letters).

**[computational] confirmation** (`r9_outside_slack.py`, exhaustive over `T ∩ Σⁿ` and over **all**
decompositions with `|βγδ| ≤ p`; "safe" = some decomposition keeps both `i = 0` and `i = 2` inside `T`):

| p \ n | 12 | 14 | 16 | 18 | 20 | 22 | 24 | 26 | 28 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 14 | 22 | 18 | 28 | 22 | 34 | 26 | 40 | 30 |
| 6 | 32 | 64 | 86 | 94 | 122 | 133 | 125 | — | — |
| 8 | 32 | 64 | 128 | 256 | 402 | 507 | — | — | — |
| `2^{h−1}` | 32 | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |

The safe count is `Θ_p(n)` at `p = 4`, i.e. **polynomial**, against `2^{h−1}`. The `p = 8` row is still at
`100 %` for `n ≤ 18` only because `p ≥ h` there (the Prop S window has span `h`); the asymptotic regime is
`n ≫ p`. Every safe word listed has exactly the predicted shape: at `n = 22, p = 4` the 34 safe words are
`y ∈ 0^*1^*0^*` (period 1) or `y` 2-periodic off a short window, e.g. `y = (10)^4 11`.

> **Theorem SLACK.** Let `G` be a CFG with `T ⊆ L(G)` and Bar–Hillel constant `p`. For every large even `n`,
> `L(G)` contains at least `(2^{h−1} − poly(n)2^{O(p)})/(n²p²) = 2^{n/2 − O(log n)}` words of length in
> `(n, n+p]` that are **not** in `T`; each is obtained from a word of `T` by duplicating two blocks of total
> length ≤ `p` inside a window of length ≤ `p`. (Divide by `n²p²`, the number of preimages of a pumped word.)

So the forced slack is **exponentially large, of the same order `2^{n/2}` as `T` itself**, and lies inside the
"`p`-local inflation" `T^{+p}` of `T`.

## 3. Why this does not give CL5 (part 2 of the task), stated as the exact obstruction

The natural follow-through fails, and for a reason that is independent of the grammar:

1. *Counting.* `|T^{+p} ∩ Σ^{n+2s}| ≍ 2^{(n+2s)/2 − s} · n²p²`, and its non-primitive part is a
   `2^{−Ω(n)}` fraction (Prop D: the nearest proper powers are at Hamming distance `q_min − 1`). So the
   `2^{n/2−O(log n)}` forced slack words fit comfortably inside `T^{+p} ∩ Q`: no pigeonhole.
2. *Shape.* The question "must some word of `T^{+p} \ T` be non-primitive?" is exactly `r8_bar4` §4's
   `pp-sites` count, which is **0** for the grammar `PFX2` at every `n ≤ 16`. Local 2-insertions into `T`
   need not be powers.
3. *Theorem MON.* Any attempt to convert "the slack is big and has shape `T^{+p}`" into a contradiction by
   intersecting with a regular set, or by any transduction, is vacuous.

So the honest statement is: **the slack is forced, it is exponentially large, its shape is pinned to within
`p` letters, and none of that is enough.** Part 2 of the task is not resolved and I make no claim on it.

## 4. Minimal overshoot of explicit CF supersets of `T`  [written proof + computational]

For **fixed finite** `S, R ⊆ ℕ₊` put
`L(S,R) = {w ∈ Σ^{2h} : w_0 = 1, w_h = 0, w_i = w_{i+h} (i ∈ S, i < h), w_{h−r} = w_{2h−r} (r ∈ R, r ≤ h−1)}`.

> **Prop CF.** `L(S,R)` is context-free (one-counter), and `T ⊆ L(S,R)`.
> *Proof.* The pinned positions sit at **constant** offsets from the left end, from the midpoint and from the
> right end. Take the finite union over the `2^{|S|+|R|}` letter assignments; each piece is
> `A₁ x₁ A₂ x₂ ⋯ C 0 B₁ x₁ B₂ x₂ ⋯ C′` with all blocks of constant length except the two free blocks
> `C, C′`, constrained only by `|C| = |C′|`. One counter. ∎

Write `L_j = L({1,…,j}, ∅)` and `μ` for the length of the shortest non-primitive word.

> **Theorem OV.** `μ(L_j) = 6(j+1)`, and the shortest non-primitive words of `L_j` are **exactly the `2^j`
> cubes `x³` with `x ∈ T ∩ Σ^{2j+2}`**. Also `μ(L({1..j},{1..k})) = 6(max(j,k)+1)` — **matching a suffix buys
> nothing**, because those same cubes satisfy the suffix constraints too.

Upper bound [written proof, every `j`]: let `x = 1α0α ∈ T`, `|α| = j`, `d = |x| = 2j+2`, and `w = x³`, so
`n = 6j+6`, `h = 3j+3 ≡ j+1 (mod d)`. Then `w_0 = x_0 = 1`; `w_h = x_{j+1} = 0`; and for `1 ≤ i ≤ j`,
`w_i = x_i` and `w_{i+h} = x_{i+j+1}`, which are equal precisely because `x ∈ T`. Hence `w ∈ L_j \ Q`.
It leaves `L_{j+1}` because `i = j+1` gives `x_{j+1} = 0 ≠ 1 = x_{2j+2 mod d} = x_0`. The same computation with
`i = j+1−r` gives `w_{h−r} = w_{2h−r}` for `1 ≤ r ≤ j`, which is the suffix statement.
Exactness, the lower bound and the suffix table: **[computational]**, exhaustive over all non-primitive words
of every length `≤ 6(j+1)` for `j ≤ 8` (`r9_outside_mu.py`, `r9_outside_super.py`).

Two things are worth recording.

- The witnesses are **exactly the Prop D cubes** `(1α0α)³`, `|α| = n/6 − 1 = j`. The cheapest way for a CF
  superset of `T` to fail is the one `cl5prove.md` already identified as nearest to `T`, and the failure has a
  one-line description: *a grammar that copies only `j` letters across the midpoint cannot distinguish a
  `T`-word from the cube of a `T`-word of length `2j+2`.*
- The overshoot is **linear in the copy depth**: a CF superset that copies `j` letters across the midpoint
  survives to length `6j+5` and no further. Since `T ⊆ L` needs copy depth `h−1 → ∞`, "the minimal overshoot
  of a CF superset of `T`" in this family is `6·(depth)+6`, and the whole content of CL5 is that no CF
  grammar achieves unbounded depth without paying it. This is a clean restatement, not a proof: `L(S,R)` is
  only the *prefix/suffix-anchored* family, and a general CFG's constraints need not be of this form.

## 5. Status labels

- **Theorem MON** and its corollaries (bounded/Ginsburg route, rational transductions): **[written proof]**,
  trivial. The identification `Q ∩ (10^*)^m = E_m` and "`E_m` CF for `ω(m) ≤ 3`" is **[literature]** (`kk.md`,
  prompt §literature); "`T ∩ (10^*)^m` not CF for odd `m ≥ 7`" is **[standard]** and is not used in the proof.
- **Lemma E**: **[written proof]**. **Corollary E1** and **Theorem SLACK**: **[written proof]**, with the
  table **[computational]**, exhaustive in `T ∩ Σⁿ` and in all decompositions for `n ≤ 28, p ≤ 8`.
- **Prop CF** and the upper bound of **Theorem OV**: **[written proof]**. `μ(L_j) = 6(j+1)` exactly and the
  suffix statement: **[computational]**, exhaustive for `j ≤ 8`.
- §3 (why this does not give CL5): **[assessment]**.

**Step I trust least.** Not Theorem MON (one line) and not Lemma E, but the *scope* claim attached to
Theorem MON in §1: that "monotone and CF-preserving" really covers the mechanisms people would try. It does
not cover arguments that pick a particular grammar for `L` and reason about *its* derivations (those are not
functions of the language `L` at all), which is exactly where Lemma R lives — and it does not cover an
argument that applies a transduction to `L` and then uses `T ⊆ L` a second time, non-monotonically, on the
image. I have not shown that such a two-step argument collapses. Second least trusted: the lower bound
`μ(L_j) ≥ 6(j+1)` is only verified to `j = 8`; I have a proof that any witness has odd exponent `q ≥ 3` and
root `x = 1 x' 0 x''` with `|x|` even, giving only `μ ≥ 3j+6`.
