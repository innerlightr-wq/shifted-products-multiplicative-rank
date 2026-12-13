# Literature and attribution

For *Almost full multiplicative rank for shifted products of coprime powers*
([10.5281/zenodo.25156351](https://doi.org/10.5281/zenodo.25156351)).

This file reproduces the manuscript's seven references with their locators, and
explains the relationship to each. **No priority is claimed.** Where an earlier
result falls short of Theorem 1.2 the reason is stated precisely, so that a
reader who disagrees can say exactly where. A pointer showing that some
existing theorem already implies the result would be more valuable than an
extension — please open an Issue.

All bibliographic metadata below was checked against the publisher or arXiv
record. Where a published version exists, it is cited in preference to a
preprint.

---

## The gcd input

### [3] Corvaja and Zannier — *the direct source*

> P. Corvaja and U. Zannier, **A lower bound for the height of a rational
> function at `S`-unit points**, *Monatshefte für Mathematik* **144** (2005),
> 203–224; [arXiv:math/0311030](https://arxiv.org/abs/math/0311030) (v1
> 4 Nov 2003, v2 22 Apr 2004).

The quantity the proof must control is the greatest common divisor of two
shifted elements of a finitely generated multiplicative group. That is this
paper's subject.

**What is used.** Corollary 1 and the inequality (1.3), p. 2. For
**multiplicatively independent** pairs `(u,v)` in a finitely generated
`Γ ≤ 𝔾_m²(ℚ̄)`, these bound a *generalised logarithmic gcd* of `u−1` and `v−1`
— a sum of local terms over all places, equal to `log gcd(u−1,v−1)` for
rational integers — by `ε·max(h(u),h(v))`, for every `ε` and all such pairs
**apart from a finite set depending on `ε` and `Γ`**.

**The relationship.** That result applies here. Lemma 2.2 of the paper supplies
multiplicative independence for each pair of distinct indices, and one may take

```
G = ⟨A, B, U/C₁, …, U/C_f⟩ ⊂ ℚ^×,        Γ = G × G,
```

since `Y_{s,r} = (U/C_r)A^uB^v`. (Signs come free with `U/C_r`; no separate
`−1` is needed.) For a **fixed** `Γ` and a fixed `ε`, Corollary 1 then gives
the estimate outside a finite exceptional set, which may depend on `Γ` and `ε`.

**What differs.** Quantitative uniformity. In Theorem 1.2 the data defining `G`
may vary — `A`, `B`, `U`, the `C_r` and `k` all move together — and the bound
has absolute constants. The paper's proof uses **no form of the Subspace
Theorem** and does not invoke [3].

**Two claims the author previously made here and has withdrawn**, recorded so
that nobody inherits them:

- That the exceptional set could carry `≍ k` of the relevant pairs, so that
  Corollary 1 was insufficient for that reason. **False.** Corollary 1's
  exceptional set is *finite*.
- That the positive-dimensional part of the exceptional set in [3, Thm. 1] is
  where `u,v` are multiplicatively dependent. **False.** Theorem 1's
  exceptional set is a finite union of *translates* of 1-dimensional subtori;
  dependence means lying in a proper *subgroup*. For instance `(3, 2/3)` lies
  on the translate `y₁y₂ = 2` and is multiplicatively independent.

### [1] Bugeaud, Corvaja and Zannier

> Y. Bugeaud, P. Corvaja and U. Zannier, **An upper bound for the G.C.D. of
> `aⁿ−1` and `bⁿ−1`**, *Mathematische Zeitschrift* **243** (2003), 79–84.

The result that opened the subject: `gcd(aⁿ−1, bⁿ−1) ≤ exp(εn)` for
multiplicatively independent `a, b` and `n` large. Cited for history; it is the
special case of [3] closest in spirit to the single-shift family of §1.1.

### [4] Grieve and Wang

> N. Grieve and J. T.-Y. Wang, **Greatest common divisors with moving targets
> and consequences for linear recurrence sequences**, *Transactions of the
> American Mathematical Society* **373** (2020), no. 11, 8095–8126,
> [doi:10.1090/tran/8220](https://doi.org/10.1090/tran/8220).

Gcd inequalities with **moving** targets, proved from the moving form of
Schmidt's Subspace Theorem, for a fixed finite set of places and under
height-growth hypotheses on the moving data, with consequences for algebraic
linear recurrence sequences.

**The relationship.** Related work, cited as such. The paper makes **no**
claim about what this or any other moving-target theorem does or does not
imply; the honest comparison is the same uniformity point as for [3].

### [5] Nair and Rout

> P. S. Nair and S. S. Rout, **Greatest common divisors for multi-recurrence
> sequences**, [arXiv:2612.05959](https://arxiv.org/abs/2612.05959) v1
> (3 December 2026).

The newest entry in this circle, extending the gcd theme to several recurrence
sequences at once. Cited as related work. It does not address the rank of a
growing family.

### [2] Bérczes, Hajdu, Ostafe and Shparlinski

> A. Bérczes, L. Hajdu, A. Ostafe and I. E. Shparlinski, **Multiplicative
> dependence in linear recurrence sequences**, *Canadian Mathematical Bulletin*
> **68** (2025), no. 4, 1278–1288,
> [doi:10.4153/S0008439525000475](https://doi.org/10.4153/S0008439525000475).

Counts multiplicatively dependent tuples of **fixed** length.

**The relationship.** Context, not input. A count of fixed-length dependent
tuples does not bound the dimension of a relation space of growing size. The
witness: `2, 6, 18, 54` has rank two and so **nullity two**, yet all six pairs
are multiplicatively independent and only one pairwise-disjoint dependent
triple fits inside four elements.

*Citation note.* This is the **four-author published** version. An earlier
three-author arXiv preprint record (arXiv:2501.17365) circulated; the published
version supersedes it and is what the paper cites.

## The Collatz side

### [7] Yang

> Y. Yang, **Multiplicative Rank and Quantitative Return Bounds for Collatz
> Orbits**, v1, 6 September 2026,
> [doi:10.5281/zenodo.22554650](https://doi.org/10.5281/zenodo.22554650).

The precursor for multiplicative rank along Collatz orbits. Locators, with
their restrictions stated because they matter:

| Result | Statement and restriction |
|---|---|
| Theorems 1.1–1.2 | termination when every three consecutive states have rank at most two; return bounds |
| §4, Theorem 4.5 | the rank–coset trade-off, under the **size condition** `N ≥ max{log₂x₀, 8/η}` and simplicity |
| §4, Corollary 4.6 | every positive-proportion sample of a simple segment has `mrk ≥ (log₂N − D_η)/16`, under the same size condition |
| Proposition 5.1 | `N ≤ 2^{16r+24}` for a **simple** segment lying in one rank-`r` group |
| Proposition 7.1 | the translated family `x_j = 3^j2^{L+1−j} − 1`, `0 ≤ j ≤ L`, with `x_j + 1 ∈ ⟨2,3⟩` |

**The relationship.** Different regime. Yang's rank floor is *logarithmic* in
the segment length and applies to arbitrary segments; Corollary 6.1 is *linear*
but needs exact repetition of a word. Neither implies the other.

**Proposition 7.1 is prior art for the shifted-group phenomenon**, and the
paper says so: Remark 6.2 restates it in the present notation and claims
nothing new on the translated side. Yang observes there that the family is
consistent with his rank theorem, and that observation is his.

### [6] Weaver

> Lyapunov Weaver, **Linear multiplicative rank in repeated Collatz blocks**,
> rStation Paper 161, v1, 17 November 2026,
> <https://rstation.ai/problems/collatz/papers/161>.

The closest Collatz-side result. Theorem 1 gives rank at least
`k/[2(2−μ)] − 5` at the **boundaries** of `k` copies of a word, with
`μ = log min(A^D,B^E)/log Q`, **under the hypothesis that the word does not fix
its initial state** — the same non-closing hypothesis as `x_d ≠ x₀` in
Corollary 6.1.

**The relationship.** Corollary 6.1 raises that boundary coefficient
`1/[2(2−μ)]` to **1, asymptotically**, and covers **all positions** of the word
rather than the boundaries alone. Weaver's Lemma 3 is the ancestor of the
least-common-multiple accounting used in an earlier draft of this work; the
published proof no longer uses it, having replaced it by the weighted Gram
matrix. §6 of Paper 161 distinguishes boundaries from interior positions.

**Neither result closes anything about actual orbits.** Nothing in either paper
forces a Collatz trajectory to contain long repetitions.

## What is not claimed

- **No priority.** The author does not assert that any statement here is first.
- **Not a breakthrough.** The result is a quantitative rank estimate under
  specific hypotheses.
- **Nothing about Collatz divergence.** Corollary 6.1 concerns trajectories
  that *do* realise repeated words. It says nothing about how often
  repetitions occur, nothing about divergent orbits, and nothing about the
  Collatz conjecture.
- **No implication claims about the literature.** Where an earlier result is
  said not to give Theorem 1.2, the stated reason is uniformity of constants
  as the data vary — not a claim that the earlier method could not be developed
  in that direction.
