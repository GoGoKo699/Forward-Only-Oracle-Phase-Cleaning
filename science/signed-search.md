# Signed phase moments in asymmetric search

The [channel-cleaning theorem](converse.md) concerns every reference-entangled input to an arbitrary Boolean query, with forward-only access. A search algorithm need not first implement that channel. This page develops the phase-moment part of a joint result with [Phase-Uncertain-Search-Tradeoff](https://github.com/GoGoKo699/Phase-Uncertain-Search-Tradeoff), whose grouped resonant cavity walk supplies the search dynamics.

## 1. A different query task

Let $`N=2^n`$. The physical oracle is diagonal on an address and one-bit activation register:

```math
U\lvert a,b\rangle=e^{ih(a)}z^{b[a=x]}\lvert a,b\rangle,
\qquad \arg z\in[\pi/3,5\pi/3].
```

The null lacks the mark. The real function $`h`$ has arbitrary unknown fixed Walsh coefficients through degree two. An inverse reverses both phases. Output the marked address or none, with success at least $`2/3`$ for every promised instance. Both directions are supplied and charged separately; even a query with $`b=0`$ counts. Classical adaptive choices and randomization are allowed but budgets $`F,I`$ are hard per-branch caps. No free skip, supplied calibration, controlled unknown oracle or postselection is assumed.

This is **not** the [forward-only Boolean channel problem](model.md): the mark phase is generally not a Boolean XOR response, and one need not restore the physical action on arbitrary inputs.

## 2. Exact signed cancellation

Use the Walsh characters from [the original construction](construction.md),

```math
\chi_A(a)=(-1)^{\sum_{i\in A}a_i}.
```

For a multiset $`S`$ of forward translation offsets, one inverse at the untranslated anchor $`y`$ cancels every nonconstant degree-one or degree-two term if

```math
\sum_{s\in S}\chi_A(s)=1,
\qquad 1\le |A|\le2.
```

Indeed, the product rule for characters gives

```math
\sum_{s\in S} h(y\oplus s)-h(y)=(|S|-1)h_{\emptyset},
```

independent of the anchor. This identity includes repeated offsets with their multiplicities. It concerns the nuisance, not the marked activation phase.

**Four-bit worked example.** Label a binary address by its integer value. With $`S=\{1,2,4,8,15\}`$, each singleton character and each pair character has exactly two negative signs among the five offsets, hence sum one. The common signed phase is $`4h_{\emptyset}`$. The four anchors are $`Y=\{0,4,8,12\}`$. Their four active slots use offsets 1, 2, 8 and 15; offset 4 is dummy.

| Anchor | Offset 1 | Offset 2 | Offset 8 | Offset 15 |
| --- | ---: | ---: | ---: | ---: |
| 0 | 1 | 2 | 8 | 15 |
| 4 | 5 | 6 | 12 | 11 |
| 8 | 9 | 10 | 0 | 7 |
| 12 | 13 | 14 | 4 | 3 |

All sixteen active addresses occur exactly once.

## 3. The physical grouped walk

The sister project's [grouped cavity walk](https://github.com/GoGoKo699/Phase-Uncertain-Search-Tradeoff/blob/c86ed63a4393182563e294326f7dbed0d9c1504c/science/cavity_walk.md) has a baseline $`b_y`$ per group and a witness $`w_{y,s}`$ and cavity $`v_{y,s}`$ per active slot. Its ideal step uses a sweep of marked forward probes, a cavity inverse probe, a fixed mixer and a uniform baseline reflection. To realize that step with nuisance:

- The baseline and every witness of group $`y`$ have anchor $`y`$ throughout the sweep. At active offset $`s`$, apply the known two-level Hadamard on the baseline and matching witness, query at $`y\oplus s`$ with activation one only on the matching witness, and undo the Hadamard. At dummy offset 4 use activation zero on every branch.
- The cavity for candidate $`x'=y\oplus s`$ instead has anchor $`x'`$. At each forward offset $`r`$ it routes to $`x'\oplus r`$ with activation zero. All other nonactive forward branches use activation zero with their prescribed routing, not a skipped call.
- Make one ordinary inverse at each branch's untranslated anchor, with activation one on cavity states only. Then apply the known mixer and uniform baseline reflection.

The address routing is uncomputed after each physical invocation. Nuisance phases commute with each baseline/witness Hadamard because both mixed states have the same current queried address. Cavity states are not mixed until after the inverse. Thus five forwards and one inverse realize the ideal grouped walk up to the common scalar $`e^{4ih_{\emptyset}}`$. The mark acts on exactly its active witness and its inverse on the cavity. Routing the cavity inverse at the group anchor rather than the candidate address would generally be incorrect.

From the uniform four-baseline initial state, the marked baseline initially has amplitude $`1/2`$. The marked forward probe creates witness amplitude $`(z-1)/4`$. The witness/cavity mixer preserves its norm, and the last reflection acts only on baselines. Therefore one step yields the correct address with probability

```math
p=\frac{|z-1|^2}{16}\ge\frac{1}{16}.
```

On the null no witness or cavity is populated. Eighteen independent one-step trials give marked-case success at least $`1-(15/16)^{18}\gt2/3`$; return none if no witness/cavity is seen. This finite guarantee uses at most 90 forwards and 18 inverses.

## 4. Linear arrays give larger exact groups

Take $`k=\lceil\log_2(n+1)\rceil`$ and choose $`n`$ distinct nonzero columns in $`\mathbb F_2^k`$ spanning it. Let $`L`$ be the space of induced length-n binary words, of size $`M=2^k`$. Every singleton and pair character has zero sum on $`L`$. This is the standard strength-two array used for the original forward-only cleaner.

Use all offsets of $`L`$ as active slots, plus one extra copy of zero as dummy. With complementary subspace anchors the active slots cover all addresses exactly once. The inverse at each anchor gives the signed cancellation identity. The physical step above extends unchanged.

The ideal grouped walk requires order $`\sqrt{N/M}`$ steps for bounded-error search, using $`M+1`$ forwards and one inverse per step. Its uniform-phase guarantee is proved in the [sister walk](https://github.com/GoGoKo699/Phase-Uncertain-Search-Tradeoff/blob/c86ed63a4393182563e294326f7dbed0d9c1504c/science/cavity_walk.md). Thus

```math
F=O(\sqrt{NM})=O(\sqrt{Nn}),\qquad
I=O(\sqrt{N/M})=O(\sqrt{N/n}).
```

Extend $`L`$ to obtain larger power-of-two group sizes; a larger linear space preserves degree-two cancellation. A direct scan handles bounded group counts without inverses: at a fixed candidate prepare the activation register in the plus state, query forward and measure plus/minus. Nuisance is global for this test, while the mark gives minus with probability at least one quarter. Repeated full scans give bounded error and zero false positives.

## 5. Fixed-sweep obstruction, not a general converse

For a translation schedule with $`m\gt1`$ forward offsets and one inverse at zero, use the sign vector

```math
v(a)=(1,\chi_{\{1\}}(a),\ldots,\chi_{\{n\}}(a))^T.
```

Exact cancellation requires the forward moment matrix

```math
\sum_{s\in S}v(s)v(s)^T=(m-1)I_{n+1}+J_{n+1},
```

where $`J_{n+1}`$ is the all-ones matrix. Its rank is $`n+1`$ and it is a sum of $`m`$ rank-one matrices, so $`m\ge n+1`$. For $`m=1`$ paired activation and deactivation at the same address give balanced clean access, but not many distinct slots.

There is a related obstruction without translations. Restrict to deterministic lists with one inverse anchor per branch and a common signed moment matrix

```math
K=\sum_{j=1}^m v(a_j)v(a_j)^T-v(y)v(y)^T.
```

Assume the inverse cavity anchors cover every candidate and each group's baseline list probes its active candidates. These are architectural hypotheses, not consequences of general query access.

For $`m\lt n`$, $`\mathrm{rank}(K)\le m+1\lt n+1`$. The sign vectors span the full space, so some inverse anchor has sign vector outside the range of $`K`$. Positive semidefiniteness of $`K+v(y)v(y)^T`$ at that anchor implies $`K`$ is positive semidefinite: otherwise adjust a negative-form vector of $`K`$ by a kernel vector to make it orthogonal to $`v(y)`$, retaining a negative form for the purported positive matrix. Thus $`r=\mathrm{rank}(K)\le m-1`$, since this rank-one update increases rank by one.

Let $`P`$ project onto the kernel of $`K`$. For every list,

```math
\sum_{j=1}^m\|Pv(a_j)\|^2=\|Pv(y)\|^2\le n+1.
```

A uniform address obeys $`\mathbb E_a[v(a)v(a)^T]=I_{n+1}`$. Its expected squared norm outside the kernel is $`r`$, so at most a fraction $`3r/(n+1)`$ of addresses have squared norm of the projection onto the kernel at most $`2(n+1)/3`$, by Markov's inequality. Each baseline list can contain at most one address **above** this threshold. The number of groups required for full coverage is at least $`N(1-3r/(n+1))`$. For $`m=O(\sqrt n)`$ this is order $`N`$ rather than order $`N/m`$.

These exact moment arguments exclude only short common-moment fixed sweeps of the specified kind. Arbitrary search algorithms need not satisfy their premises.

## 6. Forward calibration and task-specific cancellation

The obstruction is bypassed in the sister's [randomized regrouping construction](https://github.com/GoGoKo699/Phase-Uncertain-Search-Tradeoff/blob/main/science/random_regrouping.md). Here is its phase-calibration ingredient.

Write the degree-two phase in Boolean coordinates, modulo the unobservable constant:

```math
h(a)-h(0)=\sum_i\ell_i a_i+\sum_{i\lt j}q_{ij}a_i a_j.
```

Let $`\phi_i=h(e_i)-h(0)`$ and $`\phi_{ij}=h(e_i+e_j)-h(0)`$ modulo $`2\pi`$. The coefficients are $`\ell_i=\phi_i`$ and $`q_{ij}=\phi_{ij}-\phi_i-\phi_j`$ modulo $`2\pi`$. One forward call realizes the controlled relative phase at a specified address by routing to that address or zero with activation zero in both branches. The mark never affects calibration. Integer powers in phase estimation require their full count of paid forwards.

Estimate each circular phase to precision $`\eta=\varepsilon/(4n^2)`$ using repetition and a circular cluster so that the joint good event has probability at least 0.99. The linear errors are at most $`\eta`$, the quadratic coefficient errors at most $`3\eta`$, modulo $`2\pi`$. Every address residual phase after applying the estimated known correction obeys $`|r_a|\le\varepsilon`$ modulo the common phase. The hard forward-only calibration cost is

```math
O(n^4\log(n+1)/\varepsilon).
```

Choose $`\varepsilon=N^{-1/4}n^{-2}`$, giving cost $`o(\sqrt N)`$. Calibration alone is not sufficiently accurate to substitute a corrected query at every step of ordinary coherent amplification. The sister construction reshuffles independently each cycle, transports the marked stationary state to persistent local registers between groupings, and cancels the mean first-order residual on the relevant subspace up to terms proportional to its small baseline coupling and the finite population correction. The independently random reference has activation zero; all matching local calls and correction calls are charged. The averaged state-vector analysis controls the remaining linear and quadratic errors at the stated precision; measurement success follows from Jensen's inequality. It is a task-specific proof, not a uniform channel approximation.

With $`m=\Theta(\sqrt n)`$ slots per group, each cycle uses $`3m+2`$ forwards and five inverses; order $`\sqrt{N/m}`$ cycles suffice. Including calibration,

```math
F=O(\sqrt N\,n^{1/4}),\qquad
I=O(\sqrt N/n^{1/4}).
```

The [full proof](https://github.com/GoGoKo699/Phase-Uncertain-Search-Tradeoff/blob/main/science/random_regrouping.md) treats smaller group sizes by randomized regrouping, larger sizes by the signed-array method, and exchanges directions for the opposite asymmetry. The original clean-oracle product converse remains valid by restricting to $`h=0`$. Together the constructions establish the directional frontier $`(F+1)(I+1)=\Theta(N)`$, in the sense of universal necessary and sufficient constant-factor product budgets despite static quadratic nuisance. This does not optimize known gates or physical oracle construction.

**Ownership and separation.** The Walsh/orthogonal-array mechanism and full-channel converse belong to this repository. The grouped cavity dynamics, resonance transport, randomized amplification and directional search theorem are developed in the sister repository. Neither the search upper bound nor its converse changes the original forward-only clean-channel theorem.
