# Non-semialgebraicity already at a fixed range

There is a finite $R_*$ such that for every $R\ge R_*$ the set of realizable binary pair data on $\mathbb Z^2$ is not semialgebraic. This holds even on one fixed rational density slice. It also holds with the requirement $p(w)\to\rho^2$ at infinity. Here $p(w)$ is the joint occupation probability at separation $w$.

## 1. A linear image of a slice

Let $T$ be an arbitrary finite alphabet. Take $M=7$, and use as symbols the pairs of a phase in $(\mathbb Z/M)^2$ and a letter in $T$. Use [the binary encoding](binary.md) with no extra restrictions on letters. Set $R_*=10MB$ as there and take $R\ge R_*$. Work at density $1/B$ and impose the linear tests (1 and 2 of [binary §1](binary.md#1-displacements-and-tests)), with the additional restriction that **all noises in (2) there are zero**. This only sets more probabilities to zero.

For letters $c,d\in T$ take as horizontal output
$$
      B\!\!\!\sum_{\substack{a=(k,c),\,b=(k+h,d)\\ k\in\Gamma}}
                         p(B+d_b-d_a,0).
$$
Use the analogous vertical output with $v$ and $p(d_b-d_a,1)$. These are linear in the input. We claim the image of this slice is **exactly** the set of translation-invariant nearest-neighbor marginals on $T$.

Indeed, given a translation-invariant $T$-array, assign the phases using a uniform offset, independently. Use (6) of [binary §4](binary.md#4-checking-the-tests-in-the-forward-direction) with $S_i=Bi,T_j=0$, shifting the result horizontally by a uniform offset modulo $B$. The same stationarity and single-occupied-site argument as in [decision §2](decision.md#2-a-stationary-realization-when-tileable) gives the density and the desired output. Each ordered arrow is read uniquely within the corresponding window.

Conversely, given a realizing binary process on this slice, condition on an occupied origin and decode the logical grid as in [binary §§2–3](binary.md#2-geometry-and-horizontal-orientation). This rooted grid has translation-invariant symbol law. To see it, for either logical positive step, move the root to its indicated neighbor and recenter the binary configuration. This preserves the conditional distribution because the map on occupied sites is an equivariant bijection. Explicitly, sum the unconditioned expectations with indicator of occupancy at zero over possible displacement vectors of that step. Shift each term to its destination by translation invariance. The incoming indicators then sum to the occupancy indicator there. The same argument applies with restriction to one of the two orientations.

On the direct orientation, each physical east or north pair records the positive logical step from the root. On the reverse orientation it records the positive logical step **to** the root from the corresponding neighbor. The arrow still lists the letters in logical order by (5) there. The two rooted conventions have the same probabilities by the recentering just proved. Division by the density $1/B$ gives exactly the two outputs above. Forgetting the phases proves the reverse inclusion.

## 2. Consequences

Use $|T|=2947$. [Wang and Navascués, Theorem 6](https://arxiv.org/pdf/1703.05640#page=14) show that the set of translation-invariant nearest-neighbor marginals on this alphabet is not semialgebraic. Since semialgebraic sets are closed under linear sections and projections, §1 proves the result on the stated density slice, hence also for the full input set.

For the assertion with decay, first take the closure of the **entire** density slice with decay, before imposing any additional tests from §1. This closure equals the entire ordinary slice. The ordinary slice is closed by compactness of invariant laws. To approximate any such law, partition into large square blocks using one uniform random offset, then sample independently in the blocks from its block marginal. This is stationary. The density is unchanged, also conditional on the offset. Pairs in different blocks have exactly the product probability. Each fixed displacement lies within one block with probability tending to one as block size increases. Thus the approximating data admit decay. Closure preserves semialgebraicity, proving the assertion.

In higher dimensions project onto the plane data exactly as in [decision §4](decision.md#4-every-fixed-spatial-dimension-at-least-two). This is onto for both versions. Finally the replacement of $p$ by $g=p/\rho^2$ just rescales the chosen slice.
