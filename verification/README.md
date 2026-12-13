# Verification

Companion checks for *Almost full multiplicative rank for shifted products of
coprime powers* ([10.5281/zenodo.25156351](https://doi.org/10.5281/zenodo.25156351)).

```sh
./run_all.sh            # or: python3 verify_shifted_rank.py
```

Python 3.11 or later, standard library only — no NumPy, no SymPy. Roughly two
minutes. The script prints its per-label counts and a total on the last line,
and exits non-zero naming each failing check if anything fails. Exact integers
and `fractions` throughout, with `Decimal` at 60 digits for the only steps
where logarithms appear. **No floating-point comparison decides a check.**

The recorded run is [`verify_output.txt`](verify_output.txt):
**ALL 44,267 CHECKS PASSED**.

---

## What this does not establish

> These are finite identities and finite inequalities, inside which the limits
> of §5 of the paper are taken. **They establish no asymptotic statement**, and
> no claim in the paper rests on them.

In particular they neither prove nor test the theorem's rate,
`1 − mrk/N ≪ (f⁴ log log k / log k)^(1/22)`. A finite computation cannot. What
the checks do is confirm the hypotheses are satisfiable and non-vacuous, that
each structural lemma holds on varied admissible data, that the two explicit
inequalities hold where the proof uses them, that the Collatz reduction
identities are exact on real trajectories, that the constant arithmetic closes,
and that no step corrected during review has silently regressed.

For where to concentrate human scrutiny instead, see
[`../docs/PROOF_GUIDE.md`](../docs/PROOF_GUIDE.md).

## The checks, by section

Section numbers are the script's own.

**1 — the control.** `A=5, B=2, k=3` gives `X = (7, 19, 49)`; `49 = 7²`; the
measured rank is **2 of 3**. This is why the theorem is asymptotic.

**2 — the structural facts (Lemma 2.1) on five parameter sets**, with composite
bases (`A=15,B=4`; `A=10,B=21`; `A=9,B=8`; `A=25,B=6`), both orderings of `A^D`
and `B^E`, signed `U` and `C_r`, nontrivial `gcd(|U|,|C_r|)`, several phases and
repeated prime factors. Covered: the hypotheses themselves; `u` strictly
increasing, `v` strictly decreasing, `v ≥ 1`; `X ≠ 0`; no prime of `B` divides
`X`; a prime of `A` divides `X` only at `u = 0`; the height bound
`|U|A^uB^v ≤ |U|Q^{k+1} ≤ e^{2H}`, `X ≤ 2e^{2H}`, `log X ≤ 3H`; `g_r | X`
unconditionally; `gcd(X, C_r) = g_r`; the reduced numerator of `Y−1` being
exactly `z`; and **303 instances** of the strictly positive 2×2 valuation
determinant behind Lemma 2.2.

**A control on `gcd(C_r, AB) = 1`.** With `A = 15`, `C₁ = 5` the hypothesis
fails and `5 | X` at four positions with `u ≥ 1`, so Lemma 2.1(iv) fails. Read
this narrowly: it shows the *structural lemma* needs the hypothesis. It bounds
no rank, and **necessity for the theorem is not claimed.**

**3 — rank measurements** over 33 parameter sets, printed with `N`, the measured
rank and the deficiency. The largest deficiency observed is `0`. That is
consistent with, and weaker than, the theorem; section 1 shows the deficiency is
not always zero.

**4 — the weighted Gram matrix.** `B_{αβ} ≤ log gcd(z_α, z_β)` (91 instances)
and the weighted line bound `Σ_line B_{αβ} ≤ 2 log M` with both coefficients
nonzero (**324 instances**).

**5 — the Collatz reduction.** On actual odd trajectories: the closed form
`A₀ = 2^E(x_d − x₀)`, and `A₀ ≠ 0` **iff** `x_d ≠ x₀`; `2^{kE} | A₀`, so
`U ∈ ℤ`; `U ≠ 0`; and the magnitude identity

```
| U · 3^(sd+ρ) · 2^((k−s)E − S_ρ) − c_ρ |  =  |3^d − 2^E| · x_(sd+ρ)
```

at **every** position (40 instances), including the last observed one — so the
identity presupposes no further copy of the word.

**6 — the two rank losses.** Restoring the common factor `g_r` costs at most
`f`; the common multiplier `|3^d − 2^E|` costs at most one, measured as exactly
`0` in all four cases tried.

**7 — the constant chain of the *Size* step of Lemma 4.1**, for **every**
integer `m` from 1 to 200,000, with `T = ⌈16√m⌉` by exact integer arithmetic:

| link | inequality |
|---|---|
| (a) | `L = (T+1)² > 256m` |
| (b) | `(2m+2)·log(T+1) ≤ 4m·log(17√m + 1)` |
| (c) | `4m·log(17√m + 1) ≤ 44·m^(3/2)` |
| (d) | `44·m^(3/2) ≤ T·H` whenever `H ≥ 4m·log 2` |

Link (d) is the tight one: whenever `16√m` is an integer the ceiling gives no
slack and the ratio is exactly `44/(64 log 2) = 0.991853…` — **a margin of
0.8%**, so the constant 44 could not be 45. Together these give
`log|Z| ≤ 5TH`, against `log|Z| ≥ 8TH` from the heaviness of the selected pairs.

Also, for every `m ≤ 4000`, the sufficient pigeonhole comparison
`(125m/L)·log(L²+1) < log(L+1)` is checked at `L = 250m` and at `L = (T+1)²`.
It already holds at `L = 250m`, because `L²+1 < (L+1)²` strictly.

**8 and 10 — regressions.** Every statement corrected during review has a
regression that asserts **both** that the superseded claim is false on an
explicit witness **and** that the replacement holds. Asserting the false claim
false is deliberate: a test that only checked the repair would not notice a
silent revert. The witnesses are listed in [`../CHANGELOG.md`](../CHANGELOG.md);
they include the offset witness `767 > 512`, the witness `z = 3, 5` for a prime
dividing both `A` and `z`, the summation witness `11 > 10`, `{2,3,6,6}` still
having rank 2, `U = C₁ = 5` putting every `Y` in `⟨2,3⟩`, `(3, 2/3)` being
independent on the translate `y₁y₂ = 2`, the two values `m ∈ {65536, 65552}`
giving `ε = 1/2`, and — the correction carried by the published PDF — that
`v_p(λ_e) ≤ ⌊log₂L⌋ = J` while `log₂L ≤ J` is strictly false, since `L` is not
a power of two at any of the six calibrations tried.

**9 — Remark 8.1 and Remark 6.3.** Over 54 `(f,k)` pairs with `f ≤ 11`: the
hypotheses of Theorem 1.2 hold, `X_{0,ν} = 7^ν` for `1 ≤ ν ≤ f`, and the
**measured** rank of those `f` columns is exactly `1`, so the deficiency is at
least `f − 1`; along `k = 3^(f⁵)` the ratio `f⁴ log log k / log k` decreases to
`0`, so the theorem's bound is nontrivial there while the absolute deficiency is
unbounded. Plus the two Collatz hypothesis witnesses: the orbit of `1` repeats
`(2)` forever with measured rank `0`, and the orbit of `5` (exponents
`4,2,2,…`, one edit of `(2)^k`, `x₁ ≠ x₀`) has states `5,1,1,…` of measured
rank `1`.

## Determinism and environment

The script seeds its Pollard–Brent factoriser with a fixed constant, so
factorisations are reproducible run to run. No network access, no temporary
files, no environment variables are read. `run_all.sh` refuses to proceed on
Python older than 3.11.

If a check fails on your machine, the script names it and exits non-zero;
please open an Issue with the interpreter version and the failing label. See
[`../CONTRIBUTING.md`](../CONTRIBUTING.md).
