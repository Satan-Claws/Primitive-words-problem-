# r8_dk — the (D_k) target is TRUE, and for a reason that needs neither density nor ambiguity

New mechanism (stated first, as the rules require): **cyclic factor complexity of a pumped word.** A Bar-Hillel pumped
family `z_i = u v^i w x^i y` has all but O(1) + 2k of its k-windows inside two purely periodic blocks, so
`D_k(z_i) ≤ |z| + 2k − 2` for every i. This is not an ET/partner argument, uses no Ogden marks, no interchange, no
density and no ambiguity bound; it is the observation that a *counting* certificate — unlike the *uniqueness*
certificate UF_k it was derived from — cannot survive **iterated** pumping.

Scripts: `scripts/r8_dk_census.py` (census, ~3 min, 1 core), `scripts/r8_dk_pump.py` (verification of Theorem DK, ~1 min).

Definitions are exactly those of `reports/r7_unifac.md` §0/§2.4 and are not restated differently here: the cyclic
k-factors of w ∈ Σⁿ are the n windows w[p…p+k−1] (indices mod n); **D_k(w) = the number of distinct ones**;
UF_k = {w : some cyclic k-factor occurs exactly once}; AD_k = {w : all n windows are distinct}. Soundness is
`r7_unifac` §2.4: w = u^q ⇒ D_k(w) ≤ n/q, so D_k(w) > n/2 ⇒ w ∈ Q, at every length.

## Verdict

1. **(D_k target) is proved, in a much stronger form** [written proof; verified T5, T8].
   > **Theorem DK.** Let k : ℕ → ℕ satisfy k(n) = o(n) (in particular k = ⌈2log₂n⌉ or k = ⌊log₂n⌋+1, the two
   > regimes used in `r7_unifac` §2.4 and in the round-8 task sheet; k constant is included too).
   > There is **no infinite** context-free L ⊆ Σ\* with D_{k(|w|)}(w) > |w|/2 for every w ∈ L.
   Rotation-density is not needed: it is used only to note that a rotation-dense L is infinite. Ambiguity is
   irrelevant (Bar-Hillel holds for every CFL). Hence **Lemma CF-UF of `r7_unifac` §2.4 is FALSE**, and the positive
   route for class (ii) of `R2/r20_dense.md` §3, *as stated there*, is closed.
2. **Correction to `STOP_REPORT.md` §7 (and to the round-8 task sheet): proving the (D_k) target does NOT establish
   DENSE-SOUND** [logical, exact]. `r7_unifac` §2.4 has CF-UF ⇒ DENSE-SOUND, so ¬DENSE-SOUND ⇒ ¬CF-UF = (D_k target):
   the target is *implied by* ¬DENSE-SOUND and proving it gives no information about DENSE-SOUND whatever. What it
   closes is one **construction** route, which is still worth having, because that route was the recommended one.
3. **The certificate class (ii) itself is NOT closed; the target was mis-stated, not mis-proved** [written + T6].
   UF_k *is* robust under the same pumping that kills the count (T6: at i = 256 the pumped word has D_k = 43 ≪ n/2 = 515
   yet still has a unique cyclic k-factor). `r7_unifac` §2.2 is therefore right about UF_k and wrong only in the
   parenthetical that extends it to unbounded t (end of §1). The correct residual target is
   > **(UF target).** There is no context-free rotation-dense L ⊆ UF_k.
   It is still strictly weaker than ¬DENSE-SOUND (UF_k ⊆ Q) and it is untouched by everything here.
4. **General corollary (a third disposal mechanism for the `r20_dense` classification)** [written proof].
   No infinite CF language can be contained in any set of the form {w : D_{k(n)}(w) ≥ f(n)} with k(n) = o(n) and
   f(n) = ω(k(n)) (e.g. f = ω(log n) at the Hamming scale k ≍ 2log₂n). In particular there is no infinite CF
   L ⊆ AD_k, and no sound counting threshold escapes: soundness
   forces the threshold above n/2 (u² has D_k ≤ n/2), and n/2 is already ω(k). **Complexity-count
   certificates are dead at any ambiguity**, alongside (A) ≥2-partner certificates (ET) and the fold family.

## 1. Theorem DK

**Lemma PC (pumped words have low cyclic factor complexity)** [written proof; 0 violations in 422,200 exhaustive
tests (T8) and 7,200 random ones (T5)].
Let z = uvwxy ∈ Σ\*, |vx| ≥ 1, and z_i = u v^i w x^i y, n_i = |z_i|. For every k ≥ 1 and every i with i|v| ≥ k and
i|x| ≥ k,

> D_k(z_i) ≤ |z| + 2k − 2.

*Proof.* Write a = |u|, b = |v|, c = |w|, d = |x|, e = |y|, so |z| = a+b+c+d+e. Inside z_i the interval
A = [a, a+ib) carries v^i and B = [a+ib+c, a+ib+c+id) carries x^i. If the window [p, p+k) ⊆ A then that window is
determined by (p−a) mod b, because v^i is b-periodic; so the windows with [p,p+k) ⊆ A take at most b distinct values,
and those with [p,p+k) ⊆ B at most d. The number of start positions p ∈ Z_{n_i} with [p,p+k) contained in neither
(wrap-around included, since the wrap joins y to u) is at most a + c + e + 2(k−1): outside A ∪ B there are a+c+e
positions, and inside each of A, B only the last k−1 start positions fail to be contained in it. Each of those
positions contributes at most one further distinct string. Summing: D_k(z_i) ≤ b + d + (a+c+e) + 2(k−1). ∎
(If b = 0 or d = 0 the corresponding block is absent and the bound only improves.)

**Theorem DK.** Let k(n) = o(n). No infinite CF L has D_{k(|w|)}(w) > |w|/2 for all w ∈ L.

*Proof.* Let L be infinite and context-free with pumping constant p. Take z ∈ L with |z| ≥ p; Bar-Hillel gives
z = uvwxy with |vx| ≥ 1, |vwx| ≤ p and z_i = uv^iwx^iy ∈ L for all i ≥ 0. Put m = |z|, a constant, and
n_i = m + (i−1)(|v|+|x|), so n_i ≤ m + ip. Lemma PC's hypothesis holds for all large i: writing k(n) ≤ η(n)·n with
η(n) → 0, we have k(n_i) ≤ η(n_i)(m+ip) ≤ i for i large (take i with η(n_i) ≤ 1/(2p) and ip ≥ m), and i ≤ i|v|,
i ≤ i|x| whenever |v|, |x| ≥ 1; if one of them is 0 that block is absent and Lemma PC applies with the other alone.
Hence for all large i

  D_{k(n_i)}(z_i) ≤ m + 2k(n_i) − 2 = m + o(n_i),

while n_i → ∞. So for all large i the right-hand side is < n_i/2, and z_i ∈ L violates the hypothesis. ∎

*Scope.* The argument needs k = o(n) twice (for Lemma PC's hypothesis and for m + 2k − 2 < n/2); it says nothing when
k = Θ(n), and it must not, since UF_n = Q exactly (`r7_unifac` §1), so at k = n the statement is the whole problem.

**Corollary DK1.** No **rotation-dense** CF L has D_k(w) > n/2 for all w ∈ L — a rotation-dense L meets Σⁿ for all
large n, hence is infinite. This is the (D_k) target of `STOP_REPORT.md` §7. ∎

**Corollary DK2.** Every infinite CF L contains words of every sufficiently large length in an infinite set, whose
cyclic factor complexity is ≤ C(L) + 2k. So any certificate asserting "many distinct k-factors" is unavailable to CF
languages; the useful certificates in class (ii) must be *existential* (UF_k), not *counting* (D_k).

**Why this does not contradict `r7_unifac` §2.2.** Cor UF-B proves that bounded surgery restores UF_k, and its
inequality `2(n − r(k−1)) > n + (t−1)(|β|+|δ|)` is stated for a pump of exponent t. That inequality fails as soon as
t − 1 > (n − 2r(k−1))/(|β|+|δ|), i.e. for all large t; and for large t the conclusion "|P| > n′/2" — which is what
gives the *count* — is false, while the conclusion "some factor is unique" — which is all UF_k needs — stays true.
Cor UF-B is therefore correct for UF_k and overreaches only where §2.4 converted it into a counting certificate.

## 2. Census of S_k(n) = {w : D_k(w) > n/2}

T1 (exhaustive, `r8_dk_census.py`; k2 = ⌈2log₂n⌉, k1 = ⌊log₂n⌋+1; "comp" = complement in Σⁿ):

| n | k2 | dens S_k2 | \|comp\| | prim. in comp | k1 | dens S_k1 | \|comp\| |
|---|---|---|---|---|---|---|---|
| 12 | 8 | .981445 | 76 | 0 | 4 | .905273 | 388 |
| 14 | 8 | .992065 | 130 | 0 | 4 | .899780 | 1642 |
| 16 | 8 | .996094 | 256 | 0 | 5 | .971680 | 1856 |
| 18 | 9 | .997833 | 568 | 0 | 5 | .975998 | 6292 |
| 19 | 9 | .999996 | 2 | 0 | 5 | .984341 | 8210 |
| 20 | 9 | .998783 | 1276 | **240** | 5 | .972462 | 28876 |

**For every n ≤ 19 in the k2 regime the complement is exactly the non-primitive words** (568 = 2⁹+2⁶−2³ at n = 18,
etc.): S_{k2}(n) = Q ∩ Σⁿ exactly, and the first strict loss is at n = 20, where 240 primitive words (82 of them with
a cyclic run ≥ n/2, e.g. 0^{19}1) drop out. Small-n brute force alone would therefore have suggested the certificate
is *equal* to Q — a trap worth recording.

T2 (Monte Carlo, 2000 samples): dens S_{k2} = 1.000 and mean D_{k2}/n = .991 → .99986 for n = 24 … 4096;
dens S_{k1} = 1.000 from n = 128 with mean D_{k1}/n ≈ .787, flat in n. So in both regimes the certificate costs
o(1) density, as `r7_unifac` §1 says, and the *density* evidence favours a construction. It is the *structure* that
does not: see T5/T6.

T3: D_k is rotation-invariant (exhaustive, n ≤ 16, 0 violations) — so S_k is rotation-closed, as the task asked.
T4: S_k is closed under the Lemma UF-R surgeries at fixed relative size (400/400 survivors for r ≤ 5 blocks permuted
plus μ ≤ n/2 arbitrary letters, n = 400). **The set has exactly the local structure a grammar could track, and is
still unreachable**: closure under bounded-size surgery is not closure under *iterated* pumping, and Lemma PC says the
iterated version always wins. That gap is the entire content of this report.

T5 (the proof's content, `r8_dk_pump.py`): over 60 random (u,v,w,x,y) with |vx| ≥ 1 and i ≤ 120, the bound
D_k ≤ |z|+2k−2 was never violated (and is attained), and **every** decomposition has a crossover i\* beyond which
D_k(z_i) ≤ n_i/2 (typically i\* ≈ 7–20, n ≈ 50–110).
T8 (adversarial, exhaustive): **all 16,464 pumping families** with |u|,|v|,|w|,|x|,|y| ≤ 2 and |vx| ≥ 1, each for
every i ≤ 32 satisfying Lemma PC's hypothesis — 422,200 tests, **0 violations of the bound and 0 families without a
crossover**; the largest crossover is i\* = 27 (for families such as 0^i1^i01, where |z|+2k−2 hugs n/2 until n ≈ 56).
T6 (the contrast), u,v,w,x,y = 1, 01, 1100, 10, 0:

| i | n | k | D_k | n/2 | D_k > n/2 | UF_k |
|---|---|---|---|---|---|---|
| 8 | 38 | 11 | 23 | 19.0 | yes | yes |
| 16 | 70 | 13 | 27 | 35.0 | **no** | yes |
| 256 | 1030 | 21 | 43 | 515.0 | **no** | yes |

D_k grows like 2k + const while n grows linearly: the count dies, the uniqueness does not.

## 3. Status

| claim | label |
|---|---|
| Lemma PC: D_k(uv^iwx^iy) ≤ \|z\| + 2k − 2 | **written proof**; 0 violations in 422,200 exhaustive + 7,200 random tests (T5, T8) |
| Theorem DK: no infinite CF L with D_k > n/2, any k(n) = o(n) | **written proof** |
| Cor DK1 = the (D_k) target of STOP_REPORT §7 | **PROVED** |
| Lemma CF-UF (`r7_unifac` §2.4) | **REFUTED** (it is Cor DK1) |
| Cor DK2: no infinite CF L inside AD_k or any D_k ≥ ω(k) set | **written proof** |
| "proving (D_k) establishes DENSE-SOUND" | **false**; the implication runs the other way |
| S_k rotation-closed; closed under UF-R surgery; dens → 1 | exhaustive n ≤ 16 / MC (T1–T4) |
| S_{k2}(n) = Q ∩ Σⁿ for n ≤ 19; strict from n = 20 | exhaustive (T1) |
| (UF target): no CF rotation-dense L ⊆ UF_k | **OPEN** — the corrected class-(ii) target |
| main problem | OPEN |

**Least-trusted step.** Not the mathematics — Lemma PC is three lines and machine-checked, and Bar-Hillel needs only
that L is infinite. What I trust least is the **identification of the target**: I read D_k(w) as "number of distinct
cyclic k-factors", which is `r7_unifac`'s definition and the only reading under which its §2.4 soundness pigeonhole
("Σ multiplicities = n") is valid; the round-8 task sheet instead glosses D_k as "the k-window starts witnessing
factor-uniqueness", i.e. #{p : the window at p occurs once}. The proof survives that reading too, since that count is
≤ the number of distinct factors, and it survives k constant. But if the intended certificate were UF_k itself —
"some k-factor occurs once", with no counting — then nothing here applies and the target is wide open (Verdict 3).
Second-least trusted: my claim that this closes the class-(ii) *construction* route is only as good as the claim that
CF-UF was the intended statement of it; `r7_unifac` §2.4 states it with D_k > n/2 verbatim.

## 4. What a round 9 should do with this

- Replace the (D_k) target in `STOP_REPORT.md` §7 by the (UF target) above. Do **not** re-run the counting version.
- Before adopting any future certificate, apply the one-line filter of Lemma PC: *if the certificate implies
  ω(k) distinct cyclic k-factors with k = o(n), it is already dead.* This disposes of de Bruijn-type, "high complexity",
  "all factors distinct" and similar proposals without further work.
- The filter also says what a surviving certificate must look like: it must hold for words of the shape u v^i w x^i y,
  i.e. for words of **bounded** cyclic factor complexity. UF_k does; Lyndon/LeadMax do (and die to ET instead); the
  fold certificates do. This is a sharper necessary condition than "sound and rotation-dense", and is cheap to test.
