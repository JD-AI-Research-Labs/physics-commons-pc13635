# Undecidability on a fixed quadratic curve of rational data

There are a **fixed** radius $R_0$, a fixed rational density $\rho>0$ and, for each fixed $R\ge R_0$, a vector $p_R(t)$ of polynomials of degree at most two with rational coefficients, indexed by all displacements $0<|w|\le R$, with the following property. For all sufficiently large integers $n$, membership at $t=1/n$ holds exactly when machine $n$ does not halt on blank input, in a fixed standard enumeration. The same vector works for ordinary realizability and for realizability with $p(w)\to\rho^2$. The radius may be very large.

This strengthens the [uniform decision result](decision.md). It also gives a second proof of [non-semialgebraicity](geometry.md), since a semialgebraic subset of a line is eventually constant in membership as $t\downarrow0$. This last argument even allows arbitrary real coefficients in the hypothetical semialgebraic description.

## 1. One fixed array of local constraints

Use the binary one-dimensional subshift consisting of the all-zero sequence, the sequences with a single one, and all translates of
$$
                     1_{\{i\equiv0\bmod n\}},\qquad i\in\mathbb Z,
$$
for $n\ge1$ indexing nonhalting machines. This subshift is effectively closed. Once a word contains two successive ones with gap $n$, it must agree throughout with the periodic pattern they determine. Forbid failures of this test, and forbid the pair of successive ones with that gap as soon as machine $n$ halts. Enumerating all such finite obstructions suffices.

By [Durand, Romashchenko and Shen, Theorem 1](https://arxiv.org/pdf/1003.3103#page=1) this is exactly the projection of finite two-dimensional local rules, with the projected bits constant on columns. Take another rotated copy constant on rows. Write the two outputs at a site $(i,j)$ as $X_i,Y_j$. Add a binary coordinate $c_{ij}$ and the local integer equation
$$
                 c_{i+1,j+1}-c_{ij}=X_i-Y_j .                       \tag{10}
$$
This forces the two sequences to have the same frequency $r$ of ones by summing along a diagonal. All frequencies exist by the list of sequences. Conversely for any two translates with the same positive frequency $1/n$, the diagonal sums have a binary antiderivative. On a given diagonal any interval has counts of ones in the two sequences differing by at most one. Hence all integer partial sums from a common base, with signed convention in the negative direction, have range at most one. Subtract their minimum on that diagonal. This gives (10) on every diagonal independently.

For a translation-invariant law satisfying these local rules,
$$
                      E X_0=E r,\qquad E X_0Y_0=E r^2.              \tag{11}
$$
Indeed, the average of $X_iY_j$ over a square factors identically into the product of the two one-dimensional averages. Use stationarity and bounded convergence. Thus forcing the two expectations on the left to equal $1/n,1/n^2$ forces $r=1/n$ almost surely.

Encode these fixed local rules as a nearest-neighbor tile set by taking letters to be allowed square patches of fixed sufficiently large size, with pairwise overlap equality for consecutive horizontal and vertical patches. Include each local rule on the patches containing its support. Overlap consistency recovers an array, and the two outputs are read at the central site of its patch. This gives one fixed alphabet with two fixed bit functions on its letters.

## 2. Making just the two outputs visible

Use [the field and flow construction](symbols.md) for this tile set. To avoid a notation conflict write $Z_u$ for the field element given by the sum of the $r_{\rm var}$ variables at site $u$, where $r_{\rm var}>2D$ as in that proof. Introduce two additional visible bit roles per site and enforce that they equal the two bit functions of the projected letter of $Z_u$. For each bit use one more polynomial equation on that site,
$$
                    \text{visible bit}-f(Z_u)=0,
$$
where $f$ interpolates the corresponding projected function on the field. Expand as before, with the visible bit a separate term. Use the same complete-graph flows, padding each equation to at least four terms. The variable consistency test for that separate term compares it to its visible bit role. All comparisons are again between different roles. Put the two visible roles in horizontally adjacent positions $k_0,k_0+h$ of the same $M\times M$ square, making this fixed $M$ large enough. The rest of the phases work exactly as in [symbols §3](symbols.md#3-arranging-the-roles-in-a-square).

Every consistent array yields the local rules of §1 and the correct two bits. Conditional on an actual tiling with those bits, the law of any pair of roles is computed as in [symbols §2](symbols.md#2-two-observed-roles), using additionally just the visible bits appearing in the observed roles. There are at most two of them. In particular a flow observation at an ordinary term does not require the value of an unobserved bit term, because the other term vertices still admit the same number of completions. The only other visible dependencies arise when observing a bit role or the term carrying that bit. These local two-role calculations can be made for any proposed bit arrays, whether or not a compatible tiling exists, and still satisfy all applicable pair restrictions.

## 3. Rational input and recovery

For parameter $n$ use the two marker sequences with gap $n$ and independent uniform translates modulo $n$. Average each two-role calculation over these translates and over the phase of the $M\times M$ squares. This specifies all $Q_{ij}$ of [decision (7)](decision.md#1-producing-the-input). Use (7) for the desired binary data. All rules are fixed independently of $n$, including $M,B,R_0=10MB$ and $\rho=1/(B+1/2)$. Only the tables used in (7) vary.

For fixed $R$ only finitely many displacements of the original roles occur in this computation, by $B|i|\le R+|j|+D$ for the contributing columns, using $D$ here as the maximum offset in [binary §1](binary.md#1-displacements-and-tests). At sufficiently large $n$, two observations of markers from one sequence use either the identical bit or two distinct residues modulo $n$. In the latter case the joint one-one probability is zero. Each one-bit marginal is $1/n$. Observations from different sequences are independent. Thus all output entries agree for sufficiently large $n$ with fixed rational polynomials of degree at most two in $1/n$. These polynomials can be obtained by the finite sums and these three marker cases. The construction uses only fixed finite local rules, so it suffices even to fix any one choice supplied by the simulation theorem.

If the binary data have a stationary realization, the tests of [binary §§1–3](binary.md) recover a consistent grid, since the argument of [decision §1](decision.md#1-producing-the-input) uses only the individual two-symbol tables. Root the logical grid at an occupied origin. The recentering argument of [geometry §1](geometry.md#1-a-linear-image-of-a-slice) works with the bounded step noises too. Thus its law is stationary under logical steps. Its ordered east symbol table is
$$
             \Pr\{a,b\}=\rho^{-1}
                  \sum_{l=-1}^{1}p(B+d_b-d_a+l,0)
             \quad (k(b)=k(a)+h).                                    \tag{12}
$$
Indeed the window records precisely that arrow. On the reverse orientation it records the incoming logical step, with the same law by stationarity restricted to that orientation. In (7) these entries can come only from column $i=1$ and the indicated arrow. Their sum divided by $\rho$ is exactly $Q_{10}(a,b)$.

The phase at the root is uniform by the two phase increments. Condition on phase $k_0$. The inferred original tiling law is stationary under the original lattice steps because these are $M$ logical steps in each direction and preserve that phase. By (12) the two adjacent visible bit roles now have first moment $1/n$ each and joint moment $1/n^2$. Equation (11) forces the frequency $1/n$, so machine $n$ cannot halt.

## 4. Realization and decay

For a nonhalting machine index $n$, both periodic marker arrays lift by the simulation theorem and (10). Take one such lift and a stationary law by spatially averaging it over growing squares and passing to a limit. The marker translates in that law are independent uniform since the horizontal and vertical shifts act separately and transitively on their two residues. The random variables and flows of §2 now give the required tables, and the independent phase offset makes the role array stationary.

Apply the binary realization [(8)](decision.md#2-a-stationary-realization-when-tileable). The only change for decay is that the distant pair tables are periodic in the displacement with period $nM$ in each coordinate. Indeed for disjoint original neighborhoods they factor conditional on the marker arrays, and the individual conditional laws depend only on phase and local visible bits. Repeat [decision §3](decision.md#3-decay-of-the-pair-correlations) with $nM$ residue classes in place of $M$ in (9). For this purpose $n$ is fixed. The same decay limit follows. Lifting to every fixed spatial dimension $d\ge2$ by independent planes preserves the polynomial statement and the equivalence.
