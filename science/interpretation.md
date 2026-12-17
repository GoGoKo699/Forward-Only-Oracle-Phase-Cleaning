# Interpretation and physical resources

## Why a clean channel matters

A Boolean oracle can be correct on every classical input while failing as a quantum primitive. For each computational-basis address, the unknown diagonal factor merely multiplies the output ket by a phase. Measuring the address and its answer immediately cannot reveal that phase. In an algorithm that interferes different addresses, however, the relative phase changes the output.

The [project](../README.md) asks for the stronger result: restore the ordinary clean bit-query channel on arbitrary inputs of the address and response, even when entangled with a reference. A dummy answer in $`\lvert+\rangle`$ lets an ordinary bit-query invocation supply only the nuisance phase, because the XOR action fixes that answer. The one invocation using the caller's response supplies the unknown desired Boolean action. The subsequent phase-only invocations cancel its unwanted relative phases. No oracle inverse, controlled oracle, calibration of the coefficients, or free evaluation of $`f`$ is assumed for this construction.

The full-channel guarantee is stronger than successfully computing a property of $`f`$ in a particular algorithm. That distinction is also needed in the converse: it compares preserved coherent superpositions and the changed response at any one address.

## Query hierarchy

For fixed positive degree $`d`$ and increasing address-qubit count $`n`$, the optimal hard number of invocations of the supplied forward gate, at fixed sufficiently small uniform half-diamond error (for example, $`\delta\le 1/64`$), is

```math
T=\Theta_d(n^{\lfloor d/2\rfloor}).
```

| Unknown static phase terms | Forward-query consequence |
| --- | --- |
| Constant only | One call: the phase is irrelevant to the ordinary channel. |
| All single-site terms | Two complement-mask calls suffice exactly and are necessary exactly. |
| All terms through degree two or three | Linear in address-qubit count. |
| All terms through degree four or five | Quadratic in address-qubit count. |
| All arbitrary Walsh degrees through $`d=n`$ | Exact cost $`2^n`$; also of this order for the stated small error. |

The polynomial form in the display is a **fixed-degree** claim; its constants are not uniform as $`d`$ increases. Finite-size upper and lower bounds, including the covering-fiber characterization, give the more precise description outside that limiting regime. In particular, equality at the classical Rao bound is a special combinatorial condition, not an assertion that a binary code of every requested size attains the lower bound.

In an instance where only some pair terms occur, the support can matter more than the full-degree bound. For a graph of unknown pair terms together with unknown single-site terms, and at least one edge, an exact budget of four calls is sufficient precisely when the graph admits a proper three-coloring. This is an equivalence about existence over **all** allowed exact query strategies in this model. It does not establish the cost of finding optimal schedules for general supports.

## Physical access versus query count

For the translating-code circuit with $`T`$ masks, an implementation can enumerate the masks classically, flip the indicated address bits before each call, and undo the flips afterward. Use the actual answer on the zero-mask call and a reusable prepared $`\lvert+\rangle`$ answer on the rest. Restore the dummy to its initial computational state with a Hadamard at the end.

| Resource | Accounting in this circuit |
| --- | --- |
| Supplied noisy forward operation | Exactly $`T`$ calls, including dummy-answer calls. |
| Known address flips | At most $`2nT`$ individual $`X`$ gates. Consecutive masks may permit cancellation of known flips, but the bound does not count them as free. |
| Workspace | A reusable dummy answer in addition to the logical address and response; any needed routing/control workspace is counted separately. |
| Routing and dummy initialization | Two Hadamards and at most order $`T`$ known answer-port-routing operations in a model where the required swaps are available. Hardware connectivity may add costs. |
| Classical preprocessing | Construction of the known binary code and enumeration of its masks. For fixed degree the schedule length is polynomial in $`n`$. |

The general covering-fiber characterization can yield an exact abstract query protocol using reversible lookups of chosen address multisets. The lookup data are known and may be compiled into an ordinary circuit, without assuming QRAM. Its size or preprocessing time can be exponential; the explicit $`O(nT)`$ known-gate bound applies to the translation-code construction, not to every fiber realizing the optimum.

The actual operation $`V_{f,\theta}`$ is supplied, as is the ability to route the response through it. The result does not pay for constructing that operation, loading a general unknown truth table, realizing its underlying Hamiltonian, or correcting its hardware faults. It is not a statement that arbitrary unknown Boolean functions can be loaded or synthesized at polynomial gate cost.

## Inverse access changes the resource model

If the inverse of the physical gate is also supplied, one forward call using the actual response followed by one inverse call using the dummy $`\lvert+\rangle`$ answer removes every static phase term, regardless of degree. The inverse cancels the unwanted phase; its XOR response remains trivial on the dummy.

This is a two-call comparison under a different interface, not a synthesis of the inverse from forward calls. The distinction matters when a physical operation is easier to invoke than to reverse coherently.

## Perturbations and composition

The theorem assumes stable phase coefficients throughout the calls of one cleaning invocation, and ideal known operations. It is not an error-correction threshold against arbitrary per-call noise.

A simple sufficient stability estimate is available for the explicit translating circuit. Suppose the physical gate on call $`t`$ has the same Boolean action but its static phase coefficient $`\theta_S`$ is perturbed by $`\eta_{t,S}`$. Let $`a_t`$ be that call's known translation. The residual phase on address $`x`$, up to an irrelevant constant, is

```math
g(x)=\sum_t\sum_{\emptyset\ne S,\, |S|\le d}
\eta_{t,S}(-1)^{\sum_{i\in S}(x_i+(a_t)_i)}.
```

The ordinary output channel differs from the ideal one by half-diamond error at most

```math
\min\left\{1,\sum_t\sum_{\emptyset\ne S,\, |S|\le d}
|\eta_{t,S}|\right\},
```

using $`\max_x|e^{ig(x)}-1|\le \max_x|g(x)|`$ and the usual unitary-channel inequality. This is a sufficient worst-case error estimate if drift is bounded; it is not cancellation of arbitrary drift. For additional known-gate or invocation errors bounded in half-diamond distance per operation, the ordinary telescoping estimate adds those errors. No rate of physical imperfections is assumed by the query optimum.

If an algorithm makes $`Q`$ ideal queries, substituting the exact cleaner makes $`QT`$ physical noisy queries and leaves its ideal output channel unchanged under the stated promise. If an approximate cleaner has uniform half-diamond error at most $`\delta`$ per use, the complete algorithm's output error is bounded by $`Q\delta`$ via telescoping; to preserve a total small error one must budget the precision accordingly. The exact structured-phase construction avoids that approximation accumulation in the ideal-access model.

Neither the per-query lower bound nor the overhead of this substitution proves the necessity of cleaning every call in an optimal application-specific algorithm. The [signed-search connection](signed-search.md) now gives a concrete case: when both directions are supplied, coarse charged calibration plus randomized regrouping attains the same directional product-order search frontier as the clean marked-phase oracle. The accompanying short fixed-sweep obstruction is not a lower bound for arbitrary search algorithms. This does not furnish a forward-only universal clean channel; an experimental crossover still requires physical costs and applicable algorithms to be compared directly.

See [related work](../references/RELATED_WORK.md) for the inherited orthogonal-array, coding and restricted-oracle techniques.
