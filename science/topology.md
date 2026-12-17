# Exact graph topology and a finite moment-fiber case

The moment-fiber viewpoint exposes how the support of the unknown phase affects the exact cost. The following statements concern the same clean bit-oracle **channel** as in [the converse](converse.md), with independent static coefficients known only through their possible supports. They count all forward calls and do not assume a particular pulse schedule.

## Pair phases on a graph

Let $`G=([n],E)`$ be a known undirected simple graph, and suppose every singleton coefficient is unknown, while among pairs only the edges have unknown coefficients. There are no higher-body terms. The static diagonal phase is therefore specified by the unknown angles

```math
\theta_\varnothing+\sum_{i=1}^n\theta_i\chi_{\{i\}}(x)
   +\sum_{ij\in E}\theta_{ij}\chi_{\{i,j\}}(x).
```

The exact moment-fiber characterization applies verbatim with this smaller character support. In particular, an exact compiler must have a frequency whose single and edge moments admit histories collectively covering every address.

### A coloring construction

For a proper coloring with $`c`$ colors, choose $`r=\lceil\log_2(c+1)\rceil`$ and assign a distinct nonzero label $`a_C\in\mathbb F_2^r`$ to each color $`C`$. Form the binary matrix whose $`i`$-th column is the label of vertex $`i`$'s color, and take its binary row space $`W`$. A singleton character is nontrivial on $`W`$ since its corresponding column is nonzero. An edge character is nontrivial since its endpoint columns are distinct. Hence the uniform sum over the address translations in $`W`$ cancels every unknown nonconstant phase exactly.

The construction in the project uses the caller's answer for the zero translation and a reusable $`|+\rangle`$ answer for every other one. It achieves

```math
T=|W|\le 2^r=2^{\lceil\log_2(c+1)\rceil}
```

ordinary forward calls with known-gate overhead of order $`nT`$ once a proper coloring has been supplied. The cost of finding a coloring is not claimed to be polynomial for arbitrary graphs and color counts.

### Four calls characterize 3-colorability

**Theorem.** If the graph has at least one edge, exact cleaning with at most four forward calls, against all permitted static phases, is possible if and only if $`G`$ is 3-colorable. Every such graph needs at least four calls.

*Proof of necessity.* Consider a covering moment fiber of length $`L\le4`$, whose existence follows from the unrestricted converse at zero error. Fix any edge $`ij`$. In any history in this fiber the number of visits to a prescribed pair of signs $`(a,b)\in\{-1,1\}^2`$ at the endpoints is

```math
m_{ij}(a,b)=\frac{\nu_\varnothing+a\nu_i+b\nu_j+ab\nu_{ij}}4.
```

This nonnegative integer is fixed throughout the fiber. Since the fiber covers every address, each of the four pair patterns occurs somewhere among its histories, so each of these four counts is at least one. Their sum is $`L\le4`$. Therefore $`L=4`$ and every count is exactly one, for every edge. This already excludes one, two, or three calls.

Take any one history in the covering fiber and write its four address rows as an array of signs (one column per vertex). At a vertex incident to an edge the sign column is balanced, with two plus and two minus entries. Adjacent columns have dot product zero, because their four joint sign patterns occur once each.

The six balanced four-entry sign columns form three classes modulo the replacement of a column by its negative. Two columns from the same class have dot product $`\pm4`$ and thus cannot be adjacent. Assign the three classes as colors. This gives a proper 3-coloring of the non-isolated vertices; color isolated vertices arbitrarily. This reasoning did not assume a translation or orthogonal-array form for the compiler.

*Proof of sufficiency.* A proper 3-coloring provides up to three distinct nonzero binary labels in $`\mathbb F_2^2`$. The construction above has at most four translations. Together with the edge lower bound this gives exactly four calls. If the graph is edgeless and $`n\ge1`$, the singleton-only problem instead has a two-call complement schedule and needs at least two calls.

This theorem gives an exact decision equivalence between 3-colorability and the possibility of cleaning with a four-call budget. It does not claim a chromatic-number formula for arbitrary query budgets, nor does it assert a decision-equivalence at nonzero error. For a graph with at least one edge that is not 3-colorable, the proved conclusion is simply that more than four exact calls are necessary; the coloring schedule remains a valid upper bound.

## A four-address-bit example: all pair interactions

For four address bits and all six pair interactions, the graph is $`K_4`$, so four calls cannot suffice. The dense degree-two converse improves this to $`T\ge5`$. An exact finite moment-fiber enumeration determines the remaining gap.

Represent a length-$`T`$ history by its multiset of addresses in $`\{0,1,\ldots,15\}`$. For each of the ten nonconstant characters of degree at most two, retain the integer number of visits at which that character is negative. Together with $`T`$ these counts uniquely determine the moments because each character takes values $`\pm1`$. In a fixed-length enumeration, a base-$`(T+1)`$ encoding of the ten counts is collision-free. The verifier accumulates the bitwise union of addresses across all multisets with each moment key.

| Calls | All multisets enumerated | Maximum fiber coverage out of 16 |
| ---: | ---: | ---: |
| 5 | 15,504 | 9 |
| 6 | 54,264 | 12 |
| 7 | 170,544 | 15 |

No covering fiber exists at these lengths. The exact characterization therefore rules out all unrestricted exact compilers with at most seven calls. Lengths below five were already ruled out analytically. The eight even-parity translations on four bits constitute a strength-two binary orthogonal array: each nonconstant character of degree one or two sums to zero. They give an exact eight-call compiler. Thus the exact optimum for this instance is **eight**, rather than the moment-rank lower bound of five.

This finite result is not a generic formula for the dense degree-two optimum. It establishes a concrete example in which covering-fiber feasibility is strictly stronger than the rank inequality and is certified by exhaustive multiset enumeration plus an explicit attaining schedule. For other sizes the gap may differ. The verifier is finite evidence; the unrestricted lower-bound reasoning itself follows from the analytic moment-fiber theorem.
