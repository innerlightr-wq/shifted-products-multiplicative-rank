# Changelog

All notable corrections to *Almost full multiplicative rank for shifted
products of coprime powers*.

The manuscript deliberately carries **no revision number**; drafts are
identified here by the SHA-256 of their PDF, which is unambiguous. The
published Zenodo file is authoritative.

---

## Published — 13 December 2026

**[10.5281/zenodo.25156351](https://doi.org/10.5281/zenodo.25156351)** ·
concept DOI [10.5281/zenodo.25156350](https://doi.org/10.5281/zenodo.25156350)
· CC BY 4.0 · 10 pages

The Zenodo attachment is named `shifted-rank-corrected.pdf` and is preserved in
this repository, **byte-for-byte**, as [`paper/shifted-rank.pdf`](paper/shifted-rank.pdf):

```
MD5     480ad7ce3086e207f0d95deb5ae12f1a
SHA-256 75c059758bc9e687b3526532a093cf573faa124211c134a4bf3033d6b616f031
size    677098 bytes
```

### The correction this version carries

In Lemma 4.1, *Nonvanishing*, the coefficient-valuation bound reads

```
v_p(λ_e) ≤ ⌊log₂ L⌋ = J            for each e with λ_e ≠ 0.
```

An immediately preceding local draft had compressed this to
`v_p(λ_e) ≤ log₂L ≤ J`, **whose second inequality is false**: `log₂L ≥ ⌊log₂L⌋ = J`,
with equality only when `L` is a power of two, and `L = (T+1)²` is not a power
of two at any of the calibrations used. The correct reasoning is that
`v_p(λ_e) ≤ log₂|λ_e| ≤ log₂L` and `v_p(λ_e)` is an **integer**, hence
`v_p(λ_e) ≤ ⌊log₂L⌋ = J`.

The conclusion — that the intervals `[Σ(e), Σ(e)+J]` are disjoint, so the least
`v_p` is attained once and `F(Y) ≠ 0` — is unaffected. The published wording is
the correct one. The LaTeX source in this repository matches it, and the
verifier asserts both the correct bound and the falsity of the superseded one
(section 10f).

### Earlier corrections carried into this version

Successive review passes found and repaired these. **None altered Theorem 1.2,
its proof, or the exponent `1/22`**; each is recorded with the witness that
refutes the superseded claim, and each witness is a regression in
`verification/verify_shifted_rank.py` (sections 8 and 10).

#### Three incorrect proof steps

| Step | What was wrong | Witness | Why nothing downstream moved |
|---|---|---|---|
| Lemma 2.1(v) | the height bound dropped the offset factor `A^{i_r}B^{−j_r}` | `A=3, B=2, D=2, E=4, (i₁,j₁)=(1,0), U=C₁=1`: at `k=2`, `X = 767 > 512` | only `log X ≤ 3H` is used downstream, and it survives; the line constant `4TH + log 2` is unchanged |
| Lemma 2.4 | claimed `π \| z_{s,r} ⟹ π ∤ AB` | `A=3, B=2, D=E=f=1, U=C₁=1, k=2`: `z = 3, 5` and `3` divides both `A` and `z_{0,1}` | `π ∤ AB` is now a hypothesis, automatic for a gcd of two **distinct** entries, which is all §§3–4 use |
| Lemma 5.2 | the intermediate summation dropped a linear term | `η = 1/2, k = 4`: the true sum of `k+ℓ` is `11`, the claimed bound `10` | the **total** short weight `2ηNH` is unchanged, so eq. (10) and the rate stand |

#### Statements about the result and the literature

- **Definition 1.1.** "a repeated value … raises the rank once" → "repeating a
  value duplicates its column and **does not increase the rank**". Witness:
  `{2,3,6}` has rank 2 and `{2,3,6,6}` still has rank 2.
- **Theorem 1.2.** "a nontrivial bound exactly when …" → "**tends to zero**
  exactly when `f⁴ log log k = o(log k)`", plus "Whether almost full rank holds
  over a wider range is left open". The old phrasing conflated a pointwise
  bound with a limit and depended on the unspecified `c₀`.
- **§1.3, the generators.** The claim that a containing group *must* contain
  `−1, A, B, |U|, |C₁|, …, |C_f|`, and that its rank grows with `f`, was false
  on both counts: with `U = C₁ = 5` every `Y = 3^s2^{k−s}` lies in `⟨2,3⟩`,
  which contains neither `5` nor `−1`; and with `C_r = U` for every `r` the
  group `⟨A,B⟩` has rank 2 whatever `f` is. Replaced by
  `G = ⟨A, B, U/C₁, …, U/C_f⟩`, which contains every `Y` identically.
- **§1.3, the exceptional set.** The claim that the positive-dimensional part of
  the exceptional set in Corvaja–Zannier's Theorem 1 is where `u,v` are
  multiplicatively dependent was false: that set is a union of *translates* of
  subtori, and `(3, 2/3)` lies on `y₁y₂ = 2` while being independent.
  Dependence means lying in a proper *subgroup*. Removed; Corollary 1 stands on
  its own statement. An earlier claim that the exceptional set could carry
  `≍ k` of the relevant pairs was withdrawn at the same time —
  Corollary 1's exceptional set is **finite**.
- **§1.3, the gcd quantity.** Now described as a *generalised* logarithmic gcd,
  a sum of local terms over all places equal to `log gcd(u−1,v−1)` for rational
  integers.
- **Lemma 2.4's remark.** "The hypothesis cannot be dropped" → "The condition
  `π ∤ AB` is **not automatic** for a prime divisor of a single `z_α`". The
  conclusion survives at the exceptional prime: `π | AB` and `π | z_α` force
  `π | A` and `u = 0`, and in the example `Y_{0,1} = 4` with
  `v₃(Y_{0,1}−1) = 1 = v₃(z_{0,1})`.
- **Corollary 6.1.** The `f`-varying case is now explicit
  (`fk − o(fk)` whenever `f⁴ log log k = o(log k)`, with `f = d` covering all
  `kd` states), and the additive error sharpened from `1/k` to `1/(fk) ≤ 1/k`.
  It no longer implies that applications require fixed `d`. The closed form
  `A₀ = 2^E(x_d − x₀)` replaced an ad hoc nonvanishing argument and makes
  `A₀ ≠ 0 ⟺ x_d ≠ x₀` immediate.
- **Remark 6.3.** Now states that the proof needs exact repetitions, with the
  `5 → 1 → 1 → ⋯` witness (exponents `4,2,2,…`, one edit of `(2)^k`,
  `x₁ ≠ x₀`, states of rank one) **and** its caveat that the orbit enters a
  cycle, so it says nothing about distinct-state variants. A former phrase
  claiming two full-rank families could "span the same group" was wrong —
  `⟨4,9,25⟩` is an index-8 *subgroup* of `⟨2,3,5⟩` — and was removed.
- **§4 and §8.** "the degenerate cases `h = 0`, `ℓ = 0` included" → "including
  the cases in which **exactly one** of `h, ℓ` is zero — the zero vector being
  excluded".
- **§4, after (9) and in *Size*.** The displayed monomial contribution is now
  explicitly **before multiplication by `λ_e`**.
- **§7.** The control on `gcd(C_r, AB) = 1` is no longer described as showing
  the hypothesis **sharp**. It shows the *structural lemma* fails without it;
  it bounds no rank, and necessity for the theorem is not claimed.
- **§8, the pigeonhole.** The claim that it *fails* for `L ≤ 250m` was removed:
  the sufficient comparison `(125m/L)·log(L²+1) < log(L+1)` already holds at
  `L = 250m`, because `L²+1 < (L+1)²` strictly.
- **§8, the numerics.** `ε = ½` does **not** force `m = 65536`: the ceiling also
  permits `m = 65552`, `T = 4097`. Earlier figures `m ≈ 1.6×10⁷`,
  `T ≈ 1.2×10⁵`, `𝓡 ≈ 10^{10⁸}` were wrong; the correct ones are `m = 65536`,
  `T = 4096`, `L = 4097²`, `J = 24`, `log₁₀𝓡 ≈ 512949.30`.
- **§8, the `O(1)` sentence.** The claim that `{7,19,49}` is "the only
  obstruction we know to replacing `o(N)` by `O(1)`" was a logical error — a
  deficiency-one family is *consistent* with `O(1)`. Removed, and replaced by
  Remark 8.1, which does establish that no bound uniform in a growing number of
  phases can hold.

### Additions

- **Remark 8.1**, the growing-`f` construction: with `f, k` odd, `k ≥ 3`,
  `A=3, B=2, U=1, D=kf, E=f, i_ν = j_ν = ν−1` and
  `C_ν = 3^{ν−1}2^{kf−ν+1} − 7^ν`, the hypotheses hold while
  `X_{0,ν} = 7^ν`, so the deficiency is at least `f−1`; with `k = 3^{f⁵}` the
  regime condition still holds. (The case `ν = 1` is exactly where `kf` odd is
  needed.)
- **Lemma 2.4** itself, extracted to replace a defective inline argument, and
  `gcd(X_{s,r}, C_r) = g_r` in Lemma 2.1(v).

### Verification at publication

| Item | Result |
|---|---|
| `paper/shifted-rank.tex` → PDF, empty directory, 2 passes | 10 pages, 0 overfull, 0 underfull, 0 undefined references |
| text layer vs the published PDF | **identical, line for line** (627 lines) |
| `verification/verify_shifted_rank.py` | **ALL 44,267 CHECKS PASSED**, exit 0 |

---

## Repository

### 2026-12-13 — initial publication

Repository created as a reproducible companion to the Zenodo preprint. Contains
the published PDF, its LaTeX source, the verifier and its recorded output, a
proof guide, an open-questions list and a literature map. No unpublished
auxiliary results are included.
