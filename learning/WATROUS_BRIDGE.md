# From Watrous to forward-only oracle phase cleaning

A coherent Boolean oracle is meant to add a bit to an answer register while leaving the address intact. A systematic but unknown phase on the address does not change the answer returned on a basis-state query. It can nevertheless destroy interference when the address is in superposition. This project asks how many forward uses of that same physical oracle are necessary and sufficient to remove the phase, without knowing the Boolean function or the phase coefficients.

## Supporting channel reference

**John Watrous, _The Theory of Quantum Information_, Cambridge University Press, 2018.** Section references here use the author's January 2018 prepublication manuscript. The book appeared in April 2018. See the [author's book page](https://cs.uwaterloo.ca/~watrous/TQI/) and [manuscript contents](https://cs.uwaterloo.ca/~watrous/TQI/TQI.frontmatter.pdf). These materials are linked rather than redistributed.

| Targeted reading | Project connection |
| --- | --- |
| [Sections 1.1.1–1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) | Vectors, tensor products, positive semidefinite matrices, ranks, traces and orthogonal projections used in the character-moment argument. |
| [Section 1.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) | Probability and expectations used to compare a family of query histories. |
| [Sections 2.1.2–2.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | Quantum states, reductions, and purification, including an untouched reference system. |
| [Sections 2.2.1–2.2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | Channels and their representations, including isometric and unitary channels. |
| [Sections 2.3.1–2.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | Measurements, outcome probabilities and classical records; how intermediate processing becomes a channel. |
| [Section 3.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) | How trace distance controls the change in probability of a measurement event. |
| [Sections 3.3.2–3.3.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) | Completely bounded trace norm and distances between channels; the project uses half this norm as its error convention. |

The [Childs bridge](CHILDS_BRIDGE.md) is the shared educational anchor for this project and its sister search result. Watrous supplies the supporting state, channel, dilation and distance foundations. This bridge supplies the connection to Walsh characters, stable phase cancellation, coding-theory schedules and Fourier-frequency fibers. The [30-milestone map](MILESTONES.md) organizes these ingredients in the order needed to understand the actual contribution. The [scientific model](../science/model.md) and connected proof files are authoritative for theorem scope.

## Notation and conventions

| Watrous | Project | Meaning |
| --- | --- | --- |
| $`u`$, $`u^*`$ | $`\lvert\psi\rangle`$, $`\langle\psi\rvert`$ | A vector and its adjoint. |
| $`\mathcal X,\mathcal Y`$ | Address, answer, work, reference spaces | Finite-dimensional systems on which operators act. |
| $`\Phi(X)`$ | $`\Phi(\rho)`$ | A linear channel acting on an input density operator. |
| $`\mathrm{Tr}_{\mathcal Z}`$ | $`\mathrm{Tr}_E`$ | Discard environment or auxiliary registers by partial trace. |
| $`A`$ as an isometry in a Stinespring representation | $`A_{f,\theta}`$ | Coherently represented whole protocol with all output records included in an environment. |
| Completely bounded trace norm | $`\lVert\Phi\rVert_\diamond`$ | Channel norm allowing a reference system entangled with the input. |

A physical query is denoted $`V_{f,\theta}`$, not $`U_f`$. The latter is the desired clean oracle. A channel ignores global scalar phase; that does not grant access to its inverse or a controlled implementation. A theorem allowing a stronger, coherently controlled bypass in its converse is a fortiori a lower bound for ordinary forward queries.

## The operational model

Write an address as a bit string $`x\in\mathbb F_2^n`$, let $`f(x)`$ be an unknown Boolean value, and let $`y`$ be an arbitrary answer bit. The clean operation and physical operation are

```math
U_f\lvert x,y\rangle=\lvert x,y\oplus f(x)\rangle,
\qquad
V_{f,\theta}\lvert x,y\rangle=e^{i\phi_\theta(x)}\lvert x,y\oplus f(x)\rangle.
```

The diagonal phase is a sum of character terms

```math
\chi_S(x)=(-1)^{\sum_{i\in S}x_i},
\qquad
\phi_\theta(x)=\sum_{\lvert S\rvert\le d}\theta_S\chi_S(x).
```

The phase coefficients are unknown but stable over the compilation. The degree and supported terms are known. The empty set gives a constant term and therefore an ordinary global phase. For nonempty terms, the characters encode the signs of products of address-qubit $`Z`$ operators. Degree here is the maximum number of address bits in a phase monomial, not a bound on the Pauli expansion weight of the exponentiated gate.

If an address is measured immediately in the computational basis, the complex scalar $`e^{i\phi_\theta(x)}`$ does not alter the Boolean answer. If the address is not measured, different scalar phases on different branches can alter a later interference experiment. Cleaning the **channel** is stronger than returning the right Boolean value on each basis query.

The required error is the maximum, over functions and allowed phases, of half the diamond distance between the implemented output channel and the ideal output channel. The reference system in Watrous's channel-distance framework is exactly what rules out a solution that merely measures the address and re-prepares a matching classical output.

## Worked example: three address bits, arbitrary quadratic phase

Consider $`n=3,d=2`$. The unknown phase has one constant, three one-bit terms, and three two-bit interactions. Take the four translations

```math
W=\{000,011,101,110\}.
```

The sign table below shows the value of each nonconstant character on these translations.

| Translation | bit 1 | bit 2 | bit 3 | bits 1,2 | bits 1,3 | bits 2,3 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 000 | + | + | + | + | + | + |
| 011 | + | - | - | - | - | + |
| 101 | - | + | - | - | + | - |
| 110 | - | - | + | + | - | - |

Every column sums to zero. Because addition is bitwise XOR, translating address $`x`$ by $`a`$ multiplies its character by the sign associated with $`a`$:

```math
\chi_S(x\oplus a)=\chi_S(x)\chi_S(a).
```

Consequently the total phase accumulated across the four calls is independent of $`x`$:

```math
\sum_{a\in W}\phi_\theta(x\oplus a)=4\theta_\varnothing.
```

The first call at translation 000 uses the logical answer qubit, so it actually performs the required addition of $`f(x)`$. The other three calls use a reusable dummy answer prepared in $`\lvert+\rangle=(\lvert0\rangle+\lvert1\rangle)/\sqrt 2`$. Flipping it leaves it unchanged. Each temporary address translation is reversed after the physical call.

The output is exactly $`e^{4i\theta_\varnothing}U_f`$ on the data, with the dummy returned. No knowledge of $`f`$ or $`\theta`$ was used. Linearity proves the same statement on superpositions and inputs entangled with an external reference. The construction consumes four physical calls, three pairs of known address translations, and one reusable dummy.

The example is also optimal, not merely a convenient schedule. To see why, build the vector of characters of degree at most one,

```math
v(x)=(1,\chi_{\{1\}}(x),\chi_{\{2\}}(x),\chi_{\{3\}}(x))^{\mathsf T}.
```

Its average outer product over the eight equally weighted addresses is the identity on four dimensions. A frequency class containing all addresses must contain their four-dimensional span. But its moment matrix, the sum of one rank-one outer product per query, has rank at most the query count. Therefore fewer than four calls cannot realize an exact clean channel. The rigorous reason that a protocol must have such a frequency class appears below.

## Why Fourier histories constrain even adaptive protocols

A known intermediate operation may mix the address with other registers; it need not be a translation. Expanding each forward call into computational-address components resolves an arbitrary purified protocol into histories. Each active query contributes one phase. The product of all phase scalars in a history depends only on integer sums

```math
\nu_S=\sum_t\chi_S(x_t),\qquad e^{i\sum_S\theta_S\nu_S}.
```

Histories with the same vector $`\nu`$ interfere. Histories with different vectors occupy different Fourier frequencies in the unknown coefficients. Integrating over a full period of each continuous unknown angle separates these frequencies by ordinary orthogonality of integer exponentials; the finite sum makes this an exact algebraic operation. It is a proof device, not a physical randomization or assumption that the laboratory phases vary.

For each frequency, collect all addresses occurring in at least one compatible history. If a particular $`x`$ is absent, changing $`f`$ only at that address cannot affect that frequency's coefficient. On the other hand, a clean implementation must coherently perform the answer flip for the function that is one at $`x`$ and zero elsewhere.

The [exact-fiber argument](../science/exact-fibers.md) turns these two observations into an exact characterization: the minimum length is the smallest query-history frequency class whose union of addresses covers the entire cube. Its reverse implication gives a finite known lookup construction via compatible address histories; that generic construction is not assumed efficient. The structured translation algorithm avoids this costly lookup.

## Robustness from reference-tagged inputs and rank

Consider a uniform address superposition entangled with an untouched copy of the address in an external reference. If the ideal oracle is the identity, approximate cleaning means the physical output preserves the corresponding pure coherent state with probability close to one. In a purified implementation, let $`a_x`$ be the environment amplitude attached to the correct unchanged output for the $`x`$-th basis input. The coherent test involves the environment vector

```math
g=\frac1N\sum_x a_x,
\qquad N=2^n.
```

With half-diamond error at most $`\delta`$, the squared norm of this average is at least $`1-\delta`$. The deviations of the individual environment amplitudes from their common average have mean squared norm at most $`\delta`$. For each single-address flipped function, the probability of the unchanged wrong bit is also at most $`\delta`$.

Parseval's identity transfers these bounds to the Fourier coefficients. The absent-address condition then shows that substantial norm must lie on frequencies whose compatible histories cover substantial fractions of the address cube. The proof uses every output branch, even those with a failure label; there is no conditional postselection.

For degree $`d=2k`$, take all characters of degree at most $`k`$, so the feature dimension is

```math
B_d=\sum_{j=0}^{k}\binom nj.
```

The matrix for a frequency class is $`M_\nu=\sum_t v(x_t)v(x_t)^{\mathsf T}`$, with a common value for every compatible history because a product of features has degree at most $`2k`$. The range of this matrix contains $`v(x)`$ for every covered $`x`$. Since the feature vectors have squared norm $`B_d`$ and mean outer product $`I`$, a rank-$`T`$ range can cover at most fraction $`T/B_d`$ of the addresses. An odd-degree split by one address bit gives $`B_{2k+1}=2\sum_{j=0}^k\binom{n-1}j`$.

Together these yield the [robust converse](../science/converse.md),

```math
T\ge B_d\frac{1-5\delta}{1-\delta},
\qquad 0\le\delta\lt\frac15.
```

The rank bound supplies a necessary condition for arbitrary adaptive forward protocols. It is not premised on the particular translation circuit used in the upper bound.

## From orthogonality to an efficient schedule

A linear translation subspace $`W`$ has vanishing sum for every character that is nontrivial on the subspace. Thus the goal is to choose $`W`$ with no nonzero dual word of weight at most $`d`$. Equivalently a binary generator matrix has no dependency among at most $`d`$ columns.

The [construction](../science/construction.md) uses columns formed from the finite-field coordinates of distinct nonzero field elements raised to designated odd powers. The reason these columns work is that a short dependence would make the odd power sums vanish; Frobenius squaring gives the relevant even sums, and an invertible Vandermonde matrix for distinct elements contradicts the dependence. An additional parity coordinate handles odd degree. This coding/design ingredient is inherited. The new task-specific question is why **any** adaptive cleaner must pay the same order of query count.

The construction and converse together establish, for fixed $`d`$ and sufficiently small fixed channel error, the asymptotic order $`n^{\lfloor d/2\rfloor}`$. Equality at the dense degree-two bound is equivalent to a Hadamard matrix of the matching order, and the exact finite degree-two four-bit example demonstrates a gap between the rank bound and the actual fiber optimum. The exact finite graph variant gives a different insight: with only singleton and graph-edge interactions, four queries suffice for a graph with an edge precisely when the graph is 3-colorable. See [topology](../science/topology.md) for the structural proof; this is a classification of the optimal query interface, not a claim that arbitrary graph coloring is computationally easy.

## A changed promise: finite coefficient alphabet

If every unknown coefficient is chosen from a common equally spaced $`q`$-point angle alphabet, the basic invariant changes: frequency moments are known modulo $`q`$, rather than as unrestricted integers. Set $`r=q/\gcd(q,2)`$. Repeating the physical call at the true address exactly $`r`$ times, while using the logical answer once and the dummy on the other calls, makes every relative phase vanish. For $`q=2`$ one call is sufficient because each sign contributes the same phase modulo a full turn.

Why does the continuous lower bound still matter here? For a hard horizon smaller than $`r`$, different integer moments of the same query length have even differences. The modulus requires any nonzero alias to have absolute difference at least $`2r`$, but the available history length is too small for this. The constant moment fixes the length when coherent bypass is admitted. Thus no moment alias occurs before this threshold, and the same rank converse applies there. At fixed degree and small fixed half-diamond error the finite-alphabet query order is $`\Theta_d(\min\{r,n^{\lfloor d/2\rfloor}\})`$. See the [finite-alphabet theorem](../science/exact-fibers.md). The alphabet is a promised restriction on the supplied oracle, not a free rounding of arbitrary angles.

If inverse access were supplied instead, one real-answer forward call and one dummy-answer inverse call would already remove the static phase. This is another changed access model, not an inverse compiled from the original forward gate. Replacing ideal downstream calls by exact cleaners multiplies their physical invocation count by the cleaning cost; this upper bound is not a lower bound on the best downstream algorithm.

## What the anchor does and does not establish

Watrous's foundations justify the channel metric and the purified representation of arbitrary interleaved known processing. The upper schedule's code construction comes from the cited coding and dynamical-decoupling literature. Fourier fibers, their covering criterion, the robust rank argument, and the graph criterion are the project's scientific account. The [interpretation](../science/interpretation.md) and [related work](../references/RELATED_WORK.md) separate the exact results from conditional examples and prior methods.

All query counts charge the physical forward calls. The particularly efficient translation construction uses known gates and one dummy response; arbitrary covering-fiber compilations can require much larger known lookup circuits. A physical oracle is supplied, not loaded for free from a classical data table. Stable diagonal phases, exact known intervening controls, and the declared function-query interface are essential. The results do not establish robustness to drifting phases or arbitrary noise, a physical oracle loading method, or an end-to-end hardware speedup.
