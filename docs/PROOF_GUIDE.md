# Proof guide

A roadmap for a number theorist who wants to check the argument of
*Almost full multiplicative rank for shifted products of coprime powers*
([10.5281/zenodo.25156351](https://doi.org/10.5281/zenodo.25156351))
independently. Section and lemma numbers are the paper's.

**The computational checks in [`../verification/`](../verification/) do not
establish the theorem.** They are finite identities and inequalities inside
which the limits of §5 are taken. Everything asymptotic rests on the argument
below, which needs human reading.

---

## 1. Dependency map

```
  Lemma 2.1 (structure)
      │ (i)  u increasing, v decreasing, v ≥ 1
      │ (ii) X ≠ 0
      │ (iii) no prime of B divides X          ─────────────┐
      │ (iv) a prime of A divides X only at u = 0  ─────────┤
      │ (v)  heights: |U|A^uB^v ≤ |U|Q^{k+1} ≤ e^{2H},      │
      │      log X ≤ 3H;  g_r | X;  gcd(X,C_r) = g_r        │
      │ (vi) the 2×2 valuation determinant is > 0           │
      │                                                     │
      ├──(vi)──▶ Lemma 2.2 (no monomial relation: every      │
      │          pair of distinct entries is mult. indep.)   │
      │              │                                      │
      ├──(v)───▶ Lemma 2.3 (size from the ends)              │
      │                                                      │
      ├──(iii),(iv)──▶ Lemma 2.4 (a charged prime π ∤ AB:  ◀─┘
      │          v_π(U) = v_π(g_r) = v_π(C_r), Y a π-unit,
      │          v_π(Y−1) = v_π(z);  and for α ≠ β every
      │          prime of gcd(z_α,z_β) satisfies π ∤ AB)
      │              │
      └──────▶ Lemma 2.5 (restoring g_r costs ≤ f)
                     │
   §3  the weighted Gram matrix B
       row sums = log z_α  ⟹  total mass ≤ 3NH          ── uses 2.1(v)
       B_{αβ} ≤ log gcd(z_α,z_β) ≤ 3H
                     │
       Lemma 3.1 (a line carries little shared weight)   ── uses 2.2, 2.4
                     │
   §4  Lemma 4.1 (few heavy pairs)                       ── uses 3.1, 2.1(vi), 2.4
       Selection → Bins → Pigeonhole → Nonvanishing
                → Simultaneous divisibility → Size
                     │
   §5  Lemma 5.1 (trace against B)                       ── uses 4.1, §3
       Lemma 5.2 (short orders)                          ── uses 2.1(iv)
       proof of Theorem 1.2                              ── uses 5.1, 5.2, 2.3, 2.5
                     │
   §6  Corollary 6.1 (repeated Collatz words)            ── uses Theorem 1.2
```

Nothing in §§3–5 reaches back into §2 except through the listed parts of
Lemma 2.1, so each can be read on its own once §2 is accepted.

## 2. Normalisation and coprimality

The array is `X_{s,r} = |U A^{u} B^{v} − C_r|` with `u = sD + i_r` and
`v = (k−s)E − j_r`. Set `g_r = gcd(|U|, |C_r|)`, `Ũ_r = U/g_r`,
`C̃_r = C_r/g_r` (so `gcd(Ũ_r, C̃_r) = 1`) and `z_{s,r} = X_{s,r}/g_r`.

Points worth checking slowly:

- **`g_r | X_{s,r}` is unconditional** — `g_r` divides both `U` and `C_r`. No
  side hypothesis is needed, and the paper no longer carries one.
- **`gcd(X_{s,r}, C_r) = g_r`** is proved by comparing valuations at each prime,
  splitting on whether `v_π(U) = v_π(C_r)`. This is what makes the reduced
  numerator of `Y_{s,r} − 1` *exactly* `z_{s,r}`, which Lemma 2.4 then uses.
- **The hypothesis `gcd(C_r, AB) = 1` is used in (ii), (iii), (iv) and (vi).**
  Dropping it breaks Lemma 2.1(iv) immediately (see the control in
  `../verification/README.md`). That does **not** show the hypothesis is
  necessary for the rank conclusion, and the paper does not claim it is.
- **Lemma 2.1(v) must carry the offsets.** `A^uB^v = (A^D)^s(B^E)^{k−s} ·
  A^{i_r}B^{−j_r}`, and the trailing factor can exceed 1, so the bound is
  `Q^{k+1}`, not `Q^k`. An earlier draft dropped it. Only `log X ≤ 3H` is used
  downstream and it survives, which is why the rest of the proof is unaffected.

## 3. The engine: opposite-moving valuations

Lemma 2.1(vi) is the single structural fact the whole argument turns on. With
`p | B` and `q | A`,

```
v_p(Y_{s,r}) = v_p(U) + v·v_p(B),        v_q(Y_{s,r}) = v_q(U) + u·v_q(A),
```

and `u` increases while `v` decreases along the lexicographic order. The 2×2
matrix of these two valuations at two distinct indices therefore has strictly
positive determinant, giving **Lemma 2.2**: no nontrivial monomial
`Y_α^h Y_β^ℓ` equals 1.

Lemma 2.2 does two jobs: it makes the numerator `M` in Lemma 3.1 nonzero, and
it supplies exactly the *multiplicative independence* hypothesis that the
comparison with Corvaja–Zannier in §1.3 needs. Check the inequality chain
`αγ′ − α′γ > α′(γ′ − γ) > 0` and the role of `v_p(B) ≥ 1`.

## 4. Lemma 2.4 and the two-index subtlety

The statement has a hypothesis `π ∤ AB`, and that hypothesis is **not automatic
for a prime dividing a single `z_α`**: with `A=3, B=2, D=E=f=1`, zero offsets,
`U = C₁ = 1`, `k = 2` one gets `z = 3, 5`, and `3` divides both `A` and
`z_{0,1}`. Lemma 2.1(iv) *localises* the primes of `A` at `u = 0`; it does not
exclude them.

Two things to verify:

- The conclusion is not lost at such a prime: `π | AB` and `π | z_α` force
  `π | A` and `u = 0`, so `π ∤ A^uB^v` and the valuation argument still runs.
  (In the example `Y_{0,1} = 4` and `v₃(Y_{0,1} − 1) = 1 = v₃(z_{0,1})`.)
- For **distinct** `α ≠ β`, every prime of `gcd(z_α, z_β)` does satisfy
  `π ∤ AB`: primes of `B` are excluded by (iii), and a prime of `A` divides `z`
  only at the unique index with `u = 0`. Both later uses — Lemma 3.1 and §4 —
  are gcds of two distinct entries, so the hypothesis is always available.

Where `π ∤ AB` is genuinely *needed* rather than convenient: the multiplier of
`Z` in (9) carries `A^{−𝒰_*} B^{−𝒱_*}`, whose valuation would be negative at a
prime dividing `A`.

## 5. The weighted line bound (Lemma 3.1)

Two independent things are being bounded, and it is easy to conflate them.

- **Size.** `M`, the reduced numerator of `Y_α^h Y_β^ℓ − 1`, satisfies
  `log M ≤ 4TH + log 2`. The input is that the reduced numerator and positive
  denominator of each `Y` are at most `e^{2H}`; this bound **survives
  inversion**, which is what licenses negative `h` or `ℓ`.
- **Accounting.** `Σ_line B_{αβ} ≤ 2 log M` when both `h, ℓ ≠ 0`, from
  `xy ≤ min(x,y)(x+y)` together with the observation that on such a line each
  index occurs at most once as a left member and at most once as a right
  member, so `Σ_line (w_{p,α} + w_{p,β}) ≤ 2W_p`.

**The degenerate cases.** Since `(h,ℓ) ≠ (0,0)`, the degenerate cases are those
in which **exactly one** of `h, ℓ` vanishes. These are *not* handled by the
common-numerator argument — the line then fixes one endpoint — but by the row
sum `Σ_β B_{αβ} = log z_α ≤ 3H`. Confirm that the stated count
`(8T+3)/ε` covers both regimes.

## 6. Lemma 4.1 — the part that most needs scrutiny

Six steps. Two of them carry the weight.

**Selection.** Heavy pairs are chosen one at a time, maintaining that the
integers `Σ(e) = Σ_j e_j v_p(Y_j)` over the box `{0,…,T}^{2·stage}` differ
pairwise by more than `J`. When appending a pair would break that, subtracting
the two colliding exponent vectors gives a difference vector whose last two
entries `(h,ℓ) ≠ (0,0)` lie in `[−T,T]`, and the collision reads
`λ(hs + ℓt) = n₀ + δ` with `λ = E v_p(B)` and `δ ∈ [−J,J]`.

> **⚠ This is the step to read hardest.** Every failure must land on a line
> *already counted*, including the cases where exactly one of `h, ℓ` is zero.
> The supply of forbidden pairs is bounded by `(2T+1)^{2m}` difference vectors
> times `2J+1` shifts times `(8T+3)/ε` pairs per line. **An omission in that
> enumeration would be invisible** — nothing downstream would complain. Verify
> in particular that the `(s,t)`-dependent part of the collision really is
> `−λ(hs + ℓt)` with everything else determined by the difference vector and
> the earlier endpoints.

**Bins.** The box is grouped by `⌊R/(T+1)⌋`, `⌊𝒰/(kDT+1)⌋`, `⌊𝒱/(kET+1)⌋`.
All `L` lifts of a projected vector differ in only two coordinates, so each bin
index moves by at most 2 and the lifts meet at most `5³ = 125` bins. Hence
`L·|π_ν ℬ| ≤ 125 n₀`.

**Pigeonhole.** With coefficients in `{0,…,L}` there are `(L+1)^{n₀}`
assignments and at most `(L²+1)^{125mn₀/L}` records, so a collision exists as
soon as `(125m/L)·log(L²+1) < log(L+1)`. Note `L ≥ 250m` suffices, because
`L²+1 < (L+1)²` **strictly**; the calibration gives `L = (T+1)² > 256m`. (An
earlier draft asserted the pigeonhole *fails* for `L ≤ 250m`; it does not.)

**Nonvanishing.**

> **⚠ The second step to read hardest.** Each monomial's `v_p` equals `Σ(e)`,
> and these differ by more than `J` on the retained bin; the coefficients
> satisfy `v_p(λ_e) ≤ ⌊log₂ L⌋ = J` for `λ_e ≠ 0`. So the intervals
> `[Σ(e), Σ(e)+J]` are disjoint and the least `v_p` is attained once, giving
> `F(Y) ≠ 0`. Everything here hinges on the separation exceeding `J` being
> exactly what the alphabet `{0,…,L}` permits. Note the bound is the **floor**:
> `log₂ L ≥ J`, so a chain ending "`≤ log₂ L ≤ J`" would be wrong, and the
> integrality of `v_p(λ_e)` is doing real work.

**Simultaneous divisibility.** Substituting `x_j = 1 + ζ_j`, every surviving
monomial carries a factor from each pair, because setting a pair's `ζ`'s to 0
annihilates `F` and the pairs use **disjoint** variables, so the intersection
of the `m` monomial ideals is their **product**. This is what gives
`v_π(F(Y)) ≥ Σ_ν v_π(G_ν)` *even when one `π` divides several `G_ν`* — the
point a reader is most likely to want spelled out. All selected pairs come from
one ordered phase pair, so only `C_r` and `C_{r'}` occur among the endpoints.

**Size.** The normalised monomials of (9), before multiplication by `λ_e`, are
bounded by `e^{4TH}`, using `4m ≤ k` for the `∏|C_{ρ_j}|^T` factor. With
`n₀ ≤ (T+1)^{2m}` terms and `|λ_e| ≤ L`, `log|Z| ≤ (2m+2)log(T+1) + 4TH ≤ 5TH`,
contradicting `log|Z| ≥ 8TH`. The chain `(2m+2)log(T+1) ≤ 4m log(17√m+1) ≤
44m^{3/2} ≤ TH` is verified for every `m ≤ 200,000` in the companion script;
its tightest link has a margin of 0.8%.

## 7. Gram matrix estimates and the projection

**Why the Gram matrix at all.** Bounding each `gcd(z_α,z_β)` by `e^{εH}` and
summing over the `≍N²` pairs gives `εN²H`, a factor `N` too weak. The matrix
has *total* mass `O(NH)`, so bounding its entries costs
`Σ_{α≠β} B²_{αβ} ≤ (max B)·O(NH)` — exactly the one factor `N` the argument
needs. It is also why ranks must not be computed per phase and added: distinct
phases may span the same group.

**Lemma 5.1.** `P` is the orthogonal projection onto the kernel of the
valuation matrix, so `tr P = N − mrk`, `0 ≤ P_{αα} ≤ 1`,
`Σ P²_{αβ} = tr P`, and — since each weighted row `w_p` lies in the row space —
`Pw_p = 0`, hence `PB = 0`. From `tr(PB) = 0`, Cauchy–Schwarz against the
split of off-diagonal entries into light (`B ≤ εH`) and heavy (at most
`f²𝓡`, each `≤ 3H`) gives `Σ_α P_{αα}B_{αα} ≤ NH√(hF₀)` with
`F₀ = 3ε + 18f²𝓡/N`.

**Lemma 5.2.** Levels of short order are discarded; their total weight is at
most `2ηNH`. Check the summation: with `ℓ₀ = ⌊ηk⌋`,
`Σ_{ℓ≤ηk}(k+ℓ) = ℓ₀k + ½ℓ₀(ℓ₀+1) ≤ 2kℓ₀ ≤ 2ηk²`. (An earlier draft dropped
the linear term; at `η = ½`, `k = 4` the true sum is 11 against a claimed 10.
The *total* `2ηNH` was unaffected, which is why the rate did not move.) Rows of
primes dividing `A` are kept whole, and have at most one nonzero entry by
Lemma 2.1(iv).

**Closing.** Only the final estimate uses truncated weights, and no identity
`Pw⁺_p = 0` is claimed for them. Combining the upper bound (10) with the lower
bound `ℳ ≥ h²/16` — which needs `hk ≥ 20` and Lemma 2.3 — and taking
`η = h²/64` gives `h¹¹ ≪ f²F₀`. Then `m = ⌊log k/(4 log log k)⌋` makes
`ε ≍ √(log log k/log k)` and `𝓡 ≤ k^{1/3}`, so `F₀ ≪ ε` and
`h ≪ (f²ε)^{1/11} ≍ (f⁴ log log k/log k)^{1/22}`.

## 8. Uniformity of the constants

This is the property the paper actually claims as its point of difference from
the literature, so it deserves a dedicated pass. Check that **no** constant in
§§2–5 depends on `A`, `B`, `D`, `E`, `U`, the `C_r`, `f` or `k`:

- `H = log|U| + k log Q` absorbs all the data into a single height;
- every bound in Lemma 2.1(v) and Lemma 3.1 is a multiple of `H` with an
  absolute coefficient;
- `T`, `L`, `J`, `ε` and `𝓡` in Lemma 4.1 depend on `m` alone;
- the choice `m = ⌊log k/(4 log log k)⌋` depends on `k` alone;
- the `f`-dependence enters only through `f²𝓡/N` and the `√(6f/η)` factor, and
  is tracked explicitly into the exponent.

The constants are enormous and the paper does not try to reduce them: for
example `m = 65536` gives `T = 4096`, `ε = ½`, `L = 4097²`, `J = 24` and
`log₁₀𝓡 ≈ 512949.30`. (The ceiling also permits `m = 65552`, `T = 4097` at the
same `ε`, so `ε` does not determine `m`.)

## 9. Where to spend your time

If you have an hour: §6 above, the Selection and Nonvanishing steps.

If you have a day: add §5 (both degenerate regimes of Lemma 3.1) and §8
(uniformity), then the monomial-ideal step in §6.

If you want to break it: the forbidden-line enumeration in Lemma 4.1 is where
an omission would be invisible, and the `o(N)` cannot be improved to a bound
uniform in a growing number of phases — see
[`OPEN_QUESTIONS.md`](OPEN_QUESTIONS.md) for what is and is not ruled out.

Please report anything you find as a GitHub Issue; see
[`../CONTRIBUTING.md`](../CONTRIBUTING.md).
