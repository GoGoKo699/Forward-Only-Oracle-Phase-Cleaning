# From Childs to phase cleaning and asymmetric search

## Shared educational anchor

Andrew M. Childs, *Lecture Notes on Quantum Algorithms*, version dated **17 April 2025**, [author's notes page](https://www.cs.umd.edu/~amchilds/qa/). Section numbers refer to that edition. The [Watrous bridge](WATROUS_BRIDGE.md) remains a supporting reference for formal channel distance and arbitrary reference systems, essential to the original channel-cleaning theorem.

| Childs sections | Project use |
| --- | --- |
| 1 | Preliminaries: states, unitary operations and measurements underlying physical queries and known routing. |
| 4 | Abelian quantum Fourier transform and phase estimation: relative phases, forward calibration and Fourier-frequency methods. |
| 18–20 | Discrete-time walks, unstructured search and walk search: the sister's grouped cavity walk, stationary marked mode and amplification. |
| 21, 23 | Query complexity and polynomial/adversary methods: distinguish lower bounds on a channel from those on a specific search task. |
| 26 | Compressed oracle: context for recording query histories. The static continuous Fourier-moment fibers here are a different model. |

The [30 intrinsic milestones](MILESTONES.md) form one project-specific reading route. The exact covering-fiber theorem, robust rank converse and signed-moment/search connection are developed in the scientific pages here and in the sister account.

## Worked transition from channel cleaning to search

For unknown stable phase through degree two, the [original construction](../science/construction.md) averages each singleton and pair character to zero with a binary orthogonal array. Using a dummy answer on all but the real Boolean query keeps the unknown Boolean function from affecting phase-only calls. The target is a clean channel, including reference-entangled inputs, so the [converse](../science/converse.md) uses reference tests and Fourier histories.

Now allow both directions and ask only for the unknown marked address or none in the [sister task](../science/signed-search.md). A signed forward/backward sum rather than an all-forward zero sum suffices in one grouped walk step. For four address bits, offsets 1, 2, 4, 8, 15 have singleton and pair Walsh sums equal to one. Subtracting the inverse anchor makes all these sums zero. Four anchors partition the sixteen active addresses when offset 4 is reserved for dummy routing. This is an application of the phase-moment mechanism, not a new all-forward cleaner.

A fixed short sweep cannot generally cancel the moments, because its positive forward Gram matrix has rank at least $`n+1`$. This does **not** imply an application lower bound. In the sister search, relative phase estimation uses activation zero, so is immune to the mark. Residual precision $`N^{-1/4}n^{-2}`$ is insufficient for ordinary per-call coherent error telescoping across order $`\sqrt N`$ calls. Instead, independent random regrouping and resonance transport control the mean state error in the amplified subspace. See [the full amplification proof](https://github.com/GoGoKo699/Phase-Uncertain-Search-Tradeoff/blob/main/science/random_regrouping.md).

## Exercises

1. Check the five-offset singleton and pair sums by hand. Explain why the cavity has a different anchor from the baseline, yet the signed nuisance cancels on both.
2. Derive the fixed translation-sweep rank obstruction. Identify the assumptions that a general search algorithm need not satisfy.
3. Expand quadratic Walsh phase into Boolean coordinates. Show why relative phases of each singleton and pair address against zero determine it modulo $`2\pi`$. Bound the total phase error from estimates with circular error at most $`\eta`$.
4. Distinguish an average of random state vectors from a uniform channel guarantee. Explain why Jensen's inequality lower-bounds the average marked-state detection probability but does not certify a clean channel for every input.

Continue to [the original channel proof](../science/converse.md), [the signed-search connection](../science/signed-search.md), and [verification](../verification/README.md).
