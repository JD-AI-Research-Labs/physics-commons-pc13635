# Undecidability for fully specified rational pair data

We prove that no algorithm, given an integer $R$, a rational density $\rho>0$ and rational $p(w)$ for **all** $0<|w|\le R$ on $\mathbb Z^2$, decides whether a translation-invariant binary process has these occupation and joint occupation probabilities. This holds separately if one requires $p(w)\to\rho^2$ at infinity. Our reduction gives a common family of inputs for both statements. Norms for the finite input may in particular be Euclidean.

## 1. Producing the input

Start from any plane tiling instance and compute the [symbols and rational tables](symbols.md), then the constants $M,B,R,d_a$ of [the binary encoding](binary.md). Let $Q_{ij}(a,b)$ be the two-symbol table for displacement $(i,j)$, computed by averaging over the phase. These tables are defined from the input alone. For $(i,j)=(0,0)$ use its diagonal table. When a tiling exists, they are the actual joint laws of a stationary array $Y$.

Take independent two-sided sequences of independent fair bits $(U_i)_{i\in\mathbb Z},(V_j)_{j\in\mathbb Z}$. Define $S_0=T_0=0$ and
$$
              S_{i+1}-S_i=B+U_i,\qquad T_{j+1}-T_j=V_j.
$$
Write $\mu=B+1/2$. Output the following rational list.
$$
 \rho=\mu^{-1},\qquad
 p(x,j)=\rho\sum_{i\in\mathbb Z}\sum_{a,b} Q_{ij}(a,b)
               \Pr\{S_i+T_j+d_b-d_a=x\}.                            \tag{7}
$$
This is effective. Only $B|i|\le |x|+|j|+D$ can contribute. All probabilities in the sum are elementary finite binomial sums. Symmetry of the tables under exchange and displacement reversal gives $p(-x,-j)=p(x,j)$. Also $0\le p(x,j)\le\rho$ even without a tiling. For each fixed realization of the bits at most one $i$ can contribute for fixed $x,j$, since $2D<B$.

The list satisfies all [binary tests](binary.md#1-displacements-and-tests) regardless of tileability. In fact for each displacement the pair table respects the phase rule and all applicable forbidden pairs of symbols by construction. The spacing and window computations in [binary §4](binary.md#4-checking-the-tests-in-the-forward-direction) use just such individual tables. In particular for the east window only column $i=1$ contributes, with all its mass, and for the north window only column $i=0$ does so. Each window sum is $\rho$. A putative binary realization of the list would therefore supply an array obeying all tiling constraints, by [binary §§2–3](binary.md#2-geometry-and-horizontal-orientation) and [symbols §3](symbols.md#3-arranging-the-roles-in-a-square). The input is impossible for a nontileable instance.

## 2. A stationary realization when tileable

Given a tiling, take the stationary symbol field $Y$ from [symbols §3](symbols.md#3-arranging-the-roles-in-a-square), independently of the bits. Let $\omega$ be the binary field with occupied sites
$$
                   (S_i+T_j+d_{Y_{ij}},j),\qquad i,j\in\mathbb Z .
$$
For any bounded observable $f$, define its expectation under the new probability law by
$$
          \mathcal E f=\mu^{-1}
                  E\left[\sum_{l=0}^{S_1-1}f(\tau_{(l,0)}\omega)\right],
                                                                    \tag{8}
$$
where $\tau_z$ puts the old site $z$ at the origin. This law is horizontally stationary, since the telescoping endpoint terms have equal expectation by shifting the column index. This holds conditional on the entire sequence $V$.

For vertical translation by one, the shifted symbol field has the same law, the new shifts are $T_{j+1}-T_1$ and there is a common horizontal offset $T_1$. Conditional on $V$ this offset is immaterial by the preceding horizontal stationarity, now applied with the shifted row increments. Their unconditional law is again the original one. This proves both translation symmetries.

At row zero exactly one occupied site lies in $[0,S_1)$, namely $d_{Y_{00}}$. Thus (8) gives occupation probability $\rho$ and pair probabilities (7), in fact at every displacement.

## 3. Decay of the pair correlations

For residues $s\bmod M$ set
$$
              A_s(z)=\sum_{i\equiv s\bmod M}\Pr\{S_i=z\}.
$$
These are bounded by one and
$$
             A_s(z)\longrightarrow \frac{1}{M\mu}
                             \qquad(|z|\to\infty).                   \tag{9}
$$
For positive $z$ take $0\le s<M$ and $i=s+lM$, $l\ge0$. With $G(w)=(w^B+w^{B+1})/2$, the generating function of these probabilities is $G(w)^s/(1-G(w)^M)$. The only zero of the denominator in the closed unit disc is 1, by the two consecutive exponents. Subtracting $1/[M\mu(1-w)]$ gives a function analytic on a larger disc. Its coefficients tend to zero. Negative $z$ follows by reflection and the opposite residue.

For $\max(|i|,|j|)\ge4M$ the tables in (7) depend only on $i,j$ modulo $M$. Use these periodic tables for all $i$ temporarily. The change vanishes outside a bounded set of physical displacements, because the finitely many exceptional indices and their possible displacements are bounded. For each fixed residue $s$ the contribution to $p(x,j)/\rho$ is now
$$
         \sum_{a,b} Q^{\rm far}_{s,\,j\bmod M}(a,b)\,
                      E\,A_s(x-T_j-d_b+d_a).
$$
If $j$ remains bounded and $|x|\to\infty$, the arguments of $A_s$ escape every bounded set. If $|j|\to\infty$, the same holds in probability uniformly in $x$, since the largest atom of $T_j$ is $O(|j|^{-1/2})$ by the central binomial bound. Hence each contribution tends to $1/(M\mu)$ by (9) and the finite tables. Summing yields $p(x,j)\to\rho^2$. Both kinds of random displacement matter here. Column increments mix horizontal phases, and row shifts make two distant rows sample widely separated horizontal positions even when the observation has fixed horizontal coordinate.

This proves undecidability for both versions, by the tiling theorem. To output $g$ instead of $p$ divide by $\rho^2$.

## 4. Every fixed spatial dimension at least two

In $\mathbb Z^d$, $d>2$, give the in-plane displacements the same data and all other displacements the value $\rho^2$. A realization restricts to the plane. Conversely use independent copies on parallel planes. The limit at infinity is preserved. Thus each fixed $d\ge2$ has the same obstruction to a uniform decision procedure as $R$ varies.
