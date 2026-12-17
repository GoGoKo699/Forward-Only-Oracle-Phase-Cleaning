# A coding-theoretic forward cleaning circuit

The construction uses bit flips and a dummy answer that is invariant under the Boolean XOR. It neither estimates the unknown angles nor attempts to implement the inverse of the supplied operation.

## 1. Translation pulses without additional oracle access

Write $`X^a\lvert x\rangle=\lvert x\oplus a\rangle`$ for a known translation of the address by $`a\in\mathbb F_2^n`$. Let $`A=(a_1,\ldots,a_L)`$ be a known list of translations, including $`a_1=0`$. The list may have repeats. If it satisfies

```math
\sum_{t=1}^L\chi_S(a_t)=0
\qquad\text{for every nonempty }S\in\mathcal S,
```

the following sequence implements the clean oracle exactly.

1. Initialize one additional answer qubit in $`\lvert+\rangle`$.
2. For the first translation $`a_1=0`$, send the caller's address and answer through the supplied forward oracle. This performs the desired bit flip and acquires the phase at the actual address.
3. For every subsequent translation, apply $`X^{a_t}`$ to the caller's address, invoke the physical oracle using the dummy answer, and apply $`X^{a_t}`$ again to return the address. Route the caller's logical answer around the physical oracle port at these steps.

The bit operation of each dummy call fixes the dummy answer: $`X^{f(x\oplus a_t)}\lvert+\rangle=\lvert+\rangle`$. Thus the address returns after every translation and no function-dependent garbage is left. Across the full list, the phase on each address is

```math
\begin{aligned}
\sum_{t=1}^L\sum_{S\in\mathcal S}\theta_S\chi_S(x\oplus a_t)
&=\sum_{S\in\mathcal S}\theta_S\chi_S(x)
                  \sum_{t=1}^L\chi_S(a_t)\\
&=L\theta_\varnothing.
\end{aligned}
```

It is independent of the input. The global phase has no effect on the requested channel. The dummy remains in its initialized state and can be returned to zero by a Hadamard. The calculation is a coherent basis-state identity, so it holds as well for superpositions and reference-entangled inputs.

The list is a binary orthogonal array of strength $`d`$ when the full degree-$`d`$ family is required: every projection onto at most $`d`$ coordinates contains each bit pattern equally often. Walsh Fourier inversion gives the equivalence between this balance and the vanishing moments above. Translation by a fixed bit string preserves the balance, so any such array may be shifted to include a zero row.

## 2. Linear schedules and binary BCH checks

A convenient list consists of every element of a known binary linear subspace $`W\subseteq\mathbb F_2^n`$ once. For the characteristic vector of a set $`S`$,

```math
\sum_{a\in W}\chi_S(a)=
\begin{cases}
|W|,& S\in W^\perp,\\
0,& S\notin W^\perp.
\end{cases}
```

Here membership denotes membership of the characteristic vector in the binary dual. It follows by pairing each $`a`$ with $`a\oplus b`$ for any $`b\in W`$ with $`\chi_S(b)=-1`$. Thus it suffices for the dual to have no nonzero word of weight at most $`d`$.

For even degree $`d=2k\ge2`$, take $`m=\lceil\log_2(n+1)\rceil`$ and choose distinct nonzero elements $`\alpha_1,\ldots,\alpha_n`$ of the field $`\mathbb F_{2^m}`$. Construct a binary matrix $`H`$ by expanding the entries of its $`i`$-th field column

```math
(\alpha_i,\alpha_i^3,\ldots,\alpha_i^{2k-1})^{\mathsf T}
```

into fixed binary coordinates. The resulting number of binary rows is $`mk`$. Set $`W=\mathrm{rowspan}_{\mathbb F_2}(H)`$.

To see the minimum-distance property, suppose a nonempty subset of $`r\le2k`$ distinct columns sums to zero. Then the field power sums of the corresponding $`\alpha_i`$ vanish at all odd exponents $`1,3,\ldots,2k-1`$. Squaring these identities in characteristic two gives vanishing power sums at the even exponents as well, throughout $`1,\ldots,2k`$. The square evaluation matrix with entries $`\alpha_i^j`$, with $`j=1,\ldots,r`$, is invertible: it is a Vandermonde matrix multiplied by the nonzero diagonal entries $`\alpha_i`$. It cannot annihilate the all-ones vector. This contradiction rules out every dual word of weight at most $`2k`$.

The rowspace has at most $`2^{mk}`$ elements. For odd degree $`d=2k+1`$, append the all-ones row to the preceding matrix. The original rows already exclude nonzero dependencies of weight at most $`2k`$, and the appended row excludes odd weights. The schedule has size at most $`2^{mk+1}`$. For $`d=1`$, just use the zero string and the all-ones string. This is a complement echo. For $`d=0`$, the one genuine call is already correct up to a global phase.

These are standard binary code and orthogonal-array techniques. Their relationship to dynamical decoupling and the distinct oracle-restoration converse is discussed in [related work](../references/RELATED_WORK.md).

## 3. Explicit finite families

For degree two and $`n=2^m-1`$, the field columns enumerate every nonzero binary $`m`$-vector, and their rowspace has size $`2^m=n+1`$. The [arbitrary-protocol converse](converse.md) shows that no protocol can use fewer exact calls at these sizes.

For degree three and $`n=2^m\ge4`$, a tighter affine version labels all $`n`$ columns by the vectors $`(1,a)`$, with $`a\in\mathbb F_2^m`$. Odd collections cannot sum to zero because of the leading one; two distinct columns cannot sum to zero either. The rowspace has rank $`m+1`$, hence precisely $`2n`$ translations. Again this saturates the converse.

In both cases the schedule is explicit. No search over exponentially large function-dependent tables or estimate of an unknown phase is required.

## 4. Circuit and classical work

The binary matrix and a rowspace basis are known classical data independent of the nuisance angles and $`f`$. One can enumerate the rowspace by XOR combinations of that basis; the resulting translations become ordinary single-qubit bit flips in the circuit. Field arithmetic, Gaussian elimination and schedule generation use polynomial classical computation in $`n`$ for fixed $`d`$, with the explicit schedule containing $`nL`$ bits.

There are exactly $`L`$ physical forward calls, one of which carries the real answer. Each translation and its undo use at most $`2n`$ known X gates per call, plus constant known routing or SWAP operations for the real or dummy answer port. A single extra qubit is initialized to the plus state and returned, with no growing quantum store. Thus the known elementary-gate overhead is $`O(nL)`$ in an ideal non-geometric gate-count model. This accounts for the known gates independently of whatever physical cost is incurred by the supplied oracle. Fault tolerance, physical layout, timing errors and loading of an unknown classical function are not included in this query model.

For fixed $`d`$, these explicit schedules have $`L=O_d(n^{\lfloor d/2\rfloor})`$. The full-cube list is always another exact schedule, of length $`2^n`$. The [general fiber construction](exact-fibers.md) is a different, query-optimal existence criterion; unlike the linear code schedule it need not have efficient known-gate implementation.
