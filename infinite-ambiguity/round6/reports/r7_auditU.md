# r7_auditU: adversarial audit of operator U (round6/reports/balanced.md §1)

**Bottom line: no fatal flaw.** Lemmas U1, U2, U3 and the count Proposition of `balanced.md` §1/§3 are
CONFIRMED; every step was re-derived by hand and every numerical claim re-checked with code that shares
nothing with `balanced_exc.py` / `balanced_cov2.c`. The §4 coverage table is reproduced, with one
mislabelled column (below). **No resolution of the main problem is claimed by balanced, and none by me.**

Scripts (mine): `scripts/r7_auditU_check.py` (decodability, exhaustive soundness, count formula, T_C on the
n = 30 residue), `scripts/r7_auditU_literal.py` (substitute-then-rotate vs the decoding test),
`scripts/r7_auditU_miss62.py` (builder3's 62 misses). Their `balanced_cov2.c` was copied, not edited, and
re-run out of tree.

## 1. Unique decodability — CONFIRMED

For a balanced w the prefix walk is n-periodic, so the set `P(w)` of cyclic positions attaining the minimum
is nonempty, n-periodic and rotation-equivariant; `r = |P(w)| ≥ 1` with no hypothesis on Δ. For each
i ∈ P(w), rot_i(w) is a Dyck word and its irreducible factorisation cuts exactly at P(w); the type words
obtained from different i ∈ P(w) are rotations of one another, so "primitive type word" is start-independent.
Exhaustive for every balanced word of length ≤ 18 (`r7_auditU_check.py dec`): cut set nonempty, every
min-rotation Dyck, `#cuts = #minima = r`, factorisations from different starts are rotations. Multiple
minima are the normal case, not an edge case (r ≥ 2 for half the slice).

`Cyc(τ_C(M))` really is the decoding test: the only rotations of w lying in `τ_C(M) ⊆ Exc⁺` are the
min-rotations, so no spurious acceptance via a non-canonical cut. COMPUTER-CHECKED: literal
substitute → rotate equals the decoding test in 168 comparisons (C = 2,3,4; random M; n ≤ 14), 0 mismatches
(`r7_auditU_literal.py`).

## 2. Soundness (Lemma U3) — CONFIRMED

Every implication holds. w = x^p ⇒ pΔ(x) = 0 ⇒ Δ(x) = 0 ⇒ S is d-periodic (d = |x|); w Dyck and Δ(x) = 0
make x Dyck; the zero-set of S in [0,n] is therefore the d-translate orbit of its part in (0,d], so
**r = p·s exactly** — this is the step the task asked about, and it is the reason the cut positions of w are
precisely the union of the cut positions of the p copies of x. d-periodicity of the word then gives
E_{j+s} = E_j, and disjointness of τ_C(1),…,τ_C(C) transports this to v_{j+s} = v_j.

Edge cases:
- **p = |w|** cannot arise: Δ(x) = 0 forces |x| even, so d ≥ 2. (The report does not say this; nothing breaks.)
- **r = 1**: r = ps with s ≥ 1 forces p = 1, so every single excursion a·Dyck·b is primitive. Confirmed.
- **excursions of length 2** (`ab`, semilength 1, type letter 1): no degeneracy; τ_C(1) = {ab} is nonempty
  and disjoint from the rest.
- Lemma U1 as stated should exclude w = ε (r = 0); harmless.

COMPUTER-CHECKED, exhaustive: **all 2 102 814 non-primitive words of length ≤ 40** (252 300 of them
balanced) were decoded at *every* minimum rotation and their type words capped at C ∈ {2,3,4,8,∞} tested —
**0 primitive type words**, i.e. 0 unsound acceptances by the *maximal* U_C (M = all of Q_C), hence by any
M ⊆ Q_C. This is stronger than balanced's n ≤ 24 check.

## 3. Context-freeness (Lemma U2) — CONFIRMED, with one imprecision

Exc_s is finite; Exc_{≥C} = a·(Dyck \ finite)·b is CF; the images are pairwise disjoint and nonempty, so
τ_C is a genuine CF substitution A_C → CF({a,b}). Closure under CF substitution (Hopcroft–Ullman 1979,
Thm 6.2) and under cyclic shift (Maslov 1973 / Oshiba 1972; HU79 Ex. 6.4c) are cited correctly — the same
pair audit5 verified for walk.md Lemma 2. Size-typing by C breaks neither: it is a finite partition of Exc
into CF classes. The three M's are CF and ⊆ Q_C (inverse homomorphism closure; h(v) primitive ⇒ v primitive;
"some letter occurs once" ⇒ p | 1).

**Imprecision (not fatal).** The mixed-tower definition
`MT_{k+1} = BASE ∪ F_{2,L} ∪ T(MT_k) ∪ ⋃_C U_C(…)` leaves `⋃_C` unbounded while the proof says "finite
union". It must be read as C ≤ C_max (the code fixes C = UCAP = 8). Over all C the union is the *uncapped*
type test, which asks whether two excursions have equal length while the stack is parsing them; its CF
status is not established anywhere, so the clause should be written with a bound.

## 4. Independence of walk.md Lemmas 2–3 — CONFIRMED for U, NOT for MT

U1/U3 are self-contained (first-passage pieces never appear). U2 does not invoke walk.md Lemma 2 but rests
on the same two literature closure results — both CONFIRMED by audit5, which found no defect in walk.md
Lemmas 2 or 3 at all (its caveats were the T^k density outline and a factor-2 constant). So "avoids audit5's
caveats" is true but nearly vacuous; what U genuinely avoids is the T^k density *outline*, since §3's count
is an exact closed form.
**However:** T_C is proved "by walk.md's proof verbatim", and MT_k, the n = 26…30 table and the pullback
family M = h_s^{-1}(MT_k) all use T-steps and builder3's BASE, which builder3 labels "assuming walk.md
Lemmas 2–3". The independence claim covers U alone.

## 5. Computation, re-derived independently

- **Count.** |{w ∈ Σ^{2m} : Δ = 0, exactly r cyclic minima}| = (2m/(2m−r))·C(2m−r, m), 1 ≤ r ≤ m:
  verified by exhaustive enumeration for every m ≤ 9 and every r (45 rows, all exact), with
  Σ_r = C(2m,m) and max r = m. The double count in the proof is correct (D_{m,r} = (r/(2m−r))C(2m−r,m)).
  r = 1 gives (m/(2m−1))C(2m,m) → ½ of the slice, ≍ 2^n n^{−1/2}. The §3 prediction Σ_r 4^{−r}ψ(r) = 0.8231
  re-sums to 0.8233.
- **No non-primitive word in any U_C image:** see §2 above (n ≤ 40, exhaustive, all caps).
- **Coverage (their C code, re-run untouched, `cov 26..30 3 8 1 0 2 8 8 2`):**

  | n | necklaces | ALL | 𝒰 = TA | NEWmiss (U + MT) |
  |---|---|---|---|---|
  | 26 | 2 580 795 | 2 | 2 | **0** |
  | 27 | 4 971 008 | 0 | 0 | 0 |
  | 28 | 9 586 395 | 84 | 60 | **0** |
  | 29 | 18 512 790 | 0 | 0 | 0 |
  | 30 | 35 790 267 | 162 | 140 | **30** |

  **The §2/§4 claim "no misses at 26,27,28,29 and exactly 30 at n = 30" is CONFIRMED.**
  **Data error (minor):** the column headed "builder3 𝒰 misses" mixes two columns — 2 and 60 are the
  𝒰 = ALL ∪ T(BASE) ∪ T²(BASE) column (consistent with "62 residual misses"), but 162 at n = 30 is the ALL
  column; 𝒰 misses **140** there, not 162.
- **n = 30 residue** (my own decoder): 30 words, all primitive, Δ-histogram {+2: 14, −2: 14, +6: 1, −6: 1},
  none balanced; binary level-1 type word is `bb` for 28 and `babbab` for 2; T_C closes 0/30 (C = 2),
  18/30 (C = 3), 20/30 (C = 4), **30/30 (C = 6 and 8)**. All as reported (C = 6 already suffices).
- **builder3's 62:** all balanced and primitive; r-histogram {1: 23, 2: 15, 3: 5, 4: 5, 5: 7, 6: 1, 7: 6};
  primitive capped type word for 55/62 (C = 2) and 62/62 (C = 7). Exactly as reported.

## Verdicts

| Claim | Verdict |
|---|---|
| U1 unique decodability, start-independence, r ≥ 1 | CONFIRMED |
| Cyc(τ_C(M)) = the decoding test | CONFIRMED (proof + n ≤ 14 literal) |
| U2 CF, citations | CONFIRMED (bound `⋃_C`) |
| U3 soundness, incl. p = \|w\|, r = 1, \|E\| = 2 | CONFIRMED (exhaustive n ≤ 40) |
| Independent of walk.md Lemmas 2–3 | CONFIRMED for U; MT/T_C are not |
| Count formula (2m/(2m−r))C(2m−r,m) | CONFIRMED (m ≤ 9 exact) |
| §4 table 0/0/0/0/30 at n = 26…30 | CONFIRMED |
| "builder3 𝒰 misses 162 at n = 30" | WRONG COLUMN (140) |

Status labels: everything above is [written proof] re-derivation plus [computational] confirmation;
no claim here is a proof about Q.
