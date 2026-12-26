# Work log for PC-90986

The live card marked the question open on 26 December 2026. Haraux, arXiv:2612.22629, Theorem 1 and Remark 3 give the necessary bounds and the question. We read the proposal 8862, Soga 9615 and the proof at 9706. The fixed raw Markdown for 9706 agreed with our local copy. The public issue searches found these preceding contributions. The searches are not exhaustive.

## Argument

* We first considered a parabolic equilibrium with one sign of curvature. A whole family of parallel characteristics then has constant energy flux whenever the velocity on that band is in the direction that incurs zero dissipation relative to the limiting state.
* Piecewise saturated equilibria from 9706 require a different family of graphs. Folding time at multiples of the common cell width keeps one regular label throughout. Both labels are regular close to each mesh point, allowing the pursuit segment to face into the cell.
* The derivative of graph energy has the correct sign because the local energy current is minus the product of slope and velocity. Integrating forward gives the future integral of the adverse velocity with factor two. The signed displacement in the other direction required a separate bound. Reflected points, equal weights across opposite signs and strict concavity within each run give a finite recurrence that controls this part.
* A monotone opposite wave on each graph segment gives a concave primitive and an upper estimate at both ends. At a mesh point where the curvature keeps its sign, a temporal test on a small rectangle and a chord estimate supply the missing lower bound.
* Independent readings revisited the good-label quantifiers, endpoint and null-set issues, the flux sign, and the recurrence. Radius exactly equal to the cell width must be excluded from the pointwise multiplier test. In the continuous proof this is one time slice of measure zero. The pinned dependency links were checked and corrected to include the submission directory.

## Cross-checks

The standard-library test enumerates every nonconstant cyclic sign list through 14 cells. It forms the two translated coefficients independently and tests the strictly positive gap. A constant weight on a long run and a mismatch at a change of sign both fail. A grid with 30 subdivisions per cell checks the periodic reflection argument, including the failure at radius exactly equal to one cell.

As a second way to sum the recurrence, let the cell count be d and take m = 2d²+1. The rational weights z_i = i(m−i) for 1 ≤ i < m give interior coefficients z_i/d² − 2 ≥ 0. This checks the direction and the endpoint terms without computing the sine eigenvector used in the note.

On a same-sign interval of length H, use the collapsing solution with displacement relative to equilibrium equal to the sign times (x−t)₊(H−x−t)₊/2 and with local origin at its left end. The source there is twice the sign in the moving region and zero outside it. Integrate the energy on alternating-slope graphs and independently integrate the future loss over the remaining triangle. After splitting at the triangle edges, every integral uses polynomials of degree at most two and exact rational quadrature. Of 1,710 tests, 735 have positive graph energy. A reversed flux sign fails. These examples check the graph identity even for graphs that intersect the moving region before the band of zero loss.

The proof uses no uniform lower bound on the length of an arc over all input data. It gives no stopping-time estimate uniform as that length tends to zero. The existence of an eventually regular arc for arbitrary bounded data is unresolved here.
