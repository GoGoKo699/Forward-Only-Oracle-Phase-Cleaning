# Unrestricted forward-query converse

This lower bound is about compiling a **channel** for the caller's arbitrary input, not rephasing a particular probe or a particular pulse sequence. It allows adaptive measurements, arbitrary known coherent controls, arbitrary finite auxiliary systems, and a final quantum output. Only forward oracle calls are charged here; no inverse, free calibration data, or oracle-dependent interleaving operations are supplied. All calls on every branch count toward a hard cap $`T`$. The result does not require the compiler to use address translations, to keep its logical input in the oracle's address port, or to use the construction in [the model](model.md).

## Statement

Let $`1\le d\le n`$ and define the binary moment dimension

```math
B_d(n)=\begin{cases}
\displaystyle\sum_{j=0}^{k}\binom{n}{j}, &d=2k,\\[4pt]
\displaystyle 2\sum_{j=0}^{k}\binom{n-1}{j}, &d=2k+1.
\end{cases}
```

For the uniform half-diamond error $`\delta`$ of the compiled channel relative to the ideal ordinary bit-oracle channel, any such compiler satisfies

```math
T\;\ge\; B_d(n)\frac{1-5\delta}{1-\delta}
\qquad (0\le\delta<1/5).
```

In particular, exact cleaning requires at least $`B_d(n)`$ calls; at $`\delta=1/64`$ the same lower bound holds multiplied by $`59/63`$. For fixed $`d`$, this proves the matching order $`\Theta_d(n^{\lfloor d/2\rfloor})`$ when combined with a translation schedule. The factor is a sufficient lower-bound constant; it is not a claim of exact optimal error versus queries.

The proof only needs the unknown Boolean-function alternatives $`f=0`$ and $`f=\delta_x`$ for each address $`x`$, where $`\delta_x(z)=1`$ if $`z=x`$ and zero otherwise. Thus, even this very sparse family needs the stated number of calls to compile its clean channel uniformly. A procedure that merely distinguishes or searches the alternatives, instead of returning the correct channel on entangled inputs, has a different task.

## 1. Fourier histories and moment fibers

Write $`\chi_S(x)=(-1)^{\sum_{i\in S}x_i}`$. The unknown phase gate has an independent real angle for each subset $`S`$ of size at most $`d`$. These angles are fixed across all calls in one invocation. Because the gate depends periodically on each angle, take their normalized Haar integral on the full parameter torus. This is a mathematical averaging in a worst-case lower bound, not an assumption that a physical device resamples phase on every call.

Purify the compiler, including its internal measurements and classical flags. Classical control of subsequent operations can be represented by known coherently controlled interleavings. A branch that stops may bypass the remaining call slots. We may even give the compiler coherent bypass control as an additional capability for this lower bound, provided an active call is counted and the unknown constant phase coefficient is included. The purified circuit for a fixed Boolean function is an isometry $`A_{f,\theta}`$ from the logical input to logical output plus a common environment, with the actual compiled channel obtained by tracing out that environment. Isometries, fixed ancillas, and deferred measurements are enough to represent the allowed operations.

To expand a call, decompose it into the projectors onto its computational-basis addresses. The active term at address $`z`$ multiplies the known address and target transformation by

```math
e^{i\sum_{|S|\le d}\theta_S\chi_S(z)},
```

and uses $`f`$ only at $`z`$. A skipped term introduces no phase and uses no oracle value. Expanding every slot, including all known intervening operations, gives a finite trigonometric Fourier expansion

```math
A_{f,\theta}=\sum_{\nu}e^{i\langle\nu,\theta\rangle}A_{f,\nu},
\qquad
\nu_S=\sum_{t\text{ active}}\chi_S(z_t).
```

Histories can have repeated addresses, and $`\nu_\varnothing`$ is their active call count. For fixed ordinary calls this count is fixed; the coordinate also distinguishes different active counts if bypass control is given. Each coefficient sums all its compatible histories, with no assumption of decoherence among histories of the same frequency.

For a realizable frequency $`\nu`$, its moment fiber is the family of address multisets with these moments, including multiplicities. Let $`R(\nu)`$ be the union of the addresses in **all** such histories of length at most $`T`$. Use the empty set for unrealizable frequencies. This is a structural union, not a measured history and not a classicalization of the coherent algorithm. Because every term in a coefficient uses the function only at its own addresses,

```math
x\notin R(\nu)\quad\Longrightarrow\quad
A_{0,\nu}=A_{\delta_x,\nu}.
```

The statement remains true even when the amplitudes of the terms depend on earlier oracle outputs. Those earlier outputs occur at addresses already in the term, where the two functions agree. In particular, this equality is not an assumption that the support of a physical query is independent of $`f`$.

## 2. A tagged Choi test controls the Fourier mass

Put $`N=2^n`$. For the zero function, the clean oracle is the identity. Define the environment vectors

```math
a_x(\theta)=(\langle x,0|\otimes I)A_{0,\theta}|x,0\rangle,
\qquad
 g(\theta)=\frac1N\sum_x a_x(\theta).
```

Each $`\|a_x(\theta)\|\le1`$ by isometry. Consider the reference-entangled input

```math
|\Omega\rangle=\frac1{\sqrt N}\sum_x |x,0\rangle\otimes|x\rangle_R.
```

Under the ideal zero-function channel the output is $`|\Omega\rangle`$. The component of the *purified actual* output along this target has environment vector exactly $`g(\theta)`$. The half-diamond bound controls the difference in probabilities of any event on this input; the projection onto the target has ideal probability one. Consequently, for every $`\theta`$,

```math
\begin{aligned}
\|g(\theta)\|^2&\ge1-\delta,\\
\frac1N\sum_x\|a_x(\theta)-g(\theta)\|^2
 &=\frac1N\sum_x\|a_x(\theta)\|^2-\|g(\theta)\|^2
 \le\delta.
\end{aligned}
```

This is where channel coherence matters. Testing separately on classical addresses would not force the environment vectors to be mutually close.

Now set

```math
b_x(\theta)=(\langle x,0|\otimes I)A_{\delta_x,\theta}|x,0\rangle.
```

The ideal marked-function output on this input is $`|x,1\rangle`$, orthogonal to $`|x,0\rangle`$. Applying the half-diamond bound to the latter event gives $`\|b_x(\theta)\|^2\le\delta`$ at every phase. On a Fourier frequency whose fiber does not contain $`x`$, the earlier equality of coefficients gives $`(a_x)_\nu=(b_x)_\nu`$.

Let $`P_x`$ denote the orthogonal Fourier projection in the Hilbert space of square-integrable environment-valued functions of $`\theta`$, retaining the frequencies with $`x\notin R(\nu)`$. Use normalized torus measure and denote its squared norm by $`\|\cdot\|_{L^2}^2`$. Parseval and the triangle inequality in the direct sum over $`x`$ give

```math
\begin{aligned}
\left(\frac1N\sum_x\|P_xg\|_{L^2}^2\right)^{1/2}
&\le\left(\frac1N\sum_x\|P_x(g-a_x)\|_{L^2}^2\right)^{1/2}
 +\left(\frac1N\sum_x\|P_x b_x\|_{L^2}^2\right)^{1/2}\\
&\le2\sqrt\delta.
\end{aligned}
```

Equivalently, writing $`g_\nu`$ for the Fourier coefficients of $`g`$,

```math
\boxed{\sum_\nu\|g_\nu\|^2
\left(1-\frac{|R(\nu)|}{N}\right)\le4\delta,\qquad
\sum_\nu\|g_\nu\|^2\ge1-\delta.}
```

This is a nonnegative mass bound. It does not discard same-frequency interference, use a bound on an individual query amplitude, or condition on successful trials.

## 3. Moment rank bounds the coverage of each fiber

First take $`d=2k`$. Define the real feature vector

```math
v(z)=(\chi_S(z))_{|S|\le k},\qquad B=B_{2k}(n).
```

The characters are an orthonormal family on the uniform cube, so $`\mathbb E_z[v(z)v(z)^\mathsf T]=I_B`$ and $`\|v(z)\|^2=B`$. Every history in a fixed fiber has the same positive semidefinite matrix

```math
M_\nu=(\nu_{S\triangle S'})_{|S|,|S'|\le k}
      =\sum_{t\text{ active}}v(z_t)v(z_t)^\mathsf T.
```

All these matrix entries are available because the symmetric difference has size at most $`2k`$. The rank is at most the length of any realizing history, hence at most $`T`$. A sum of real positive semidefinite rank-one matrices has range equal to the span of its generating vectors. Accordingly $`v(z)`$ lies in the same range whenever $`z\in R(\nu)`$, even if realizing histories vary with $`z`$. If $`\Pi_\nu`$ projects onto that range, uniform-cube averaging implies

```math
B\frac{|R(\nu)|}{N}
\le\mathbb E_z\|\Pi_\nu v(z)\|^2
=\operatorname{tr}\Pi_\nu\le T.
```

For odd degree $`d=2k+1`$, write $`z=(w,b)`$ where $`b\in\{0,1\}`$ is the last address bit. Split the features of degree at most $`k`$ on the other $`n-1`$ bits into two disjoint blocks, taking

```math
v'(w)=(\chi_S(w))_{S\subseteq[n-1],\ |S|\le k},\qquad
\widetilde v(z)=e_b\otimes v'(w),\qquad B'=\sum_{j=0}^k\binom{n-1}{j}.
```

The block $`b`$ of the moment matrix has entries

```math
(M_{\nu,b})_{S,S'}
 =\frac{\nu_{S\triangle S'}+(-1)^b\nu_{(S\triangle S')\cup\{n\}}}{2}.
```

This follows by writing the indicator of the last bit as $`(1+(-1)^b\chi_{\{n\}})/2`$. Thus both blocks are fixed by the frequency, and together their rank is at most $`T`$. For the split features $`\|\widetilde v(z)\|^2=B'`$ and $`\mathbb E_z[\widetilde v(z)\widetilde v(z)^\mathsf T]=I_{2B'}/2`$. The same range argument gives

```math
\frac{|R(\nu)|}{N}\le\frac{T}{2B'}=\frac{T}{B_{2k+1}(n)}.
```

Both arguments therefore prove $`|R(\nu)|/N\le T/B_d(n)`$. If $`T\ge B_d(n)`$, the stated converse is automatic. Otherwise combine this coverage bound with the nonnegative Fourier mass inequality:

```math
(1-T/B_d(n))(1-\delta)\le4\delta.
```

Rearranging proves the claimed robust converse. This proof uses an explicit tagged input and elementary Hilbert-space estimates; it does not depend on a continuity theorem for Stinespring dilations.

## 4. Exact moment-fiber characterization

At $`\delta=0`$, the nonnegative Fourier mass inequality and nonzero total mass imply that at least one realizable frequency has $`R(\nu)=\{0,1\}^n`$. This proves the necessity of a covering fiber for an arbitrary exact compiler. Its histories all have length $`L=\nu_\varnothing\le T`$.

Conversely, given one covering fiber of length $`L`$, for each address $`x`$ choose a known history $`H_x`$ in that fiber containing $`x`$. Reorder it so that its first address is $`x`$; the moments do not change. On a superposition of logical addresses, use the first call on the caller's answer, then coherently compute the successive chosen addresses of $`H_x`$ into a scratch port, call with the reusable answer state $`|+\rangle`$, and uncompute that address lookup at each step. Every branch acquires the same phase $`e^{i\langle\nu,\theta\rangle}`$ while only the first call modifies the caller's answer. The lookup and dummy register return to input-independent states. This realizes the clean channel with $`L`$ calls.

The exact optimum is consequently the minimum length of a single covering moment fiber. A covering fiber need not contain a translation design. Its generic reversible lookup may be exponentially expensive; the efficient code construction has a separate known-gate accounting. At full degree $`d=n`$, all Walsh moments determine the address histogram uniquely by inversion. Hence a covering fiber has at least $`N`$ visits. The same observation bounds $`|R(\nu)|\le T`$ in the robust proof, giving $`T\ge N(1-5\delta)/(1-\delta)`$.

## Scope

The arguments use all outcome records and the actual output channel with its environment discarded. They do not characterize algorithms with postselected success, supplied inverse calls, oracle-dependent external controls, a changing phase table, or a different target such as estimating $`f`$ on a classical distribution. The exact and robust bounds concern dimensionless forward-oracle call counts; they do not infer physical oracle duration or hardware synthesis costs.
