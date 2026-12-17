# Model and principal results

## Supplied operation

The logical address is an $`n`$-bit string ($`n\ge1`$), written $`x\in\mathbb F_2^n`$. The unknown Boolean function $`f:\mathbb F_2^n\to\{0,1\}`$ need satisfy no further promise. The clean bit oracle would be

```math
U_f\lvert x,y\rangle=\lvert x,y\oplus f(x)\rangle.
```

Instead, each physical forward call supplies the unitary

```math
V_{f,\theta}=(D_\theta\otimes I)U_f,
\qquad
D_\theta\lvert x\rangle=
\exp\!\left(i\sum_{S\in\mathcal S}\theta_S\chi_S(x)\right)\lvert x\rangle,
\qquad
\chi_S(x)=(-1)^{\sum_{j\in S}x_j}.
```

The support family $`\mathcal S\subseteq 2^{[n]}`$ is known. All coefficients $`\theta_S`$ are arbitrary unknown real angles modulo $`2\pi`$, including an optional overall phase. Both the angles and the unknown function remain fixed throughout the invocation of the cleaning protocol. The main family is every subset of size at most $`d`$, with $`0\le d\le n`$. Equivalently, the nuisance is an unknown commuting address Hamiltonian with terms proportional to products of at most $`d`$ Pauli Z operators, exponentiated for the supplied gate.

Include the empty set in the moment bookkeeping. Its character is one; for ordinary, unconditionally issued forward calls the resulting phase is global and irrelevant. If controlled bypasses are supplied, the constant phase is treated as another unknown coefficient, since bypassing a gate can make its phase relative. The main construction needs neither controlled access nor bypasses.

## Target and charged resources

The output is the **ordinary clean bit-oracle channel** $`\mathrm{Ad}_{U_f}`$, acting on arbitrary logical address and answer registers and preserving their coherence with an inaccessible reference. We use the half-diamond error convention

```math
\delta=\frac12\left\|\mathcal C_{f,\theta}
   -\mathrm{Ad}_{U_f}\right\|_\diamond,
\qquad \mathrm{Ad}_W(\rho)=W\rho W^\dagger.
```

The guarantee holds uniformly over all promised $`f,\theta`$. In particular, it is neither an average-parameter criterion nor success conditional on a herald. The exact case is $`\delta=0`$. The error on any measurement event is at most $`\delta`$.

The resource $`T`$ is the hard cap on physical oracle calls, including all dummy-answer calls. We allow arbitrary oracle-independent processing, initialized workspace, intermediate measurements, and classical feedforward with this same hard cap on every branch. Unconditional output includes every branch. The lower bounds also cover charged coherent bypasses and parallel calls, with each physical port use charged separately. The proof's padding of branches is only an analysis device. The supplied access contains no inverse, adjoint, fractional power, generator, calibration samples, or function description. Other operations are ideal in this model.

Known gates, work registers and classical schedule construction are counted separately in the efficient implementation. There is no QRAM or free access to a function table; the physical oracle is supplied, and its own synthesis cost is not inferred from the query theorem.

## Query-cost law

For the full degree family define the dimension bound

```math
B_{2k}(n)=\sum_{j=0}^k\binom nj,
\qquad
B_{2k+1}(n)=2\sum_{j=0}^k\binom{n-1}{j}.
```

For any $`0\le\delta\lt1/5`$, every protocol in the stated model satisfies

```math
T\ge B_d(n)\frac{1-5\delta}{1-\delta}.
```

For positive degree, the [converse](converse.md) proves this by recording Fourier moments of all possible query histories. At degree zero, a zero-call channel cannot distinguish the two constant functions on a basis answer, while one call is already exact. It applies to unrestricted coherent processing, not just a pulse or translation schedule.

Conversely, one can clean the oracle exactly using bit translations specified by a classical binary code. Let $`m=\lceil\log_2(n+1)\rceil`$. The [explicit construction](construction.md) uses at most

```math
T\le
\begin{cases}
2^{mk},&d=2k,\\
2^{mk+1},&d=2k+1,
\end{cases}
```

and at most the full-cube alternative of $`2^n`$ calls. It uses only one reusable dummy answer qubit and $`O(nT)`$ known elementary gates apart from the unknown oracle itself. In particular, for fixed $`d`$ as $`n\to\infty`$, the minimum exact call count and the minimum call count at any fixed $`\delta\le1/64`$ both obey

```math
T_{\rm opt}=\Theta_d\!\left(n^{\lfloor d/2\rfloor}\right).
```

The subscript indicates that multiplicative constants may depend on the fixed degree. It is not a uniform-in-degree estimate in a joint large-$`d,n`$ limit; there the displayed finite bounds remain applicable.

## Exact special cases and scope

| Phase family | Exact statement |
| --- | --- |
| Constant only | One physical call suffices. |
| All singleton terms | Exactly two calls for $`n\ge1`$. |
| All terms of degree at most two | At least $`n+1`$ calls; equality iff a Hadamard matrix of order $`n+1`$ exists (for $`n\ge2`$). |
| All terms of degree at most three | Exactly $`2n`$ calls when $`n=2^m\ge 4`$. |
| All terms of degree at most $`n-1`$ | Exactly $`2^{n-1}`$ calls. |
| All address-dependent terms | Exactly $`2^n`$ calls. |

The [exact characterization](exact-fibers.md) also gives a finite moment-fiber criterion for any known support family, the tight-design conditions, a finite coefficient alphabet extension, and the change when inverse access is supplied. The [graph result](topology.md) treats unknown single-qubit phases and selected pair interactions rather than every pair.

This is a universal supplied-oracle cleaning result. It does not assert the same lower bound for a specific downstream decision problem; nor does it cover independent angle drift between calls, noncommuting nuisance dynamics or response-register corruption. In the approximate theorem the unknown coefficients range over the full independent angle torus (or the separately stated discrete alphabet), not a small calibrated neighborhood. See [interpretation and limits](interpretation.md) and [related work](../references/RELATED_WORK.md).
