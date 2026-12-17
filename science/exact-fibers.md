# Exact phase cleaning: the moment-fiber criterion

For a known support family of Walsh characters, this page characterizes the exact query optimum, not just the length of a proposed bit-translation schedule. It also develops sharp boundary cases, tight orthogonal arrays, and two qualified changes of the access model.

## 1. Histograms and moments

Let $`N=2^n`$. For a multiset of $`L`$ addresses, let $`h=(h_x)_{x\in\mathbb F_2^n}`$ count its occurrences. Its moment vector is

```math
\nu_S(h)=\sum_x h_x\chi_S(x),\qquad S\in\mathcal S.
```

We include the constant moment $`\nu_\varnothing=L`$. Define the moment fiber and its address coverage by

```math
\begin{aligned}
\mathcal H(\nu)&=\left\{h\in\mathbb Z_{\ge0}^{N}:
                             \nu(h)=\nu\right\},\\
R(\nu)&=\bigcup_{h\in\mathcal H(\nu)}\{x:h_x\gt0\}.
\end{aligned}
```

The fiber includes all combinatorially possible histories, without any restriction based on their amplitude in a particular quantum circuit. More than one histogram may belong to a fiber, and its union of supports can be far larger than the number of addresses in any one histogram.

## 2. Characterization theorem

In the continuous independent-angle model of [the model page](model.md),

```math
T_{\rm exact}=\min\{\nu_\varnothing:
                               R(\nu)=\mathbb F_2^n\}.
```

**Necessity.** Purify a putative exact protocol, retaining all its classical records in the environment. Its isometry has a Fourier expansion in the independent angles. As in the [converse](converse.md), a Fourier component at frequency $`\nu`$ is a sum of histories with that moment vector. An address outside $`R(\nu)`$ is never queried in any term of this component. Therefore the component is unchanged between the zero function and the function that is one only at that address.

For the zero function, exact implementation of the identity channel implies that the purified isometry is $`I\otimes\lvert g_\theta\rangle`$, where the unit environment vector is independent of the logical input. Hence at least one Fourier coefficient $`g_\nu`$ is nonzero. If $`x\notin R(\nu)`$, then on the input $`\lvert x,0\rangle`$ the same component must also occur for the single-spike function $`f=\mathbf1_{\{x\}}`$. That function must map this input to $`\lvert x,1\rangle`$ exactly, so the output component projected onto $`\lvert x,0\rangle`$ is zero. For the zero function the same projection equals $`g_\nu\ne0`$. This contradiction proves that the selected fiber covers all addresses. Its length is at most the hard query budget.

**Sufficiency.** Fix any covering fiber with length $`L`$. For every address $`x`$, choose one realizing histogram containing $`x`$, and order that multiset with $`x`$ first. This defines a list of known addresses $`a_1(x),\ldots,a_L(x)`$, with $`a_1(x)=x`$. The compiler can hold the logical address in place, make the genuine first call with the logical answer, and reversibly compute each subsequent address from the preserved logical address into initialized scratch. It calls the physical oracle there with the plus dummy answer and uncomputes the scratch. The total phase is

```math
\exp\!\left(i\sum_{S\in\mathcal S}\theta_S\nu_S\right),
```

which is independent of the logical address. The scratch and dummy return, and the exact clean channel is obtained in $`L`$ forward calls.

These known maps may be implemented by explicit address-controlled Boolean gates. No unknown function values or QRAM are supplied. A straightforward truth-table implementation can require exponentially many known gates in $`n`$; the theorem characterizes query count, not efficient gate synthesis for every fiber. The [binary-code translation construction](construction.md) has a separate efficient known-gate guarantee.

The characterization explains why restricting a converse to a single shared translation list is not justified: arbitrary feasible fibers may use different histograms for different addresses.

## 3. The highest-degree boundaries

When all degrees up to $`n`$ are present, the full Walsh transform of a histogram is known. Orthogonality of the characters gives

```math
h_x=\frac1N\sum_{S\subseteq[n]}\nu_S\chi_S(x).
```

Thus every fiber contains at most one histogram. To cover every address it must have length at least $`N`$. The full-cube translation list attains that length, so the exact optimum is $`2^n`$. In fact, at uniform half-diamond error $`\delta\lt1/5`$ the frequency-coverage inequality in the [converse](converse.md), with $`|R(\nu)|\le T`$, also gives

```math
T\ge 2^n\frac{1-5\delta}{1-\delta}.
```

For the degree-$`n-1`$ family, the sole missing Walsh character is the full parity character. Any two integer histograms in the same fiber differ by

```math
h'_x-h_x=c\,\chi_{[n]}(x),\qquad c\in\mathbb Z.
```

The coefficient is an integer because each count difference is an integer and the character is plus or minus one. If $`c\ne0`$, changing between the two histograms requires at least one positive count at each address of one parity in one histogram. This costs at least $`N/2`$ calls. If $`L\lt N/2`$, then the fiber is a singleton and cannot cover the cube.

Conversely, the even-parity subgroup has size $`N/2`$ and its dual contains only zero and the full parity character. Translating by this subgroup cancels every nonconstant phase below degree $`n`$. Thus the exact optimum at degree $`n-1`$ is $`2^{n-1}`$. This also equals the bounded-error optimum for $`\delta\lt1/9`$: if $`T\lt N/2`$ then all fibers of length at most $`T`$ are singletons, and the converse would require

```math
(1-T/N)(1-\delta)\le4\delta,
```

which is impossible in the stated regime. The $`n=1,d=0`$ case agrees with the one-call global-phase result.

## 4. Saturating the dimension bound

For full even degree $`d=2k`$, let $`v(x)=(\chi_S(x):|S|\le k)`$ and $`B=B_{2k}(n)`$. The moment matrix of a covering fiber is positive semidefinite and fixed by its moments:

```math
M_{S,S'}=\nu_{S\triangle S'}
    =\sum_x h_x\chi_S(x)\chi_{S'}(x),
\qquad
M=\sum_x h_xv(x)v(x)^{\mathsf T},
```

for every realizing histogram. Since every address is in some realizing histogram, $`M\succeq v(x)v(x)^{\mathsf T}`$ for each $`x`$. The characters form an orthonormal family under the uniform distribution on the cube, so the vectors span the full feature space and $`M`$ is invertible. It follows that

```math
v(x)^{\mathsf T}M^{-1}v(x)\le1,
\qquad
\mathrm{Tr}(M^{-1})\le1.
```

The second inequality averages the first. On the other hand $`\mathrm{Tr}(M)=BL`$ and Cauchy--Schwarz applied to its positive eigenvalues gives $`\mathrm{Tr}(M^{-1})\ge B/L`$. At the tight length $`L=B`$ these inequalities force equality, and all eigenvalues coincide:

```math
M=L I_B.
```

Every nonempty subset of weight at most $`2k`$ is a symmetric difference of two distinct subsets of weight at most $`k`$. Therefore every nonconstant moment in the full degree family is zero. A realizing histogram is a binary orthogonal array of strength $`2k`$ and length $`B`$.

For odd degree $`d=2k+1`$, split addresses by their final bit. Each conditional block has the degree-$`k`$ feature family on the other $`n-1`$ bits, of dimension $`b=\sum_{j=0}^k\binom{n-1}{j}`$. The conditional moment matrices are fixed by the original degree-$`2k+1`$ moments because multiplication by the final-bit indicator adds at most one to the degree. The same trace argument forces at least $`b`$ calls in each block. At the tight length $`2b=B_{2k+1}(n)`$, both matrices are $`bI_b`$. The two conditional moments cancel in every nonconstant character of degree at most $`2k+1`$, including those involving the last bit. Thus a tight-strength odd-degree orthogonal array is necessary here as well.

Conversely, any orthogonal array of strength $`d`$ at length $`B_d(n)`$ gives a valid translation list, and therefore saturates the exact optimum. These are precisely the tight binary Rao-bound designs in this characterization; we do not assume that such arrays always exist.

For degree two, at length $`n+1`$ the feature matrix of an array has a constant column and one sign column per address bit. The columns are pairwise orthogonal, and the square matrix is Hadamard. A Hadamard matrix of this order can conversely be normalized to have an all-ones column; its remaining sign columns are a strength-two binary array. Consequently,

```math
T_{\rm exact}(n,2)=n+1
\quad\Longleftrightarrow\quad
\text{a Hadamard matrix of order } n+1\text{ exists}
\qquad(n\ge2).
```

The arbitrary-protocol characterization makes this a condition on oracle synthesis itself, not merely on existence of a particular class of pulse sequences. In particular the BCH construction attains equality at $`n=2^m-1`$. Absence of a tight array need not imply any particular next optimal length; the moment-fiber criterion, rather than the tight-design result, governs lengths above the bound.

## 5. If the unknown coefficients have a finite alphabet

This is a separate, stronger promise. Suppose each coefficient, including the constant if controlled bypass is admitted, is an independent unknown member of the common alphabet

```math
\theta_S\in\frac{2\pi}{q}\mathbb Z_q,\quad q\ge1,
\qquad r=\frac{q}{\gcd(q,2)}.
```

Here independence means every choice of the alphabet entries is allowed; each remains fixed over the protocol. Repeat the query at the actual input address $`r`$ times, one call with the real answer and the remaining calls with the plus dummy. The total phase contributions $`r\theta_S\chi_S(x)`$ are independent of the sign modulo $`2\pi`$, because $`2r\theta_S`$ is an integer multiple of $`2\pi`$. This exactly removes the relative phase, with $`r`$ forward calls. In particular, when $`q=2`$ the phases are already global and one call suffices.

For the converse, replace continuous Fourier analysis with Fourier analysis on the finite abelian coefficient group. A frequency is now its vector of moment residues modulo $`q`$. If $`T\lt r`$, two realizing integer moments in one residue class must have the same length: the constant moment is between zero and $`T\lt q`$. At a given length all moments are congruent to that length modulo two. Any nonzero difference of congruent moments is thus a multiple of both $`q`$ and two, of magnitude at least $`2r`$, whereas each difference has magnitude at most $`2T\lt2r`$. No alias is possible. For fixed unconditionally issued call counts the same parity argument applies without a physically meaningful constant phase. Therefore the rank and coverage converse still holds whenever $`T\lt r`$.

Combining the discrete converse with the exact repetition upper bound and the [binary-code](construction.md) upper bound gives, for the full degree-$`d`$ family,

```math
\min\!\left\{r,B_d(n)\frac{1-5\delta}{1-\delta}\right\}
   \le T_{\rm opt}
   \le \min\!\left\{r,2^{m\lfloor d/2\rfloor+(d\bmod 2)},2^n\right\},
\quad m=\lceil\log_2(n+1)\rceil.
```

This holds at exact error or uniform half-diamond error $`\delta\lt1/5`$. At any fixed $`d`$ and fixed $`\delta\le1/64`$, the order is $`\Theta_d(\min\{r,n^{\lfloor d/2\rfloor}\})`$. The result concerns a supplied common finite alphabet, not a limit obtained by rounding arbitrary continuous angles without paying the rounding error.

## 6. Inverse access changes the resource

If one ordinary physical inverse call is supplied as a separate capability, a forward call at the actual address with the real answer and an inverse call at that same address with the plus dummy answer cancel the nuisance exactly. This uses one paid call in each direction, with no calibration and no additional angle promise. Scalar global phase is harmless. This two-call implementation applies to every degree. Inverse access is explicitly absent from the main resource law; it is not synthesized for free by the forward schedule.
