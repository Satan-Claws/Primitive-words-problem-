# round 9 — agent `r9_residue`: cross-length grafting, and the real defect in round 8's Lemma R

**Outcome.** The surviving variant survives, but not for the reason it was posed. Chasing a *residue
class* for the site positions is unnecessary: **Lemma R never needed the positions to agree at all —
only the nonterminal.** With that hypothesis dropped, the "safe tuple" obstruction of `r8_bar4.md` §2
evaporates, and `PFX2` — round 8's showcase grammar, on which "the whole mechanism is silent" — is
broken at `n = 12` by a three-source graft producing `(100000)³`. The accompanying negative: on the
whole `PFX_j` family the *cross-length* enlargement buys nothing beyond the position-free same-length
closure; and after a trivial trim the closure is **all** of `L(G)`, so round 8's transferable claim
("any CL5 proof must constrain `L(G)` *outside* the recombination closure of `T`") is **false as
stated** — after trimming there is no outside. The genuine residual obstruction is different and is
isolated below as Prop A.

Scripts: `scripts/r9_residue_cross.py`, `scripts/r9_residue_pern.py`, `scripts/r9_residue_witness.py`,
`scripts/r9_residue_mono.py`, `scripts/r9_residue_shortnp.py` (all import the grammars and CYK of `scripts/r8_bar4_grammars.py`; nothing
rebuilt). Notation of `r8_bar4.md`: `T = {1y0y : y ∈ Σ*}`, `n` even, `h = n/2`, `|T ∩ Σⁿ| = 2^{h−1}`.
CL5 = every CFL containing `T` contains a non-primitive word.

---

## 0. `T ⊆ Q` [written proof]

Needed before anything else, since all sources are `T`-words.

Let `w = 1y0y`, `n = 2h`, `h = |y|+1`. Then `w[0] = 1`, `w[h] = 0`, and `w[i] = w[i+h]` for `1 ≤ i ≤ h−1`.
Suppose `w = v^e`, `e ≥ 2`, `p = |v| = n/e`, so `w` has period `p` and `p | n`.

* `e` even ⇒ `p | h` ⇒ `w[h] = w[0]`, contradiction.
* `e` odd, `e ≥ 3` ⇒ `p` even (since `pe = 2h` and `e` is odd) and `h = pe/2 ≡ p/2 (mod p)`.
  Because `h − 1 ≥ p` (indeed `p = 2h/e ≤ 2h/3 ≤ h−1` for `h ≥ 3`), the indices `i = 1,…,p` all lie in
  `[1, h−1]` and cover every residue mod `p`. Period `p` turns `w[i] = w[i+h]` into
  `w[r] = w[r + p/2 mod p]` for **every** residue `r`, in particular `r = 0`:
  `w[0] = w[p/2] = w[h] = 0`, contradicting `w[0] = 1`.
* `h ≤ 2`: `w ∈ {10, 1000, 1101}`, all primitive by inspection.  ∎

No Fine–Wilf is used (one period suffices). Brute force agrees: all `2^{14}−1` words `1y0y`, `|y| ≤ 13`,
are primitive (`r9_residue_mono.py`, part (a)). **Primitivity is a conjugacy invariant**, so "conjugacy
across boundaries" cannot turn a primitive graft into a power or vice versa; every primitivity verdict
below is computed by the exact test "`∃ p | |Z|`, `p ≤ |Z|/2`, `Z = Z[0:p]^{|Z|/p}`", which is exhaustive
over all periods, including `p` straddling any splice boundary.

## 1. Lemma R*, the cross-length graft [written proof]

`r8_bar4.md` §1 states Lemma R for a **common site** `σ = (A,a,b,c,d)`: same nonterminal *and* the same
four cut positions in every source, hence sources of the same length. Its own proof uses only three
derivation facts. Restated without the superfluous hypothesis:

> **Lemma R\*.** Let `G` be a CFG with start `S` and let `A` be a nonterminal. Suppose
> `S ⇒* α A ε`, `A ⇒* β_r A δ_r` (`r = 1..m`), `A ⇒* γ`. Then
> `Z = α · β_1⋯β_m · γ · δ_m⋯δ_1 · ε ∈ L(G)`.
>
> *Proof.* Concatenate: `S ⇒* αAε ⇒* αβ_1Aδ_1ε ⇒* ⋯ ⇒* αβ_1⋯β_mAδ_m⋯δ_1ε ⇒* αβ_1⋯β_mγδ_m⋯δ_1ε`. ∎

The three facts may be harvested from parse trees of **three different `T`-words, at three different
nodes, of three different lengths**. Define, for a fixed family `τ = (τ_w)_{w∈T}` of parse trees,

```
Ctx_A = { (w[0:i], w[j:|w|]) : (A,i,j) a node of τ_w, w ∈ T }
Core_A = { w[i:j]            : (A,i,j) a node of τ_w, w ∈ T }
Loop_A = { (w[i:i'], w[j':j]) : (A,i,j) ⊃ (A,i',j') nodes of τ_w, βδ ≠ ε }
```

Three nested closures of `T` inside `G` now appear, where round 8 saw only the first:

| closure | hypothesis | pigeonhole size |
|---|---|---|
| **(tuple)** | one site `σ = (A,a,b,c,d)`, one length | `k·C(n+4,4) ≈ kn⁴/24` classes — r8 |
| **(same-n)** | one nonterminal `A`, one length, positions free | `k` classes |
| **(cross)** | one nonterminal `A`, lengths free | `k` classes |

**The pigeonhole is `k`-way, not `kn⁴/24`-way.** Round 8's inequality (I),
`max_σ |SAFE(σ)| < 2^{h−1}·24/(kn⁴)`, is therefore indexed by the wrong object; the computed
`max_σ |SAFE(σ)| = |T ∩ Σⁿ|` does not bound the (same-n) closure, let alone the (cross) one.

## 2. What a cycle-free CFG really forces: residues on *lengths*, never on *positions*

**(a) The true statement.** `G` in CNF with `k` nonterminals. Any parse tree of a word of length `> 2^k`
has a root-to-leaf path with a repeated nonterminal inside its lowest `k+1` levels, so the resulting loop
satisfies `1 ≤ |βδ| ≤ |βγδ| ≤ 2^k`. Hence the set `D_G = { |βδ| }` of **short-loop length increments** is
a finite subset of `[1, 2^k]`, and iterating one loop moves the length inside the arithmetic progression
`|αγε| + |βδ|·ℤ_{≥0}`. **That is the only residue structure the grammar forces, and it is on lengths.**

**(b) Positions are free.** Exhaustively, for `PFX2` and every `n ∈ {10,12,14,16}`, the nodes occurring
in parse trees of `T ∩ Σⁿ` realise **every** left endpoint in `[0,n)`, **every** right endpoint in
`[1,n]`, and **every** span in `[1,n]` (`r9_residue_witness.py`). So "the position tuple's residue class
mod `p`" is not a finite pigeonhole refinement at all — every class is occupied for every `p`. The
premise of the proposed variant is false.

**(c) It does not matter.** Lemma R\* licenses cross-length grafts **unconditionally**. The residue
hypothesis was only ever a device for legalising them; it is not needed and it is not available.

## 3. Theorem C×: the closure collapses to the whole language [written proof]

> **Theorem C× (T-trim).** Let `T ⊆ L(G)`, fix one parse tree `τ_w` per `w ∈ T`, let `Π(τ)` be the set of
> productions occurring in `⋃_w τ_w`, and let `G_τ` be the grammar with productions `Π(τ)` and start `S`.
> Then (i) `T ⊆ L(G_τ) ⊆ L(G)` and `G_τ` is context-free; (ii) the closure of `T` under iterated
> grafting (Lemma R\*, allowing grafts into words already produced) is **exactly** `L(G_τ)`.

*Proof.* (i) Each `τ_w` is a `G_τ`-tree; `Π(τ) ⊆` productions of `G`. (ii) `⊆`: every graft is a
derivation tree all of whose productions lie in `Π(τ)`. `⊇`: let `t` be any `G_τ`-tree of `z ∈ L(G_τ)`;
induct on `|t|`. The root production `A → BC ∈ Π(τ)` occurs at some node `ν` of some `τ_w`; by induction
the required `B`- and `C`-derivations are obtainable as grafts, and substituting them at `ν`'s children —
a Lemma R\* substitution with `m = 0` — yields `z` inside the context of `τ_w`; the context `(ε,ε) ∈ Ctx_S`
closes it off. ∎

**Consequences.**

1. CL5 is **equivalent** to: no `T`-trimmed CFG has `L ⊆ Q`. (If `L(G) ⊆ Q` then `L(G_τ) ⊆ Q`.)
2. `r8_bar4.md` §5's transferable sentence — *"Any proof of CL5 must constrain `L(G)` outside the
   recombination closure of `T`"*, and the claim that this "rules out the whole family 'derive a
   contradiction from words of `L(G)` obtained by splicing derivations of `T`-words'" — is **false as
   stated**. After trimming there is nothing outside: splicing reaches all of `L(G_τ)`. The family of
   approaches (Ogden, Bader–Moura, interchange, Lemma R) is not ruled out; it is exactly as strong as
   CL5, no weaker.
3. `r8_bar4.md` §4.2's "`PFX2`'s non-primitive words lie **outside** the recombination closure of `T`" is
   likewise false; §4 below exhibits `(100000)³` *inside* it.

## 4. Computations

All sources are `T`-words; `Z` is the grafted word; `m` is the loop exponent (`m = 0` = pure subtree swap,
an exponent-0 graft). "same-n" = all three sources of one length, positions free. "cross" = free lengths.
Bounds: source lengths `4 ≤ n ≤ NMAX`, `|Z| ≤ ZMAX`, `m ≤ 4`; the search is exhaustive inside those bounds.

**4.1 Shortest non-primitive graft, same-n closure, per length** (`r9_residue_pern.py`, `ZMAX = 24`):

| grammar | `n=6` | `8` | `10` | `12` | `14` | `16` | first witness |
|---|---|---|---|---|---|---|---|
| `LEN`  | yes | yes | yes | yes | yes | yes | `101010 = (10)³`, `m = 0` |
| `PFX1` | — | yes | yes | yes | yes | yes | `(1000)³`, `m = 2` |
| `PFX2` | none | none | none | **yes** | yes | yes | `(100000)³`, `m = 3` |
| `PFX3` | — | none | none | none | none | **yes** | `(10000000)³`, `m = 4` |

**4.2 The `PFX2` witness, verified end to end** (`r9_residue_witness.py`; independent CYK re-check).
All three sources are `T`-words of length **12**, at three different nodes; `A = M00`:

```
context  w1 = 1·00000·0·00000 = 100000000000 ∈ T,  node (M00,3,12)  → α = "100",  ε = ""
loop     w1 again,              (M00,3,12) ⊃ (M00,4,11)            → β = "0",    δ = "0"
core     w3 = 1·00100·0·00100 = 100100000100 ∈ T,  node (M00,3,12)  → γ = "100000100"
m = 3 :  Z = α β³ γ δ³ ε = "100"+"000"+"100000100"+"000" = 100000100000100000 = (100000)³
```

`|Z| = 18 = 3·6`, `Z = v³` with `v = 100000`: **non-primitive**, exponent exactly 3 (`v` itself is
primitive, so 3 is the exact exponent). Independent CYK confirms `Z ∈ L(PFX2)`. Round 8 found **0**
power-producing sites and **0** productive same-*tuple* recombinations for `PFX2` at every `n ≤ 16`; the
three nodes used here are not a common site, which is exactly the gap.

**4.3 Does the *cross-length* enlargement add anything? On this family, no.**

| grammar | sources `n ≤` | `|Z| ≤` | same-n | cross |
|---|---|---|---|---|
| `PFX2` | 10 | 20 | none | **none** |
| `PFX2` | 16 | 20 | `(100000)³` | `(100000)³` (same `|Z|`) |
| `PFX3` | 14 | 24 | none | **none** |
| `PFX3` | 16 | 24 | `(10000000)³` | — |

The two closures have the *same* threshold in both `n` and `|Z|`. Reason, for the family (hand proof for
the witness shape, `p = 0^j`): the shortest non-primitive member of `PFX_j` is `(1 0^{2j+1})³`, length
`6j+6` (exhaustive over all proper powers of length `≤ 32`, `r9_residue_shortnp.py`). Writing it as
`α β^m γ δ^m ε` with `α = 1 0^j`, `β = δ = 0`, `γ = u·0^{j+1}·v`, `|u| = |v| = q`: `β^m` must occupy
`Z[j+1 : j+1+m]`, all zeros, and `Z[2j+2] = 1`, so `m ≤ j+1`; and `|Z| = (j+1) + 2m + (2q + j + 1)` forces
`m + q = 2j+2`, hence `q ≥ j+1`. A `T`-word supplying such a core has `t' ≥ q ≥ j+1`, i.e. length
`2(j+t')+2 ≥ 4j+4`. So the **core is the binding constraint**, and it needs the long word anyway; once
that length is available, context and loop are available there too. Observed thresholds `4j+4`:
`PFX1 → 8`, `PFX2 → 12`, `PFX3 → 16`. ✔

## 5. What the enlarged closure still cannot reach — the sharpened requirement

By Theorem C× the closure is all of `L(G_τ)`, so nothing inside the language is unreachable. The real
obstruction is one level up:

> **Prop A (no bounded witness) [written proof].** Let `L` be any CFL with `T ⊆ L`, and let `F` be any
> finite set of non-primitive words. Then `L′ = L \ F` is context-free (CFL ∩ regular) and `T ⊆ L′`
> (because `T ⊆ Q`, §0). In particular, for every `N` there is a CFL `L_N ⊇ T` containing **no**
> non-primitive word of length `≤ N`.

Hence **no CL5 proof can name a witness in advance**: the non-primitive word produced by the closure must
have length unbounded as a function of the grammar. The `PFX_j` family is the extremal illustration —
`PFX_j ⊇ T`, its shortest non-primitive word has length `6j+6`, and the shortest `T`-source needed to
graft it has length `4j+4`; both recede linearly in the grammar's size. This is consistent with (and
calls for) a pumping/Ogden-constant-driven argument, and it is **not** the kind of obstruction round 8
reported: the closure is not too small, it is merely not uniform in `G`.

Updated transferable constraint, replacing `r8_bar4.md` §5:

> A CL5 proof may work entirely inside the recombination closure of `T` (Theorem C×: for a `T`-trimmed
> grammar the closure is the whole language). What it must do instead is produce a non-primitive graft
> whose length grows with the grammar — at least `Ω(k)` for a grammar of `k` nonterminals, since `PFX_j`
> has `Θ(2^j)` nonterminals and witness length `6j+6 = Θ(log k)`; no bounded-length target exists
> (Prop A).

## 6. Status labels

* `T ⊆ Q` (§0), Lemma R\* (§1), the loop-increment bound `D_G ⊆ [1,2^k]` (§2a), Theorem C× (§3),
  Prop A (§5), and the `4j+4` core bound (§4.3): **[written proof]**.
* "Positions are unconstrained" (§2b), the tables of §4.1/§4.3, and the `PFX2` witness (§4.2):
  **[computational]**, exhaustive within the stated `(n, |Z|, m)` bounds; the §4.2 witness is itself a
  written certificate, re-verified by an independent CYK membership test.
* "Cross-length grafting is never stronger than position-free same-length grafting": **[assessment]**,
  supported only on `LEN`/`PFX_1,2,3`.

**Step I trust least.** The last one. Lemma R\* genuinely is a strictly larger algebra than the
same-length one, and I have no proof that the two closures always coincide — I found no separating
grammar, but I also tested only the `PFX_j` family, whose ingredient sets happen to be monotone in `n` on
the productive nonterminal up to the threshold (`r9_residue_mono.py` shows they are *not* monotone in
general, so the collapse has no clean proof). A grammar whose `Ctx_A` shrinks with `n` while `Core_A`
grows would separate them, and I did not search for one. Second least trusted: the direction `⊇` of
Theorem C×, which silently allows grafting into words that are not `T`-words — legitimate because a graft
comes with an explicit `G`-derivation to graft into, but it is the step where "recombination closure of
`T`" quietly becomes "`L(G_τ)`", and anyone reusing §3 should check they are happy with that reading.
