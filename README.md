# Forward-Only Oracle Phase Cleaning

**How many ordinary forward calls to a coherently corrupted Boolean oracle are needed to recover one clean coherent query?**

Suppose the supplied black box acts as an ordinary bit oracle followed by an unknown, static diagonal phase on its address. The phase may contain all interactions among up to $`d`$ address bits. Its real coefficients are arbitrary and fixed during the compiler invocation. We have no inverse call, phase calibration, fractional call, or free controlled oracle. We want the clean *channel*, including its action on reference-entangled inputs, not merely the correct answer on a classical address.

## Exact and approximate query cost

For an $`n`$-bit address and $`1\le d\le n`$, the exact optimum and the optimum at uniform half-diamond error at most $`1/64`$ both obey, for fixed degree,

```math
T=\Theta_d\!\left(n^{\lfloor d/2\rfloor}\right).
```

The upper bound is constructive: use translations from a binary linear orthogonal array. Visit the caller's actual address once with its response qubit and all the other translated addresses with one reusable $`|+\rangle`$ response. All unwanted nonconstant characters cancel exactly, and the remaining global phase is irrelevant. The algebraic schedule uses $`O(nT)`$ known elementary gates/routing operations and one reusable dummy response qubit. No inverse call or oracle-dependent gate is required.

The lower bound allows arbitrary known quantum controls, ancillas, adaptive measurements with a hard cap on calls, and discarding internal registers. Define

```math
B_d(n)=\begin{cases}
\displaystyle\sum_{j=0}^{k}\binom{n}{j}, &d=2k,\\
\displaystyle 2\sum_{j=0}^{k}\binom{n-1}{j}, &d=2k+1.
\end{cases}
```

For uniform half-diamond error $`0\le\delta<1/5`$, the converse is

```math
T\ge B_d(n)\frac{1-5\delta}{1-\delta}.
```

The factor at error $`1/64`$ is $`59/63`$. The proof uses a reference-entangled channel test, the phase-moment fibers of all possible query histories, and a rank bound on their reachable address sets. It applies even when the compiler is not a translation schedule.

## What the exact problem reveals

The unrestricted exact optimum equals the minimum length of a **covering moment fiber**: a collection of address multisets sharing all phase moments whose union covers every address. This gives more information than a rank bound alone.

- With all degree-two terms, $`n+1`$ exact calls are attainable precisely when a Hadamard matrix of order $`n+1`$ exists. In particular, the power-of-two construction attains the bound.
- For four address bits and every pair interaction, the exact optimum is eight calls. Enumeration excludes five, six and seven calls; the even-parity translations attain eight.
- With a known pair-interaction graph having at least one edge and all singleton phases, four calls suffice exactly if and only if the graph is 3-colorable.
- At full degree, exact cleaning requires at least $`2^n`$ calls.

These results distinguish the combinatorial cost of phase removal from the ideal cost of the underlying Boolean query.

## Science and verification

- [Model and resource accounting](science/model.md)
- [Constructive translation and code schedule](science/construction.md)
- [Unrestricted exact and robust converse](science/converse.md)
- [Exact moment-fiber characterization and endpoints](science/exact-fibers.md)
- [Graph topology and finite exact optimum](science/topology.md)
- [Interpretation, limitations and open questions](science/interpretation.md)
- [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib)
- [Verification](verification/README.md) — independent finite arithmetic, enumeration and coherent circuit tests

The asymptotic result is a query-model statement; it does not supply an implementation of the unknown black box, correct independently drifting coefficients, or establish an end-to-end hardware speedup. A general optimal covering fiber need not have an efficient classical synthesis or circuit implementation. The efficient binary-code construction is a separate guarantee. See the interpretation and related-work notes for distinctions from orthogonal-array dynamical decoupling and other oracle-noise models.

## Learning

The [Watrous bridge](learning/WATROUS_BRIDGE.md) connects the argument to quantum channels, isometries, completely bounded trace norm and distinguishability. The [30 intrinsic milestones](learning/MILESTONES.md) develop the required concepts from basic linear algebra through the proof and independent exercises.

## Purpose

This repository serves as a record of the work and a guide for the author's self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
