# Zeros and ones of A309019 − A002487: proof of Beck's conjectures

Haobo Ma (ChronoAI Pte Ltd, Singapore), then Wenlin Zhang (National University
of Singapore; ChronoAI Pte Ltd, Singapore). CC BY 4.0.

## Results and attribution

The exact posing locators are George Beck's COMMENTS of March 26, 2022
in [OEIS A209721](https://oeis.org/A209721/internal) and
[OEIS A070875](https://oeis.org/A070875/internal).
For `D(t)=A309019(t)-A002487(t)`, indexed from zero, the written proofs give
`D(t)>=0`, with zero indices exactly `0, 2^j, 3*2^j` and one indices
exactly `5*2^j, 7*2^j`, for nonnegative `j`.

For the list `L_j=D(j+2)`, indexed by `j>=0` with positions numbered from
one, the zero positions are `A209721(n)-2`, `n>=1`, and the one positions
are `A070875(r)-1`, `r>=0`. These explicit conventions distinguish sequence
indices from list positions in the source comments.

The complete rectangle theorem and graph proof of Ma and Zhang, version 2,
November 3, 2026, DOI `10.5281/zenodo.23903301`, are retained. They give
`T(n,k)=b(n)+b(k)-2` for all positive `n,k`, with
`b(2m+1)=2^(m+1)` and `b(2m+2)=3*2^m`. Andrew's Math Stack Exchange answer
4995628, November 8, 2024, gives an earlier four-column proof outline.

Further written corollaries prove all four A309019–A309022 product
recurrences from one coefficient identity, the October 11, 2020 A209724
divisor-minimality conjecture, and the corrected bisection
`A153972(r)=A209724(2*r-1)` for `r>=1`. The shifted formula in A153972
instead gives `10=8` at its first admissible index. The stable note ID is
`hardin-barker-a209723-edge-differences`, revision 6.

The divisor proof completes Kevin Ryde's October 15–16, 2020 factor-pair
strategy in the [A209724 discussion](https://oeis.org/history?seq=A209724),
with Enric Reverter i Bigas's October 2020 shifted-factor observations in
[A338026](https://oeis.org/A338026/internal). The same substitution proves
that the A338026 maximum branch is infinite, increasing, composite, and
has no powers of two after its initial 8. The zero/one comparison also
proves Zabolotskiy's March 26, 2022 observation that the indices of `U=4`
and `V=3` coincide with the one indices of `U-V`.
An integer at least 4 has an integer predecessor in the divisor rule
exactly when it is composite and not a power of two; 6 is its unique
stationary value. These statements also have written proofs.

The unsigned coefficient recurrences are specializations of Anders,
Dennison, Reznick and Weber (2011), Section 1, equations (1.4), (1.6),
(1.8), [arXiv:1102.5355](https://arxiv.org/abs/1102.5355); Gutkovskiy's
2019 entries already state all four specialized recurrences. These are
credited identities, not claims of priority. The weighted identity has
a direct proof in the note.

## Build

The only LaTeX input is `note.tex`; the bibliography is embedded.
Use Tectonic **0.17.0**:

```sh
tectonic --untrusted note.tex
```

Alternatively use a standard LaTeX installation with Latin Modern,
`geometry`, `amsmath`, `amssymb`, `amsthm`, `booktabs`, `tabularx`,
`longtable` and `hyperref`:

```sh
pdflatex -interaction=nonstopmode -halt-on-error note.tex
pdflatex -interaction=nonstopmode -halt-on-error note.tex
```

No BibTeX pass or external figures are required.

## Exact finite checks

Python 3.8 or later and its standard library suffice. Run from the extracted
source directory:

```sh
python3 verify.py --data data --output arrays-verification.json
python3 verify_extended.py > extended-verification.json
python3 verify_uplift.py > uplift-verification.json
```

- `verify.py` is unchanged from the cited version-2 program. It checks all
  81 local assignments, row-pair graphs through width 6, components through
  width 12, walks through length 60 (210 for widths 3 and 5), direct array
  enumerations, and the recurrence, generating functions, triangle count and
  diagonal formulas. It compares 210 A209723 and 1512 A209727 table values.
- `verify_extended.py` checks the graph decomposition and counts for widths
  2–12 and lengths 1–210, 210 values each of A209721 and A209723, product
  coefficients through degree 512, and equality indices through 16384.
  It checks the divisor formula through index 210 and directly searches
  the divisor minima through index 16.
- `verify_uplift.py` checks nonnegativity and the complete zero and one sets
  through index 262144, including the stated position shifts. Independent
  truncated products and recurrences agree through degree 1024 for six
  parameter triples, including all four OEIS sign patterns. The included
  OEIS prefixes and corrected bisection through index 210 also agree.
  The `U=4` and `V=3` index sets agree through index 262144. Successor
  properties are checked for preceding values 8–1000, and factor-pair
  maximization reproduces all 35 displayed terms of A338026.

The universal results have complete written proofs in the note; the Python
programs supply the finite checks specified by their JSON outputs.

## Lean declarations

The declaration `result` in the
[three-column file](https://github.com/the-omega-institute/trureturing/blob/074df09ddbbef1843ddb383577bfaa827f753e36/D5/S3/Combinatorics/Graph/Pressure/HardinBarkerA209721EdgeDifferences.lean)
states the A209721 recurrence from index 4, existence of its zero-constant
source series, and its denominator identity. In the
[five-column file](https://github.com/the-omega-institute/trureturing/blob/074df09ddbbef1843ddb383577bfaa827f753e36/D5/S3/Combinatorics/Graph/Pressure/HardinBarkerA209723EdgeDifferences.lean),
`result` also states the two positive-index parity formulas for A209723.
Both counts use signed integer differences and divide the literal labelled
array count by four. The all-width theorem, zero and one sets, product
family, divisor minimum and corrected bisection have the written proofs
in `note.tex`.

## Files and licenses

`MANIFEST.json` identifies the exact scientific source members by SHA-256.
`reproduction.json` records the main-source and PDF identities, versions and
commands. The note and original programs use CC BY 4.0; numeric OEIS data
retain CC BY-SA 4.0 with attribution to their named contributors and the
OEIS Foundation. `data/product-prefixes.json` includes source URLs and
entry revisions. See `LICENSE.txt`.
