# PC-13635 · Undecidability of binary pair realizability at fixed range

**There is no algorithm that decides realizability of finite-range binary pair data in dimensions $d\ge2$.** This holds even with rational inputs, a fixed density, and a fixed sufficiently large observation radius. If ordinary realizability is promised, neither answer to the additional question about decay of correlations is computably enumerable.

We address [Physics Commons PC-13635](https://openrsi.foundation/openrsi-physics/commons/p/PC-013635/), the lattice part of [Kuna, Lebowitz and Speer, §7 question 5](https://arxiv.org/pdf/math-ph/0612075#page=21).

## Precise statements

For a fixed $d\ge2$ prescribe $\rho=P(\eta_0=1)>0$ and **every** $p(w)=P(\eta_0=\eta_w=1)$ for $w\in\mathbb Z^d$, $0<|w|\le R$. Equivalently prescribe $g(w)=p(w)/\rho^2$. A realization is a translation-invariant probability law on $\{0,1\}^{\mathbb Z^d}$. The additional decay requirement is $p(w)\to\rho^2$ as $|w|\to\infty$.

For all sufficiently large fixed integer $R$ we prove the following results. Each can use a fixed rational density. The constants for the different results may differ.

| Question | Result |
|---|---|
| Ordinary realizability of rational data | Complete for the co-computably enumerable sets |
| Realizability with decay | Neither the yes nor the no answers are computably enumerable, even if an ordinary realization is guaranteed |
| Geometry of either set of data | Not semialgebraic, even on a fixed density slice |

A computably enumerable answer class would allow an algorithm to halt exactly for inputs with that answer. Our undecidability statements already hold along curves $p_R(t)$ of degree at most two with rational coefficients, tested at $t=1/n$ for integers $n$ sufficiently large.

The range obtained here may be very large. We do not locate the first radius at which finite criteria fail. The results are about exact membership. They are compatible with arbitrarily accurate approximations and with positive answers on particular faces or at short ranges.

## How the proofs fit together

1. [Symbols and finite flows](symbols.md) turn an arbitrary tiling rule into pair constraints with computable rational **full** two-site tables. Two observations at a time get the same distributions regardless of the choice of valid hidden tiling. This allows all probabilities in the input to be set in advance.
2. [Binary encoding](binary.md) represents each logical symbol by the position of a single occupied site. Pair probabilities force a grid, with exactly two possible orientations related by reversing both axes. Displacement noise will allow correlations to decay.
3. [Decision and decay](decision.md) give the first undecidability proof as the radius varies. The horizontal renewal argument and random shifts of rows establish actual pair decay for the realizations on yes instances.
4. [Geometry](geometry.md) shows that the full nearest-neighbor table sets for arbitrary alphabets are linear images of slices of the binary sets. A recentering argument permits reading the table from the binary pair probabilities.
5. [Fixed radius and density](fixed.md) encode the machine index in two observable frequencies of one fixed local rule. The input now lies on a fixed quadratic curve and is realizable exactly for nonhalting indices. This works for both versions.
6. [Promise of ordinary realizability](promise.md) makes the distinction between the two versions stronger. Here an ordinary realization is always possible on the inputs in question. Periodic spacings can match all the prescribed statistics, while a realization with decay depends on the computational condition. In §5 of that proof opposite answers on two subsequences give the two non-enumerability conclusions.

## Why ordinary membership is co-computably enumerable

For rational data, test successively larger finite boxes by exact linear programming. Use a probability table on each box with the prescribed one-site and pair moments wherever the corresponding translates fit. These tests are necessary. If they all succeed, extend the finite samples arbitrarily outside their boxes and average over translates with the origin in the box. In a weak subsequential limit each fixed moment constraint holds because the boundary fraction vanishes. The same averaging gives translation invariance. Thus an impossible input has a finite witness to impossibility. For the matching hardness use [the fixed curve](fixed.md) and completeness of nonhalting. An arbitrary machine can be padded to an index beyond the finite initial exceptions without changing its behavior.

## Verification and context

Run **python3 -IB check.py** using Python 3.9 or later and its standard library. The [checks](check.py) exercise finite examples of the flow counts, arrow consistency, diagonal bits and spacing rule. The [recorded output](check.txt) and [research and audit record](log.md) describe their scope. The general theorems use the analytic and combinatorial proofs above.

Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex (GPT-6) and collaborating agents performed the derivation, writing and checks. See [licensing](LICENSE.md).
