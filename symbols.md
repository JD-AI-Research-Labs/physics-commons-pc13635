# Local rules with prescribed rational two-site distributions

Our starting point is the undecidability of the plane tiling problem. The input is a finite nonempty alphabet $T$ with two sets of allowed ordered pairs for the positive horizontal and vertical steps of $\mathbb Z^2$. The question is whether any labeling respects them everywhere. This is the form of Berger's theorem stated in [Wang and Navascués, proof of Theorem 5](https://arxiv.org/pdf/1703.05640#page=14).

We construct a new finite set of symbols with finitely many local **pair** restrictions. We can compute rational probabilities for *every pair* of sites, even before knowing whether the tiling exists. If it exists, all these probabilities hold simultaneously in a translation-invariant process with independence of two far-apart single symbols conditional on their phases. If it does not, no labeling satisfying the new pair restrictions can exist. The ability to specify all the probabilities, beyond just the forbidden pairs, is essential for the membership problem.

## 1. Local equations and a graph of flows

Choose a prime $p\ge|T|$ and a surjection from $\mathbb F_p$ onto $T$. For each of the two directions let $P(X,Y)$ be the function on the two field elements equal to zero on allowed pairs of their images and one otherwise. It is a polynomial of degree at most $D=2(p-1)$ by interpolation. The encoded value at a site $u$ of the original grid will simply be a field element $X_u$ mapping to the desired tile. Introduce $r>2D$ separate variables $z_{u,l}$ at that site with
$$
                        X_u=\sum_{l=1}^r z_{u,l}.
$$
We will regard the right side as the definition of $X_u$, so no symbol has to carry the whole sum.

For each forward bond $uv$ expand the equation
$$
             0=P\Big(\sum_l z_{u,l},\sum_l z_{v,l}\Big)
                       =\sum_{j=1}^m M_j.
$$
Here each $M_j$ includes its coefficient and depends on at most $D$ distinct variables. Add zero terms to make $m\ge4$. For this equation use a complete graph on the $m$ term indices with field values $f_{jk}$ satisfying
$$
             f_{jk}=-f_{kj},\qquad \sum_{k\ne j}f_{jk}=M_j.           \tag{1}
$$
This has a solution if and only if the equation holds. Necessity follows by summing. For sufficiency send each required sum at a nonroot vertex along its one edge to a root and set other edges to zero.

At each original site $u$ create one role for each of its $r$ variables and one role for each term of its two outgoing equations. Use the same roles at every site. A variable role carries its value. A term role carries the values of the variables in its monomial and its incident flow vector, restricted in its alphabet by the second equation of (1). Impose just the following pair restrictions.

* Each variable entry in a term must agree with the corresponding variable role, possibly in the next original site.
* Two term roles of the same equation must agree with the first equation of (1) on their shared edge.

Filling all roles on the plane consistently is now equivalent to a tiling.

## 2. Two observed roles

Given a tiling, choose a fixed representative $X_u$ of each tile. At each site independently choose the $r$ variables uniformly subject to their sum. Then choose an independent uniform solution of (1) for each equation conditional on the variables. All laws here are uniform on finite nonempty sets.

Any collection of fewer than $r$ distinct variables from one site is independent uniform, regardless of the total. Any two roles together see at most $2D<r$ variables per site. The following additional fact controls the flows. For any one or two term vertices of a single equation, the conditional distribution of their incident flows given **all** the variables is uniform subject only to the divergences at the observed vertices and antisymmetry on a shared edge. Indeed the missing flows are precisely those in a complete graph on the remaining vertices. The residual prescribed sums there add to zero by the full equation. A completion therefore exists and their number is independent of the prescribed sums, by linearity. This argument also applies if just one term is observed from each of two equations, where the flow choices are conditionally independent.

Consequently a rational table for any pair of roles is computed as follows, without using a tiling. Sample all distinct variables visible in the two roles independently uniformly, identifying repetitions. In each equation touched by term roles, choose the incident flows on its observed vertices uniformly with just the stated local constraints. These choices always exist, since there is an unobserved neighbor for each observed vertex. For a repeated observation of the same role use one sample. The table respects each applicable pair restriction even if no global tiling exists. When a tiling exists the calculation proves the table exactly, conditional even on that entire tiling. For roles whose supporting original neighborhoods are disjoint the table factors into the two one-role laws. The unknown tiling has no effect on any of these tables.

## 3. Arranging the roles in a square

Take an integer $M\ge7$ with enough places in an $M\times M$ square, one distinct position per role. Give unused positions a single dummy value. Replace each original site by one such square. A symbol includes its **phase**, the position in $\Gamma=(\mathbb Z/M)^2$, and a value allowed at that phase. Write $h=(1,0)$ and $v=(0,1)$ for the phase increments. Require that phases advance by $h,v$ in the two positive lattice directions. This determines one common translate of the square arrangement. The remaining restrictions of §1 test pairs of **different** phases at specified displacement $w=(w_1,w_2)$ with $|w_i|\le2M$. For example, a comparison with a variable at the next original site uses that position difference plus $M$ times the original step. Any labeling obeying these tests and the phase rules gives a tiling.

If the plane is tileable, first take a translation-invariant law on its tilings, by averaging translates over growing squares and taking a weak subsequential limit. The constraints are closed. Choose variables and flows as in §2, then shift the square arrangement uniformly over its $M^2$ phases. This gives a translation-invariant symbol field $Y_{ij}$. Its ordered pair probabilities for every specified displacement are computable rationals by averaging the tables of §2 over the common phase. In particular for $\max(|i|,|j|)\ge4M$ the joint law of $(Y_{00},Y_{ij})$ depends only on $(i,j)\bmod M$, and is a probability table. We will only need this periodicity of distant pair laws.
