# Contributing

This repository accompanies an **unrefereed preprint**. Mathematical scrutiny
is the point of it. Corrections are more welcome than praise, and a
demonstration that the result is already known is more welcome than an
extension.

Please open a [GitHub
Issue](https://github.com/innerlightr-wq/shifted-products-multiplicative-rank/issues).

---

## Reporting a mathematical error

The useful unit is **one identified step**. Please give:

1. **Where** — the section, lemma or equation number from the published PDF
   (`paper/shifted-rank.pdf`, 10 pages). Equation numbers `(1)`–`(12)` are
   stable.
2. **What** — the claim you believe is wrong, quoted.
3. **Why** — a counterexample with explicit numbers if you have one, or the
   step of the reasoning that does not follow.
4. **How far it reaches**, if you can tell: whether the defect is local to a
   lemma, or whether it touches Theorem 1.2 or the exponent `1/22`.

A counterexample with concrete integers is the strongest form. Every correction
recorded in [`CHANGELOG.md`](CHANGELOG.md) came with one, and each is now a
regression test.

### Where scrutiny is most likely to pay

Named in §8 of the paper and expanded in
[`docs/PROOF_GUIDE.md`](docs/PROOF_GUIDE.md):

- **The forbidden-line enumeration in Lemma 4.1.** Every failure of the
  separation must land on a line already counted, including the cases where
  exactly one of `h, ℓ` is zero. The count `(2T+1)^{2m}(2J+1)` is where an
  omission would be **invisible** — nothing downstream would complain.
- **The nonvanishing of `F(Y₁,…,Y_{2m})`.** This rests entirely on the
  `v_p`-separation exceeding `J = ⌊log₂L⌋`, which is exactly what the
  coefficient alphabet `{0,…,L}` permits. The integrality of `v_p(λ_e)` is
  doing real work here.
- **The monomial-ideal step**, which gives divisibility by the *product* of the
  pair gcds. Standard, but the step a referee is most likely to want written
  out.

[`docs/OPEN_QUESTIONS.md`](docs/OPEN_QUESTIONS.md) lists what is settled, what
is open and what is speculation, kept strictly apart.

## A reference that supersedes a claim

If an existing theorem already gives Theorem 1.2 — in whole, or for fixed data
— that is the single most valuable thing anyone could report.
[`docs/LITERATURE.md`](docs/LITERATURE.md) records every reference the author
checked and the precise reason each was judged insufficient, including two
claims about Corvaja–Zannier that the author has already withdrawn. Please give
the exact statement and locator; "see [X]" is hard to act on.

**No priority is claimed for anything here**, so no attribution dispute is
needed to make this point.

## Reporting a verification failure

Run `verification/run_all.sh`. If a check fails, the script names the failing
label and exits non-zero. Please include:

- the failing label, verbatim;
- `python3 --version`;
- your operating system.

The script is standard-library-only, uses exact integers and `fractions`
throughout, and seeds its factoriser with a fixed constant, so results should
be identical across machines. A platform-dependent failure is itself a bug
worth reporting.

Please note what the checks **do not** do: they are finite identities and
inequalities, and they establish no asymptotic statement. A passing run is not
evidence for the theorem. See [`verification/README.md`](verification/README.md).

## Pull requests

Issues are preferred for mathematics — a defect needs discussion before a
patch. Pull requests are welcome for:

- typographical and LaTeX fixes that do not change any statement;
- additional verification checks, with a comment saying what each asserts;
- documentation clarifications.

Two constraints on anything touching `paper/`:

- **`paper/shifted-rank.pdf` must not be modified.** It is the published Zenodo
  file, preserved byte-for-byte; its checksums are in
  [`CHECKSUMS.txt`](CHECKSUMS.txt) and in [`CHANGELOG.md`](CHANGELOG.md).
- **A change to `paper/shifted-rank.tex` that alters a mathematical statement
  will not be merged silently.** The source is kept in agreement with the
  published PDF. A substantive correction means a new Zenodo version, which is
  the author's decision; such changes will be tracked in an Issue first.

## What this repository will not host

- Unpublished auxiliary results or research notes.
- Third-party manuscripts or copyrighted PDFs.
- Claims that the result resolves, or bears on, the Collatz conjecture. It does
  not.

## Licence and attribution

Contributions are accepted under [CC BY 4.0](LICENSE), matching the Zenodo
deposit. Contributors are credited in the Issue or commit history. A
contribution that materially changes the mathematics would be acknowledged in
the manuscript itself, by agreement.

## AI assistance

The manuscript discloses substantial assistance from ChatGPT and Claude in its
§9, and the README repeats it. Contributors are welcome to use whatever tools
they like; please just say so if an AI system produced a counterexample or an
argument you are reporting, so it can be attributed the same way.
