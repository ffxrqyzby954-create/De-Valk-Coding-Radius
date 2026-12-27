# One-sided windows and the coding radius of a one-dependent process

**Zhouding Liu** · Independent researcher · 27 December 2026

[Paper](Coding_Radius.pdf) · [LaTeX source](Coding_Radius.tex) · [Finite checks](check_radius.py)

AI-assisted research preprint. It has not undergone independent peer review.

## De Valk’s Question 26

[De Valk (1994), p. 23](https://ir.cwi.nl/pub/13206/13206D.pdf) asked about representations using independent inputs from site i through site i+Kᵢ. Both the finite bound and the function may vary from site to site. [Spinka (2020), Section 1.2](https://arxiv.org/pdf/1901.00123#page=4) discusses two-sided finitary codings and gives an 8/r tail bound on the line for one-dependent processes in his countable output setting.

## Results

For each fixed k ≥ 2, the paper gives a stationary one-dependent process with uniform real marginals, k-wise independence and full support.

- No one-sided coding works, even with an almost surely finite random stopping time at each site.
- In any two-sided finitary coding every interval of 4r+4 sites almost surely contains a site with coding radius exceeding r, for each r ≥ k.
- The optimal stationary coding tail has order 1/r. The upper bound uses independent priorities and recursive conditional sampling.

The lower bound uses a repeated [CHSH](https://doi.org/10.1103/PhysRevLett.23.880) test on the digits assigned to one interval. Infinite repetition yields mutual singularity through approximation by rectangles in the independent input spaces.

**Scope.** The counterexample has real-valued outputs. At each fixed radius there is a separate finite-alphabet example giving a lower bound of order 1/r for approximation by a local rule. Its alphabet grows with the tested radius.

## Verification

With TeX Live and Python 3 run

~~~sh
pdflatex -halt-on-error Coding_Radius.tex
pdflatex -halt-on-error Coding_Radius.tex
python3 check_radius.py
~~~

The checks cover 1,936 biased setting and answer table combinations, 972 uniform projections, 20 interior cuts, 46,233 priority orders and 10,000 input partitions. The singularity and infinite-volume arguments are in the proof.

**MSC 2020** 60G10, 37A35, 60G07, 60E15

**Keywords** de Valk, one-dependence, finitary factor, factor of iid, block factor, coding radius, directional coding, CHSH inequality, finite dependence.
