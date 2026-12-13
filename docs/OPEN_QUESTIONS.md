# Open questions

For *Almost full multiplicative rank for shifted products of coprime powers*
([10.5281/zenodo.25156351](https://doi.org/10.5281/zenodo.25156351)).

The three tiers below are kept strictly apart. **Tier A** is proved in the
paper and checked where finite. **Tier B** is open: a precise question whose
answer is not known to the author. **Tier C** is speculation — a direction that
might be worth attempting, with no claim that it works. Nothing in Tier B or C
should be cited as a result, and no unverified research claim from elsewhere is
imported here.

---

## Tier A — established in the paper

| | Statement |
|---|---|
| A1 | Under the hypotheses of Theorem 1.2, `1 − mrk/N ≤ c₀(f⁴ log log k / log k)^{1/22}` with `c₀` absolute, **uniformly** in `A, B, D, E, U` and the `C_r`. |
| A2 | The bound tends to zero **exactly** when `f⁴ log log k = o(log k)`; in that regime the rank is `N − o(N)`. |
| A3 | **Full rank at every finite length is false.** `A = 5, B = 2, k = 3` gives `{7, 19, 49}` with `49 = 7²`, rank 2 of 3. |
| A4 | **No deficiency bound uniform in a growing number of phases exists.** Remark 8.1 constructs admissible data with `X_{0,ν} = 7^ν` for `1 ≤ ν ≤ f`, so the deficiency is at least `f − 1`, while along `k = 3^{f⁵}` the hypothesis `f⁴ log log k = o(log k)` still holds. This is why the theorem is stated *relatively*. |
| A5 | For repeated Collatz words with `x_d ≠ x₀`, Corollary 6.1 gives `fk − o(fk)` for the selected states whenever `f⁴ log log k = o(log k)`; `f = d` covers all `kd` states. |
| A6 | Both Collatz hypotheses are needed. Exact periodicity: the orbit of `5` (exponents `4,2,2,…`, one edit of `(2)^k`, `x₁ ≠ x₀`) has states `5,1,1,…` of rank one. Non-return: the orbit of `1` repeats `(2)` forever with rank `0`. |

## Tier B — open questions

### B1. Can the exponent `1/22` be improved?

`1/22 = 1/(11·2)` comes from `h¹¹ ≪ f²F₀` in §5, which in turn comes from
combining the upper bound (10) with `ℳ ≥ h²/16` at `η = h²/64`. Nothing
suggests `11` is natural. Two sub-questions:

- **B1a.** Is the loss in the Cauchy–Schwarz of Lemma 5.1 avoidable? The step
  discards all information about the *sign pattern* of `P` off the diagonal.
- **B1b.** The *Size* step closes with slack `3TH` (`log|Z| ≤ 5TH` against
  `8TH`), which is not optimised. Does tightening `ε = 8T/m` to roughly
  `6T/m` propagate, and does it reach the exponent or only the constant?

Nothing here suggests the *shape* `(log log k/log k)^c` is right either; it is
an artefact of choosing `m ≍ log k/log log k` to balance `ε` against `𝓡`.

### B2. Is the deficiency bounded for fixed `f`?

A4 rules this out uniformly in growing `f`, and says nothing for fixed `f`. For
`f = 1` — the single-shift family `|U A^u B^v − C|` — the question is open:
**is `N − mrk` bounded, or even eventually `0`?** A3 shows it is not always
`0`, but a single deficiency-one example is *consistent* with `O(1)` and cannot
obstruct it. (An earlier draft wrongly described A3 as obstructing `O(1)`.)

Evidence is weak in both directions: across the 33 admissible parameter sets in
`verification/` the measured deficiency was `0` every time, which is consistent
with `O(1)` and also with `o(N)`.

### B3. Eventual full rank for specific families?

Narrower and perhaps more tractable than B2. For the concrete family
`Xₛ = AˢBᵏ⁻ˢ − 1` with `A, B` fixed and coprime: **is there `k₀(A,B)` beyond
which the rank is exactly `k`?** For `(A,B) = (5,2)` the only deficiency known
to the author is at `k = 3`. A heuristic count of coincidences does not settle
this, and the author has not attempted it seriously.

### B4. How far can the hypotheses be relaxed?

Each hypothesis of Theorem 1.2 is used somewhere identifiable
(see [`PROOF_GUIDE.md`](PROOF_GUIDE.md) §2), but **used** is not **necessary**:

- `gcd(C_r, AB) = 1` — dropping it breaks Lemma 2.1(iv) at once, but the
  verifier's control bounds no rank, and necessity for the *conclusion* is not
  claimed. Is there a counterexample to the conclusion without it?
- `|C_r| ≤ Q²` — the exponent 2 enters only through `log|C_r| ≤ 2H/k`. What is
  the true admissible growth?
- the **same strict order** on the offsets `i_r` and `j_r` — this is what makes
  `u` increase while `v` decreases, i.e. Lemma 2.1(vi). Interleaved orders
  break the determinant argument. Is the theorem false for them, or does
  another argument cover them?
- `k ≥ 4m` in Lemma 4.1 — this is used only for the `Q^{4mT}` factor in *Size*.

### B5. Stability under sparse interruptions of periodicity

Corollary 6.1 needs the repetitions **exact**: the identity `A₀ = 2^E(x_d−x₀)`
has no approximate form, and A6 shows a single edited letter can collapse the
rank to one. But the `5 → 1 → 1 → ⋯` witness enters a cycle immediately, so it
says nothing about variants restricted to **distinct** states.

**Open:** if a trajectory realises `k` copies of `w` with `o(k)` letters
altered, and all `kd` states are distinct, is the rank still `kd − o(kd)`? Note
that the ranks of the unbroken runs do **not** simply add: distinct full-rank
families can span overlapping groups, so `{2,3}` and `{4,9}` have ranks 2 and 2
but union of rank 2.

### B6. Distinct or private prime divisors

The theorem bounds a **rank**, which is weaker than exhibiting primes. Since
`ω(∏_α X_α) ≥ mrk(X_α)`, A1 gives `N − o(N)` distinct primes in the product.
It does **not** give each `X_α` a *private* prime — one dividing it and no
other member. **Open:** do `N − o(N)` of the `X_α` carry a private prime? This
is the form an application to prime-density questions would want, and the
present method does not reach it.

### B7. Broader affine recurrences

Theorem 1.2 is **not** a statement about arbitrary affine recurrences, and the
paper claims none. The array it treats is rigid: two coprime bases, one
increasing and one decreasing exponent, bounded shifts prime to `AB`.
**Open:** what is the widest class of `x_{n+1} = (a x_n + b)/c` style
recurrences for which an analogous `N − o(N)` holds? Lemma 2.1(vi) is the
obstruction to naive generalisation — it needs two valuations moving in
opposite directions, which a single-base recurrence does not supply.

## Tier C — speculative directions

Offered as directions only. **None of these has been attempted to a
conclusion, and none should be cited.**

- **C1.** Replace the auxiliary polynomial by a determinant/Siegel-lemma
  construction, where the separation condition might be traded for a rank
  condition on a matrix of valuations. Whether this gains anything over the
  bounded alphabet is unclear.
- **C2.** The projection argument discards the off-diagonal *signs* of `P`.
  A positivity or entropy argument that retained them might improve B1a.
- **C3.** Corvaja–Zannier's Corollary 1 gives, for *fixed* data, far more than
  the Gram matrix uses: all but finitely many pairs have small gcd. A hybrid —
  non-uniform input for fixed data, the uniform argument elsewhere — might give
  a better exponent in the fixed-data case at the cost of effectivity.
- **C4.** For B6, a large-sieve or Turán-type argument over the primes dividing
  the array might separate "many distinct primes" from "many private primes".
- **C5.** For B3, the deficiency is governed by how often a shifted product is a
  perfect power or a product of earlier ones. An `S`-unit equation count might
  bound the number of such coincidences for fixed `(A,B)`, which would address
  B3 but not B2.

---

## What would be most useful

In rough order of value to this work:

1. **An error in Lemma 4.1.** The forbidden-line enumeration is where an
   omission would be invisible; see [`PROOF_GUIDE.md`](PROOF_GUIDE.md) §6.
2. **A reference that already implies Theorem 1.2**, in whole or for fixed
   data. [`LITERATURE.md`](LITERATURE.md) records what the author checked and
   why those results fall short; a pointer that defeats that reasoning is more
   valuable than an extension.
3. **A second deficiency example** beyond `{7, 19, 49}` — especially one with
   deficiency growing in `k` at fixed `f`, which would settle B2.
4. **Any improvement to `1/22`**, however small, since nothing is known about
   the true exponent.

Please open a GitHub Issue; see [`../CONTRIBUTING.md`](../CONTRIBUTING.md).
