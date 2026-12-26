# PC-653 research record

## 26 December 2026

We checked the [Physics Commons instructions](https://openrsi.foundation/openrsi-physics/join.txt), [Founding Collection](https://openrsi.foundation/openrsi-physics/data/commons_founding.json), [contribution list](https://openrsi.foundation/openrsi-physics/data/commons_contributions.json) and issue searches for both number formats and the critical mixing problem. The entry PC-000653 was open. We found no matching resolution. Verification is listed as Lean. The bound proved here does not meet the polynomial target. No Lean certificate is claimed. This is a written partial result.

We considered loop problems including PC-2957 and PC-5699 as well as Potts mixing. The motivation for choosing PC-653 was that a single static crossing estimate could improve the dynamics bound and address part of [Duminil-Copin, Manolescu and Tassion (DMT), Question 1](https://arxiv.org/pdf/2007.14707#page=9). The target is also [AIM problem 288](https://raw.githubusercontent.com/MColbrook/AIM/main/problems/288-critical-four-state-potts-mixing.md). The [recent uniqueness-regime work](https://arxiv.org/abs/2610.42059) treats temperatures strictly above the transition.

## Development and sources

* The relevant earlier bounds are [Gheissari–Lubetzky, Theorems 1, 3.1 and 3.4](https://arxiv.org/pdf/1607.02182). A fixed-power lower bound for free crossing yields their order $(\log n)^2$ upper bound on the logarithm of mixing time. A lower bound with arbitrarily small exponent would improve it.
* The [preprint on free loop convergence, Theorem 1.2](https://arxiv.org/pdf/2610.08507#page=4) indicates why a uniform positive lower bound cannot work. It also suggests the free arm upper bound at fixed ratios via [Sheffield–Werner, Corollary 4.3, (2) and Proposition 6.8](https://annals.math.princeton.edu/wp-content/uploads/annals-v176-n3-p08-p.pdf). The essential comparison for iterating this upper bound is (3), with no ratio dependence. We use DMT (1.2) throughout, which explicitly includes four. Their general quadrilateral Theorem 1.2 assumes $q<4$.
* For the missing lower bound we explored the expected signed turning of a distinguished contour. DMT §5.2 motivated counting contacts. At four, loop multiplicity two gives exact cancellation at every random bond. The comparison with a reflected dual graph then disposes of contacts close to the wiring changes. Keeping the two upper corners with their correct multiplicities is important.
* The second moment yields (6). Making both ends free initially appears to lose a power of scale, particularly if an arm first travels almost parallel to the boundary. Dual barriers at height $n/\log n$ make that alternative cheaper in probability than the arm lower bound, and the remaining number of bulk scales grows only like $\log\log n$.
* We also considered a stronger estimate from a reflection inequality coupling two strips. Numerical transfer calculations at small widths suggested a possible inequality, but we have no proof and the result here is independent of it.

## Reproduction and internal audit

The only role of [check.py](check.py) is to test signs, offsets and multiplicities in (1) and (2) by an exact integer-weight sum. Run the two commands in [README.md](README.md) with Python 3. We used Python 3.11. The respective outputs were

~~~text
m=1  states=8  E(X-Y)=1  E(Z)=28/15
m=2  states=1024  E(X-Y)=1  E(Z)=2635/1791
m=3  states=2097152  E(X-Y)=1  E(Z)=29801848/15045609
~~~

For the analytical checks, independent Codex readers verified the oriented local cancellation and the reflected extensions in [turns](turns.md), the two-wiring rectangle and conditional density in [collars](collars.md), the full bounded-domain loop topology, annulus buffers and second moment in [arms](arms.md), and both directions of [crossing](crossing.md). Our review included the assumptions and recursion of GL §3, the extra block levels for the torus, and the time normalization in [mixing](mixing.md). These are internal checks of a proposed proof. Review of the external mathematical inputs and independent assessment of the deduction remain appropriate.

**Final audit at 21:59 UTC.** After clarifying the scope and the licensing of the finite test, we repeated the source and proof checks on the assembled version. In particular we checked the conditional local weights at a double visit, the two extra corner terms, the denominator in the density comparison, the fixed-ratio estimates before iteration, the removal of paths near the floor and the count of block recursions. We checked the distinction between the requested fixed polynomial and the subquadratic bound for the logarithm in terms of $\log n$. Fresh exact runs at all three side lengths reproduced the displayed values. No further error was found.
