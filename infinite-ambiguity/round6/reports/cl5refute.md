# Round 6 — agent "cl5refute": CL5 is not refuted; the reflection-count program is now closed

**Headline.** CL5 is neither proved nor refuted. New: (i) a *proved* sound certificate `C**` that contains **all** of
T at **every** length (Lemma D + Theorem C), so the combinatorial half of a refutation along the reflection-count
route is complete; (ii) a *proved* barrier (Theorem F and Proposition NS) showing that no context-free mechanism can
implement `C**` or anything in its class. Net effect: the "coprimality test on a fold count" route named as the
refutation hope in `R4/reports/cl1.md` (CL5 §"what would reopen the route") is **dead**, and dead for a reason that is
now a theorem rather than a conjecture.

Script: `infinite-ambiguity/round6/scripts/cl5refute_counts.py` (pure stdlib, ~90 s).
Throughout: `w` is a cyclic word of even length `n = 2m`, `T = {1y0y}`, `ODD = {|w|_0, |w|_1 both odd}` (R1 of
`R4/reports/cl5neg.md`: we may assume `L ⊆ ODD`, so every non-primitive member is `v^q` with `q` odd `≥ 3`).

## 0. Notation

For an axis `c ∈ Z_n` let the reflection be `r_c(j) = c − j` and

    M_c(w) = { j ∈ Z_n : w_j ≠ w_{c−j} },    t_c(w) = |M_c(w)| / 2.

`|M_c|` is always even (`M_c` is `r_c`-invariant and no fixed point of `r_c` lies in it), and `t_c` is the number of
mismatched pairs in the fold of `w` about `c` — exactly the quantity a linear grammar produces while matching `j` with
`c − j`. With `ε_j = (−1)^{w_j}` and `A_c = Σ_j ε_j ε_{c−j}` (cyclic autocorrelation) one has `|M_c| = (n − A_c)/2`.

## 1. Lemma D (PROVED; brute-force checked, all `w`, `n ≤ 18`)

**Lemma D.** If `w = v^q` with `|v| = d`, `n = qd`, then for every `c ∈ Z_n`, `q | |M_c(w)|`; likewise `q | ρ_t(w)` for
every rotation count `ρ_t(w) = #{j : w_j ≠ w_{j+t}}`.

*Proof.* `w_j` depends only on `j mod d`, so the predicate `w_j ≠ w_{c−j}` depends only on `j mod d`. Hence `M_c` is a
union of residue classes mod `d`, each of size `q`. Same for `ρ_t`. ∎

This is the reflection analogue of R2 of `cl5neg.md` (which covered circular factor counts only) and it is what makes
*fold* counts usable: a fold count is visible to a linear grammar, a circular factor count is visible to a DFA.

**Corollary (maximal sound count test).** Inside ODD every non-primitive word is `v^q` with `q` odd `≥ 3` and `q | n`,
hence `q | m` and (as `q` is odd) `q | t_c` for every `c`. Therefore

    C*  = { w ∈ ODD : ∃ c with gcd(m, t_c(w)) a power of 2 }
    C** = { w ∈ ODD : for every odd prime p | m there is a c with p ∤ t_c(w) }   (C* ⊆ C**)

contain **no** non-primitive word. [PROVED; soundness also brute-force checked for all `w ∈ ODD`, `n ≤ 18`.]
Conversely `gcd(m, t_c) ∈ 2^N` is the weakest sound condition on the single pair `(m, t_c)` [ASSESSMENT: admitting
a value with an odd common factor `q ≥ 3` requires a `v^q ∈ ODD` realising it; the fold-parity constraint "`t/q`
odd" is the only visible obstruction]. For a gap axis (`c` odd) inside ODD one checks `t_c` is always odd, so there the condition
reads simply **`gcd(m, t_c) = 1`**.

## 2. Theorem C: `C**` contains T, at every length (PROVED)

**Theorem C.** Every `w ∈ T` lies in `C**`. (And computationally in the stronger `C*`.)

*Proof.* Work in the group ring `R_p = F_p[Z_n] = F_p[x]/(x^n − 1)`, `p` an odd prime, and put `E = Σ_j ε_j x^j`. Then
`E² = Σ_c A_c x^c`. For `w = 1y0y` we have `ε_0 = −1`, `ε_m = +1` and `ε_j = ε_{j+m}` for `j ∉ {0, m}`, so with
`F = Σ_{j<m} ε_j x^j`,

    E = (1 + x^m) F + 2x^m,
    E² = (1+x^m)² F² + 4x^m(1+x^m) F + 4x^{2m} = 2(1+x^m)·(F² + 2F) + 4   (using x^{2m} = 1).

Suppose `E² = 0` in `R_p`. Multiplying `2(1+x^m)(F²+2F) = −4` by `(1 − x^m)` and using `(1+x^m)(1−x^m) = 1 − x^n = 0`
gives `0 = −4(1 − x^m)`, i.e. `4·x^0 = 4·x^m` in `R_p`; but `p` is odd so `4 ≠ 0`, and `m ≢ 0 (mod n)`, so these are
distinct basis vectors — contradiction. Hence `E² ≠ 0` in `R_p`: there is a `c` with `A_c ≢ 0 (mod p)`.
Now let `p | m` (equivalently `p | n`, `p` odd). From `|M_c| = (n − A_c)/2` and `p | n` we get
`|M_c| ≡ −A_c/2 (mod p)`, so `p ∤ |M_c|`, so `p ∤ t_c`. ∎

So the combinatorial obstruction people expected (T-words might be "divisible" at every axis) **does not exist**:
every T-word has, for each odd prime `p | m`, an axis whose fold mismatch count is prime to `p`.

**Computational strengthening [COMPUTATIONAL].** A *single* axis always suffices: `T ⊆ C*` for all `2^l` words with
`l = |y| ≤ 16` (exhaustive, `n ≤ 34`) and for 2000 random `y` at each of `n = 30…462` and 40 at `n = 1050, 2310`
(0 failures). I could not prove the single-axis version: Theorem C gives a `c` per prime, and the primes must be
reconciled.

**What fails and should not be retried.** `∃c : t_c = 1` covers 3464/16384 of T at `l = 14` and 8176/65536 at
`l = 16`; `∃c : t_c` a power of `2` covers 9896/16384 at `l = 14`. Both decay, so every *bounded-value* fold test is
hopeless (this quantifies `cl1.md` P2's "linear growth" data). Gap axes alone do not suffice either (16372/16384 at
`l = 14`): position axes are needed.

## 3. Theorem F: the scaling barrier (PROVED) — extends Theorem 9 of `cl1.md`

Call a statistic `φ` **q-homogeneous** if `φ(w^q) = q·φ(w)` for all odd `q`. By Lemma D and direct computation,
`|w|`, `|w|_1`, every circular factor count `#_δ`, every fixed-offset rotation count `ρ_t`, and every reflection count
`|M_c|` (axis `c` reused mod `n`) are q-homogeneous. Moreover `fold_c(w^q) = P^{(q−1)/2}·fold_c(w)`, where `P` is the
length-`n` periodic fold block of `w` at `c`; in particular all bounded windows at the axis and at the antipode are
unchanged.

**Theorem F.** Fix `M, B ≥ 1`, a finite family `Φ` of q-homogeneous statistics and any finite relation `Rel`. Let

    C = { w ∈ ODD : ∃ anchor c with ( (φ(w) mod M)_{φ∈Φ}, w[c−B..c+B], w[c+m−B..c+m+B] ) ∈ Rel }.

Then `C` nonempty ⇒ `C` contains a non-primitive word.

*Proof.* Take `w ∈ C` with anchor `c` and `q = 2M+1` (odd, `≥ 3`, `≡ 1 mod M`). Then `w^q ∈ ODD`, `φ(w^q) = qφ(w) ≡
φ(w) (mod M)` for each `φ ∈ Φ`, and `w^q` is `n`-periodic so the two windows at anchor `c` are unchanged (`qm ≡ m`
mod `n`, `q` odd). So `w^q ∈ C`, and it is non-primitive. ∎

Theorem 9 of `cl1.md` is the special case `Φ = {|w|, |w|_1}`. Theorem F adds the whole fold/reflection layer: **no
modular test on fold counts helps**, for any modulus, in any finite union, combined with any bounded windows.

## 4. Proposition NS: the non-modular test is not context-free (PROVED)

**Proposition NS.** `S = {(a,b) ∈ N² : gcd(a,b) is a power of 2}` is not semilinear. Consequently the language
`R_gcd = { u ∈ {match, mismatch}^* : gcd(|u|, |u|_mismatch) is a power of 2 }` is **not context-free**, and neither is
its `gcd = 1` variant.

*Proof.* Semilinear sets are closed under intersection with semilinear sets and under projection. Intersect `S` with
the line `{(2b, b)}`: `gcd(2b,b) = b`, so the projection would be `{b : b a power of 2}`, which is not eventually
periodic, hence not semilinear. For `R_gcd`: its Parikh image is `S` under `(a,b) ↦ (a, b)`, and Parikh's theorem
forces a CFL's Parikh image to be semilinear. ∎

**Consequence (the exact gap).** `C*` and `C**` decide membership using only the pair `(m, t_c)`, i.e. only the
Parikh image of the fold mismatch pattern. So no mechanism of the form "guess an axis `c`, run a context-free test on
`fold_c(w)` that depends only on how many pairs match" realises them. Together with Theorem F this closes the entire
reflection-count class: modular tests are unsound-or-trivial by Theorem F, and the one maximal sound test is
non-semilinear by Proposition NS.

## 5. Status and what is left

- CL5 stands. The route "antipodal defect ⇒ some fold count coprime to `m`" is combinatorially *correct* (Theorem C)
  and *provably not context-free* (Proposition NS). This is strictly sharper than `cl1.md`'s conjecture at the same
  place; that report listed "a CF test certifying `gcd(s, K) = 1` for an unbounded reflection count `s`" as the thing
  that would refute CL5. Proposition NS rules that out.
- Still open (the only surviving construction class I know): a *non-count* regular condition on a single fold, i.e.
  `C_R = {w ∈ ODD : ∃c, fold_c(w) ∈ R}` with `R` regular but not Parikh-determined. Theorem F does not reach it,
  because the relation `fold_c(w^q) = P^{(q−1)/2} fold_c(w)` only lets one pump `P` when the DFA's initial state lies
  on the `P`-cycle; the tail is not controllable from `T ⊆ C_R` alone. I tried and failed to remove the tail.
- Also still open and untouched here: certificates using two interleaved folds (axes `c` and `c + n/4`, whose
  composite is the antipodal map — the orbits have size 4 and the two matchings cross, so this is outside CF).

## Registry entry

1. **Aim:** refute CL5 by a CF `L ⊇ T` with `L ∩ (non-primitive) = ∅`; else give the strongest barrier.
2. **Proved:** Lemma D (`q | |M_c|` at every axis); soundness of `C*` and `C**`; **Theorem C** (`T ⊆ C**` at every
   length, group-ring argument); **Theorem F** (q-homogeneous statistics mod `M` + windows: any nonempty such class
   contains a non-primitive word — extends `cl1.md` Theorem 9 to folds); **Proposition NS** (`gcd` power-of-2 pairs
   are not semilinear, so the maximal sound count test is not CF).
3. **Missing step:** context-freeness. Either a CF test that is sound and covers T without being Parikh-determined on
   one fold, or the barrier "no regular `R` makes `C_R` sound and `⊇ T`".
4. **Counterexamples found:** none to CL5. Counterexamples *to candidate certificates*: `∃c : t_c = 1` fails at
   `l = 6` (`y = 110100`); `∃c : t_c ∈ 2^N` fails at `l = 6` and covers only 60% at `l = 14`; gap-axis-only
   coprimality fails at `l = 5` (`n = 12`).
5. **Strength:** CL5 ⇒ CL4 ⇒ "Q not CF". The barrier of §3–§4 is strictly weaker than CL5 but is unconditional.
6. **What would reopen the route:** a CF device that reads the fold *pattern* (not just its weight) and separates
   "one antipodal defect" from "`q` defect orbits"; or a CF implementation of a non-divisibility test using the stack
   for arithmetic rather than for the fold matching.
