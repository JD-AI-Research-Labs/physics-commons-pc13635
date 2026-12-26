# Undecidability of decay under a realizability promise

There is a different fixed rational density and, for each sufficiently large fixed range, a quadratic curve of rational data as in [the fixed-range theorem](fixed.md) with a stronger separation. At $t=1/n$ for every sufficiently large $n$ the data **always have an ordinary realization**. They have a realization with pair correlations tending to the product exactly when machine $n$ does not halt.

The idea is to allow a completely periodic sequence of horizontal spacings to imitate random spacings on the prescribed finite window. When the machine halts, the spacing rule forces periodicity on all possible realizations. It does so only at the level of the underlying grid. The symbols at the grid sites may still fluctuate.

## 1. A fixed rule for one additional bit

In [fixed §1](fixed.md#1-one-fixed-array-of-local-constraints) allow marker gaps $n$ for **every** $n\ge1$ in both projections. Keep the two visible bits $X_i,Y_j$ and the binary diagonal condition (10). Add a third column-constant bit $U_i$ with the following rule. When $X$ has gap $n$ and machine $n$ halts, require $U$ to have period $n$, possibly with a smaller fundamental period. In every other case leave $U$ free.

This is still an effectively closed one-dimensional rule on $(X,U)$. Besides enforcing regular spacing of the markers, enumerate forbidden finite words exhibiting both a successive marker pair of gap $n$ and any discrepancy at distance $n$ in $U$, once that machine halts. Apply [Durand, Romashchenko and Shen, Theorem 1](https://arxiv.org/pdf/1003.3103#page=1) to this new sequence, and use the same local patch construction as before.

Add the visible $U$ role and its equality equation in [fixed §2](fixed.md#2-making-just-the-two-outputs-visible). Attach a copy of this bit to **every** role in its $M\times M$ square, requiring agreement with that role by pair tests. This uses only different phases for comparisons. At the $U$ role itself use its own value. Write $U(a)$ for the attached value of a symbol $a$. Keep the $X,Y$ roles at consecutive horizontal positions inside the square. Use the resulting fixed alphabet and constants of [binary §1](binary.md#1-displacements-and-tests).

Finally narrow the east window (2) to allow just the noise
$$
             w=1_{\{k(a)_1=0\}}U(a)
$$
on the east arrow $a\to b$, by forbidding the other choices. This is a linear test on the binary pairs. The decoding proof is unchanged. Along each logical row the horizontal **base** spacings, after removing endpoint offsets and the possible overall reversal, are $B$ except at the first phase of each original column, where they are $B+U_i$. Equation (12) of [fixed §3](fixed.md#3-rational-input-and-recovery) still recovers the logical east symbol law.

## 2. Computing and realizing the finite data

Use independent uniform translates of the two gap-$n$ marker sequences and uniform phase as in [fixed §3](fixed.md#3-rational-input-and-recovery). Use independent fair bits $U_i$ on original columns for computing the target. For a fixed integer logical column $l$, let $k_l$ denote its horizontal phase, and $c(l)$ its original column index. Thus $k_l=(l+k_0)\bmod M$ and $c(l)=\lfloor(l+k_0)/M\rfloor$. Define
$$
        S_0=0,\qquad S_{l+1}-S_l=B+1_{\{k_l=0\}}U_{c(l)},\qquad
        \mu=B+\frac{1}{2M},\quad \rho=\mu^{-1}.
$$
Retain $T_j$ as the independent row shift with fair zero-or-one increments in [decision §1](decision.md#1-producing-the-input).

Given these visible sequences and phases, write $Q_{ij}^{*}$ for the conditional two-symbol table computed from the roles, including the copied bits. Output
$$
      p(x,j)=\rho\sum_i E\!\left[\sum_{a,b} Q_{ij}^*(a,b)
               1_{\{S_i+T_j+d_b-d_a=x\}}\right].                     \tag{13}
$$
This uses the **same** column bits for the table and the displacements. The sum is finite at each displacement by the bound in [decision §1](decision.md#1-producing-the-input). All operations use rational numbers. The copied bits and the spacing sums have no dependence on $n$. After conditioning on them the observation still sees at most two of the $X,Y$ marker entries, giving fixed rational polynomials of degree at most two in $1/n$ for all sufficiently large $n$.

At any fixed range, replacing the independent $U$ bits in this computation by a uniformly sampled binary word of length $n$ repeated periodically makes no difference for sufficiently large $n$. Indeed the bits used in each term lie in an interval of original columns of uniformly bounded length. This includes both the endpoints and all spacings. In particular any visible-bit term consulted for a role is in the same original square. A uniformly sampled word has independent bits at distinct residues.

The periodic choice has a true stationary lift for **every** $n$. For each of the finitely many possible visible arrangements choose a lift using the simulation theorem and (10), average with the stated stationary probabilities, then take a stationary limit by averaging spatial translates. The visible marginal stays fixed. If machine $n$ does not halt, the same is true with independent bits on the infinite line. One can first approximate these by uniformly sampled periodic words of increasing length and use compactness, since for that $n$ the rule imposes no period constraint. Use the variable and flow sampling and the uniform role phase as before.

In each case use the stationary binary construction [decision §2](decision.md#2-a-stationary-realization-when-tileable) with these new spacings and $\mu$. The column increments are jointly stationary with the logical symbol array and are unchanged by row translation of that array, since $U$ is constant along columns. The row increments remain independent. Hence the same telescoping and vertical translation proof applies to (8), as does the unique occupied site in $[0,S_1)$. Conditioning on the visible data therefore gives exactly (13) after averaging. The periodic choice proves ordinary realizability for all sufficiently large $n$.

## 3. If the machine halts

In any realization we have the narrowed east window, since it is satisfied in the periodic construction. The rooted logical grid is stationary as in [fixed §3](fixed.md#3-rational-input-and-recovery). The table read from (12) is the intended one since in (13) only the first logical column can contribute to that window and summing over the admitted noise retains each arrow's full mass. Thus (11) forces gap $n$ for the decoded markers under the occupied-origin law. In particular every realization for a halting index has $n$-periodic decoded column bits under that law.

In a logical row, the base positions repeat up to translation after $nM$ steps, by a length in the finite set
$$
                        \{nMB,\ldots,nMB+n\}.
$$
Let $H$ be a common multiple of these integers. Starting at the occupied origin, for any positive integer $q$ there is an occupied site in the same row within $D$ of $qH$, where $D$ bounds the symbol offsets. This holds in either orientation, since the total offset difference telescopes. There cannot be a site at $qH+B/2$, by the same-row exclusion up to $3B/4$ and $D=B/100$. Consequently $p(qH+B/2,0)=0$ for every $q$, incompatible with decay to $\rho^2$.

## 4. If the machine does not halt

Use the true lift with independent column bits. We verify pair decay despite the dependence between marks and spacings. Fix $n$ and condition first on the two marker translates and the two role phases. Set $P=nM$. For each residue $s\bmod P$, consider large positive $i=s+lP$, $0\le s<P$. The conditional table of the endpoint symbols given all $U$ depends only on the two endpoint column bits, $s$, the row residue $j\bmod P$, and the fixed conditioning. Indeed the neighborhoods in [symbols §2](symbols.md#2-two-observed-roles) are now disjoint. The single-role laws see only the visible entries at their own squares. This assertion includes roles storing flows, because their observed distributions were computed conditional on the entire lift.

For fixed endpoint bits the law of $S_i$ is that of $Bi$ plus the sum of the bits at first phases in $[0,i)$. The number of these bits increases by exactly $n$ when $l$ increases by one. Whether each endpoint bit participates is constant for fixed residue and large $l$. Thus, starting at a sufficiently large $l_0$, the conditional distribution is that of a fixed bounded integer offset plus $l-l_0$ independent increments with law
$$
                             PB+\mathrm{Binomial}(n,1/2).
$$
This is an equality in distribution at each $i$, since the remaining bits are independent. The endpoint bits themselves are independent fair for all these $i$. For large negative $i$ the same assertion holds with reflected increments.

By the argument of [decision (9)](decision.md#3-decay-of-the-pair-correlations), these increments have renewal limit $1/(P\mu)$, since their support is consecutive and their mean is $PB+n/2$. The bounded offset does not change it. More explicitly, on each residue and each tail sum the conditional probabilities of $S_i=z$ over the relevant $l$. The positive tail tends to $1/(P\mu)$ as $z\to+\infty$ and is zero for sufficiently negative $z$. The negative tail has the opposite limits. Each sum is bounded, as the increments can be taken strictly positive in the corresponding direction. These conclusions hold for every fixed pair of endpoint bits, uniformly over the finitely many choices of residues and conditioning.

Weight with the two-symbol tables as in (13) and average the endpoint bits. Each table sums to one and all symbol offset differences are bounded. Hence before the row shift, the combined contribution for residue $s$ to $p(x,j)/\rho$ tends to $1/(P\mu)$ in both directions, uniformly in $j$. The finitely many omitted columns have bounded horizontal support before the row shift. Finally replace $x$ by $x-T_j$ and average. This argument escapes every bounded set in probability as $|(x,j)|\to\infty$ by the same binomial estimate as in [decision §3](decision.md#3-decay-of-the-pair-correlations). Summation over the $P$ residues gives the claimed decay. Independent planes transfer both parts of the promise result to each fixed $d>2$.


## 5. Even the negative answers cannot be enumerated

There is a single fixed version for which **neither** answer on the realizability promise is computably enumerable. For even $n=2m$ use §§1–4 with machine $m$ instead of machine $n$. For odd $n=2m+1$ use the same construction but replace the conditional periodicity rule on $U$ by this one.

For each $k\ge1$ for which machine $m$ has not halted by time $k$, require every interval of $2kn$ consecutive bits of $U$ to have between $kn-2$ and $kn+2$ ones.

One may start with $m=1$ and treat $n=1$ arbitrarily. This combined rule is effectively closed, by enumerating the finite violations along with a successive marker pair indicating the gap. It gives a new fixed set of symbols, constants and tests. The data are still computed from uniform independent column bits as in (13). They still have the same polynomial dependence for all sufficiently large $n$, since it is only the two marker observations in this computation that see $n$.

For odd $n$, repeat a word of $n$ independent fair bits followed by their bitwise complements. Take a uniform phase of this $2n$ period. The resulting column bits satisfy all the count requirements. Every interval of length at most $n$ consists of independent fair bits because no variable and its copy or complement occur in such an interval. This gives ordinary realizability for sufficiently large $n$ by the same averaging argument as in §2.

If machine $m$ never halts, the count constraint holds at **every** $k$. The physical distance along a row for $2knM$ logical steps in the direction of increasing physical coordinate differs from $k(2nMB+n)$ by at most $2+D$, using the count constraint and the two endpoint offsets. Thus $p(k(2nMB+n)+B/2,0)=0$ for every $k$, just as in §3. There is no decay.

Suppose machine $m$ halts. Fix an integer $H$ greater by at least two than its halting time. In the repeated $2n$ word above, select every $H$-th copy. In each selected copy replace the first bit and its complementary partner by **two fresh independent fair bits**. Use independent replacements across the selected copies and randomize the phase uniformly over $2nH$ columns. Every required interval can meet changed bits from at most one copy and thus has count error at most two. Every interval of length at most $n$ still consists of independent fair bits. As before the visible process has a stationary lift. For instance, first repeat long finite lists of random replacements periodically, with uniform shift, then take a subsequential limit of stationary lifts. The resulting binary realization has the prescribed finite data for large $n$.

For decay condition additionally on the entire original $n$-bit word and the phase of the replacement schedule. The role and marker phases together with this conditioning are periodic in the logical column index with period $P=2nHM$. Between successive replacement periods the horizontal length increments are independent and distributed as
$$
                      PB+nH-1+\mathrm{Binomial}(2,1/2).
$$
They have consecutive support and mean $P\mu$, independent of the conditioned word. The symbols at distant column endpoints see only their own visible entries in the conditional table. In summing along a residue modulo $P$, condition on the replacement bits in the bounded endpoint periods. Those bits are independent across the endpoints once far apart, with the same laws for all large indices in that residue. Between them there are full independent periods as displayed. The renewal proof of §4 therefore applies, with bounded endpoint terms and a finite number of conditioning cases. This gives decay.

Thus in this fixed version the affirmative decay answers along the even subsequence encode nonhalting and the affirmative answers along the odd subsequence encode halting. Enumerating all the affirmative answers on the promise would enumerate nonhalting on the even subsequence, and enumerating all the negative ones would do so on the odd subsequence. A finite exceptional prefix is irrelevant. Thus neither answer has a complete system of effectively checkable finite certificates, even on the promise.
