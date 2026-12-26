# Research and audit record

## Motivation and sources, 26 December 2026

[PC-13635](https://openrsi.foundation/openrsi-physics/commons/p/PC-013635/) uses expert verification. The supplied catalogue and [Kuna, Lebowitz and Speer, §7 question 5](https://arxiv.org/pdf/math-ph/0612075#page=21) ask for finite-range realization criteria. We addressed the binary lattice version. We selected it because exact membership is different from deciding whether **some** choice of marginals can obey a list of forbidden pairs. A complete rational table that works independently of the unknown global configuration bridges these questions.

* [Goldstein, Kuna, Lebowitz and Speer](https://arxiv.org/abs/1508.04448) study extending finite-volume distributions. [Wang and Navascués](https://arxiv.org/abs/1703.05640) solve important short-range cases and show large-alphabet obstructions. Their [proof of Theorem 5](https://arxiv.org/pdf/1703.05640#page=14) gives the formulation of Berger's tiling theorem we use. Their [Theorem 6](https://arxiv.org/pdf/1703.05640#page=14) gives non-semialgebraicity at alphabet size 2947. We use this last result for the direct geometric projection proof. The quadratic-curve proof gives an independent route.
* The live Physics Commons issue search returned [Kuang, contribution 7530](https://github.com/OpenRSI-Foundation/physics-commons/issues/7530), addressing relative interiors on forbidden-pair faces and the nearest-neighbor decay question. Our inputs use longer ranges and several additional equalities in the data.
* The fixed-range argument uses [Durand, Romashchenko and Shen, Theorem 1](https://arxiv.org/pdf/1003.3103#page=1). Their projection is constant on columns and implements every effectively closed one-dimensional subshift. The two copies, binary diagonal equation, visible roles and conditional spacing rules in these proofs are additional constructions.

## Development

First we represented large alphabets by the gaps between occupied sites. Sums of adjacent differences recover successive symbols consistently up to reversal. To turn this into exact membership we expanded the local equations into terms and represented zero sums by flows. Conditioning on two term vertices reveals a prescribed divergence at each, with a constant number of completions. This allows global inconsistency to be tested with a locally computed full vector.

Randomizing the gaps and adding independent row shifts yields pair decay. To keep the range fixed, the two marker observations force a frequency by its first two moments. Finally a column bit controlling a spacing allows data with identical finite observations to arise from periodic or from genuinely varying spacings. Enforcing a count bound for a number of scales set by a computation makes the two directions of the decay problem separately inaccessible to complete enumeration.

## Verification

Run **python3 -IB check.py**. The assertions use exact finite arithmetic. We checked all four-variable projections of five ternary variables at fixed total, all complete graph flows on four vertices over the three-element field and on five vertices over the two-element field, and all two-vertex observations of those flows. For seven phases per coordinate and two letters per phase we enumerated all legal horizontal joints, 3,136 horizontal triple tests and 153,664 two-ended vertical comparisons. The additional tests enumerate diagonal antiderivatives through period 23 and 672 cyclic spacing templates. See [check.txt](check.txt). These examples do not implement a universal simulator or enumerate the large rational vectors in the reduction.

A review of the two opposite horizontal switches identified a wording error. Reversing each individual arrow and changing the phase step to its negative proves the second case. Reversing the list alone would preserve the type of switch. We corrected the argument and repeated the full review.

Final audit after edits, no outstanding finding.

1. Verified the applicability of the tiling and simulation theorems, and that hidden variables and terms enforce the exact local relations. The graph remaining after any two observations is connected. The proposed tables are effective even when no global tiling exists.
2. Checked spacing exclusions, uniqueness of the step matching, both switches, each diagonal comparison, the two orientations and the distance bound for every specified pair. Verified that no site at a different column difference can contribute to the inspected windows.
3. Rechecked the translation averages with the random interval length, the probability of an occupied origin and the recentering identity. Checked the simple pole for each residue and the uniform binomial bound in the vertical direction, including bounded omitted columns and the negative horizontal tail.
4. Checked that the fixed-rule subshifts are effectively closed including sequences with zero or one marker. The diagonal constraint forces equal frequencies, and the two observed moments prevent mixing different frequencies. At fixed range the tables have at most quadratic dependence on the reciprocal gap.
5. For the promise theorem, checked the equality of all the finite statistics for sufficiently large gaps and the constraints that hold in **every** possible extension. Rechecked the renewal sums conditional on endpoint column bits and the independent-period variant conditional on the template. Both parity reductions use the same fixed local rule.
6. Rechecked the finite-volume compactness criterion for ordinary realizability, closure before the geometric slice for the decay variant, the independent-plane extension, the statement of fixed versus variable range and the rational conversion to $g$.

Independent readings covered the four base proofs and both fixed-rule extensions. The task specifies no machine checker.
