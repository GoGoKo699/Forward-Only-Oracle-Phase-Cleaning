# Project understanding map: 30 milestones

This project-defined map gives exactly **30 milestones**, for any reader or LLM, independently of individual study progress. **12 background/preliminaries milestones** develop the coherent oracle model, channel distance, characters, matrix ranges, and proof prerequisites. **18 narrative/innovation milestones** link the constructive circuit, exact and robust converse, finite equality, sparse phase topology, and the signed-search sister connection. The narrative has more room because these mechanisms must be connected into one scientific story.

The shared educational anchor is Andrew M. Childs's *Lecture Notes on Quantum Algorithms* (17 April 2025); the [Childs bridge](CHILDS_BRIDGE.md) maps its relevant sections and the sister connection. John Watrous's *The Theory of Quantum Information* (2018) remains a supporting channel reference with its [Watrous bridge](WATROUS_BRIDGE.md) and worked example. The scientific pages are authoritative for exact statements and proofs.

## Route through the project

| Phase | Milestones | Connection established |
| --- | --- | --- |
| Background/preliminaries | M01–M05 | Classical values versus coherent phase effects |
| Background/preliminaries | M06–M11 | Character orthogonality, rank, dilation, distance, coding |
| Background/preliminaries | M12 | Complete operational model and charged resources |
| Narrative/innovation | M13–M16 | Explicit translation circuit and resource accounting |
| Narrative/innovation | M17–M20 | Fourier histories and exact covering fibers |
| Narrative/innovation | M21–M25 | Coherent error witness, robust coverage, moment rank, matched law |
| Narrative/innovation | M26–M28 | Equality, graph topology and signed-sweep access |
| Narrative/innovation | M29–M30 | Calibrated randomized search, verification and integrated interpretation |


## Phase I: background/preliminaries

### M01 Addresses and answer registers

**Central question.** What information is stored in a quantum query?

**Understanding target.** Describe an n-bit address, a one-bit answer and their tensor-product space; distinguish a basis address from a superposition.

**Prerequisites.** None.

**Conceptual connection.** A query must act coherently on an address rather than reveal it by measurement.

**Canonical sources.** [Childs bridge](CHILDS_BRIDGE.md) (Childs 1); [Science](../science/model.md); [Watrous bridge](WATROUS_BRIDGE.md) (Watrous 2.1.2).

### M02 The clean Boolean oracle

**Central question.** What operation should a Boolean query implement?

**Understanding target.** Specify the reversible XOR action for every address and answer input; two clean applications return the input.

**Prerequisites.** M01.

**Conceptual connection.** Distinguish an arbitrary supplied unknown function from known reversible controls.

**Canonical sources.** [Science](../science/model.md); [Watrous bridge](WATROUS_BRIDGE.md) (Watrous 2.2.3).

### M03 Relative and global phases

**Central question.** Why can a correct classical answer still be a defective quantum query?

**Understanding target.** Distinguish a global scalar phase from address-dependent phases that alter interference.

**Prerequisites.** M01, M02.

**Conceptual connection.** Classical correctness does not establish coherent channel correctness.

**Canonical sources.** [Science](../science/model.md); [Watrous bridge](WATROUS_BRIDGE.md) (Watrous 2.1.2, 2.2.1).

### M04 Tensor-product Z terms

**Central question.** What does degree-d static diagonal phase mean?

**Understanding target.** Explain signs of products of Pauli Z operators on basis states, and fixed unknown coefficients.

**Prerequisites.** M01, M03.

**Conceptual connection.** Generator phase degree differs from Pauli weight of its exponential and from memoryless noise.

**Canonical sources.** [Science](../science/model.md); [Watrous bridge](WATROUS_BRIDGE.md) (Watrous 1.1.2).

### M05 Walsh characters and translation

**Central question.** How can translating a bit string reverse a phase term?

**Understanding target.** Use XOR and character multiplication to relate phases before and after a known translation.

**Prerequisites.** M04.

**Conceptual connection.** Connect phase cancellation to known sign tables without estimating phase coefficients.

**Canonical sources.** [Science](../science/construction.md); [Watrous bridge](WATROUS_BRIDGE.md) (Watrous 1.1.1–1.1.2).

### M06 Orthogonality and tight frames

**Central question.** Why do character products give useful dimensions?

**Understanding target.** Understand orthogonality under the uniform address average and the identity average outer product of a low-degree feature vector.

**Prerequisites.** M04, M05.

**Conceptual connection.** The same identity later limits the fraction of addresses covered by low-rank matrices.

**Canonical sources.** [Science](../science/converse.md); [Watrous bridge](WATROUS_BRIDGE.md) (Watrous 1.1.1–1.1.3).

### M07 Positive matrices and rank

**Central question.** What can a sum of outer products reveal about its summands?

**Understanding target.** Interpret positivity, range, rank, projection, and why every summand vector lies in the range.

**Prerequisites.** M06.

**Conceptual connection.** A rank budget constrains the union of compatible queried addresses.

**Canonical sources.** [Science](../science/converse.md); [Watrous bridge](WATROUS_BRIDGE.md) (Watrous 1.1.2–1.1.3).

### M08 Purification and records

**Central question.** How can intermediate measurements be represented without assuming they are absent?

**Understanding target.** Represent known processing with isometries and extra registers, including outcome labels that control future known operations.

**Prerequisites.** M01, M02.

**Conceptual connection.** Purification is a proof representation, not permission to invert an unknown oracle.

**Canonical sources.** [Science](../science/converse.md); [Watrous bridge](WATROUS_BRIDGE.md) (Watrous 2.1.3, 2.2.2, 2.3.1–2.3.2).

### M09 Channel error and a reference

**Central question.** Why is basis-state agreement insufficient?

**Understanding target.** Interpret half-diamond distance as trace-distance control for every input including entangled references; relate it to selected-event probabilities.

**Prerequisites.** M02, M03, M08.

**Conceptual connection.** This metric detects an alleged cleaner that returns correct classical values but destroys superpositions.

**Canonical sources.** [Science](../science/model.md); [Watrous bridge](WATROUS_BRIDGE.md) (Watrous 3.1.1, 3.3.2–3.3.3).

### M10 Fourier orthogonality in unknown angles

**Central question.** How can query histories be separated in a proof?

**Understanding target.** Understand integer frequencies, integration over full angle periods and Parseval's identity for squared coefficient norms.

**Prerequisites.** M04, M06, M08.

**Conceptual connection.** Angular averaging is mathematical bookkeeping under a uniform guarantee, not physical randomization.

**Canonical sources.** [Childs bridge](CHILDS_BRIDGE.md) (Childs 4, 21, 26); [Science](../science/exact-fibers.md); [Watrous bridge](WATROUS_BRIDGE.md) (Watrous 1.2.2; bridge supplies Fourier step).

### M11 Binary codes and translation subspaces

**Central question.** How do linear codes turn sign cancellation into a schedule?

**Understanding target.** Understand row spaces, duals and the correspondence between short generator-column dependencies and low-weight dual words.

**Prerequisites.** M05, M06.

**Conceptual connection.** A code supplies deterministic translations with vanishing sums for each required character.

**Canonical sources.** [Science](../science/construction.md); [Watrous bridge](WATROUS_BRIDGE.md) (Watrous 1.1.1–1.1.2; bridge supplies coding step).

### M12 The complete access and resource model

**Central question.** What must a cleaner accomplish and what may it use?

**Understanding target.** Combine unknown f, known phase support, fixed coefficients, forward queries, ideal known controls, hard cap, all-trial channel output and excluded inverse access.

**Prerequisites.** M01–M11.

**Conceptual connection.** Separate query count and added gates from physical synthesis of the supplied oracle.

**Canonical sources.** [Childs bridge](CHILDS_BRIDGE.md) (Childs 1, 4); [Science](../science/model.md); [Watrous bridge](WATROUS_BRIDGE.md) (Watrous 2.2.1–2.2.3, 3.3.3).

## Phase II: narrative/innovation

### M13 The dummy answer

**Central question.** How can a physical call acquire phase without modifying the logical answer?

**Understanding target.** Explain why a plus-state answer is invariant under XOR by either Boolean value; distinguish real-answer and dummy-answer calls.

**Prerequisites.** M02, M03, M12.

**Conceptual connection.** The dummy call retains the phase action and is fully charged; it is not a free bypass.

**Canonical sources.** [Science](../science/construction.md); [Watrous bridge](WATROUS_BRIDGE.md) (Watrous 2.1.2, 2.2.3).

### M14 Cancellation by translated queries

**Central question.** Why does the circuit remove every supported nonconstant phase?

**Understanding target.** Track translation, query and undoing the translation; sum the character signs while querying the real answer only at the original address.

**Prerequisites.** M05, M11, M13.

**Conceptual connection.** Recover the exact data channel on arbitrary entangled input, with temporary work returned.

**Canonical sources.** [Science](../science/construction.md); [Watrous bridge](WATROUS_BRIDGE.md) (Watrous 2.2.1–2.2.3).

### M15 An explicit low-query family

**Central question.** What produces a polynomial-size schedule?

**Understanding target.** Follow the short-column-dependence contradiction from odd finite-field sums through squaring and an invertible Vandermonde matrix. Explain the parity coordinate for odd degree.

**Prerequisites.** M11, M14.

**Conceptual connection.** Credit inherited code-design ingredients while understanding how they determine the constructive query cost.

**Canonical sources.** [Science](../science/construction.md); [Watrous bridge](WATROUS_BRIDGE.md) (Watrous 1.1.2; bridge supplies finite-field step).

### M16 Accounting for the constructive circuit

**Central question.** What does the upper bound charge beyond the unknown oracle?

**Understanding target.** Relate schedule length to all forward calls, known bit flips, routing, reusable dummy and classical compilation; distinguish oracle synthesis.

**Prerequisites.** M12–M15.

**Conceptual connection.** An efficient schedule avoids the cost of a generic existential lookup.

**Canonical sources.** [Science](../science/construction.md); [Watrous bridge](WATROUS_BRIDGE.md) (Watrous 2.2.3).

### M17 Coherent query histories

**Central question.** Why do arbitrary adaptive protocols admit an address-history expansion?

**Understanding target.** Expand each active call through address projectors and phase-weighted XOR, and retain arbitrary known isometries between calls. A controlled skip contributes zero frequency.

**Prerequisites.** M08, M10, M12.

**Conceptual connection.** The lower bound is not restricted to algorithms explicitly choosing classical translation schedules.

**Canonical sources.** [Childs bridge](CHILDS_BRIDGE.md) (Childs 4, 21, 26); [Science](../science/exact-fibers.md); [Watrous bridge](WATROUS_BRIDGE.md) (Watrous 2.2.2).

### M18 Moment fibers and address support

**Central question.** What information survives in a history's phase frequency?

**Understanding target.** Collect integer character sums into the frequency vector; distinguish one history from the union of addresses over its entire compatible fiber.

**Prerequisites.** M06, M10, M17.

**Conceptual connection.** The union, not one history, is the indispensable object for the arbitrary-adaptive converse.

**Canonical sources.** [Science](../science/exact-fibers.md); [Watrous bridge](WATROUS_BRIDGE.md) (Watrous 1.1.1–1.1.2; bridge supplies fibers).

### M19 Single-address changes of the Boolean function

**Central question.** Why is an absent address decisive?

**Understanding target.** Compare an all-zero function to one changed at exactly one address; infer that a coefficient whose fiber omits that address cannot change.

**Prerequisites.** M17, M18.

**Conceptual connection.** Connect algebraic frequency support to the task of implementing every possible function.

**Canonical sources.** [Science](../science/exact-fibers.md); [Watrous bridge](WATROUS_BRIDGE.md) (Watrous 2.2.1–2.2.3).

### M20 The exact covering criterion

**Central question.** What is necessary and sufficient to clean any function exactly?

**Understanding target.** Explain why exact coherence forces a frequency whose union covers every address and why a compatible history for each address conversely gives a reversible lookup construction.

**Prerequisites.** M13, M18, M19.

**Conceptual connection.** The exact characterization applies to arbitrary processors without promising efficient generic lookup.

**Canonical sources.** [Science](../science/exact-fibers.md); [Watrous bridge](WATROUS_BRIDGE.md) (Watrous 2.2.2, 3.3.3).

### M21 Reference-tagged coherence test

**Central question.** How can identity-channel behavior constrain an environment?

**Understanding target.** Track a uniform superposition tagged by untouched reference labels; interpret the common average of the correct-output environment vectors and their variance.

**Prerequisites.** M08, M09, M19.

**Conceptual connection.** This tests coherence invisible to simple basis correctness checks.

**Canonical sources.** [Childs bridge](CHILDS_BRIDGE.md) (Childs 1, 21, 23); [Science](../science/converse.md); [Watrous bridge](WATROUS_BRIDGE.md) (Watrous 2.1.3, 3.1.1, 3.3.3).

### M22 A robust missing-frequency estimate

**Central question.** How does finite error weaken exact coverage?

**Understanding target.** Combine coherent testing of the zero function and error testing of each single-address change. Use Parseval and the triangle inequality to bound missing-frequency norm.

**Prerequisites.** M10, M19, M21.

**Conceptual connection.** Obtain weighted coverage without conditioning on successful output branches.

**Canonical sources.** [Science](../science/converse.md); [Watrous bridge](WATROUS_BRIDGE.md) (Watrous 3.1.1, 3.3.3; bridge supplies Parseval).

### M23 Even-degree moment rank

**Central question.** Why can one low-rank frequency cover only limited address mass?

**Understanding target.** Build the common matrix of low-degree character products and show that covered feature vectors lie in its range with rank bounded by the query count.

**Prerequisites.** M06, M07, M18, M22.

**Conceptual connection.** Use the tight-frame identity to compare address mass with rank.

**Canonical sources.** [Science](../science/converse.md); [Watrous bridge](WATROUS_BRIDGE.md) (Watrous 1.1.2–1.1.3).

### M24 Odd-degree split

**Central question.** How can one more degree of phase information sharpen the denominator?

**Understanding target.** Partition addresses by a selected bit, form conditional low-degree moment matrices, and explain their common values and total rank bound.

**Prerequisites.** M07, M18, M23.

**Conceptual connection.** This uses the additional degree rather than extrapolating the even-degree matrix alone.

**Canonical sources.** [Science](../science/converse.md); [Watrous bridge](WATROUS_BRIDGE.md) (Watrous 1.1.2–1.1.3).

### M25 Matching fixed-degree law

**Central question.** What changes when the rank limit is combined with the circuit?

**Understanding target.** Join the retained-frequency norm, coverage limit and matching-order translation upper bound. Separate exact finite counts from fixed-degree asymptotic order at small fixed error.

**Prerequisites.** M15, M16, M22–M24.

**Conceptual connection.** The unrestricted converse and explicit efficient circuit constrain the same resource.

**Canonical sources.** [Childs bridge](CHILDS_BRIDGE.md) (Childs 21, 23); [Science](../science/converse.md); [Watrous bridge](WATROUS_BRIDGE.md) (Watrous 3.3.3).

### M26 Tight equality and orthogonal arrays

**Central question.** What structure follows when the exact rank bound is saturated?

**Understanding target.** Follow the tight positive-matrix inequalities when coverage is complete and query count equals the feature dimension. Connect the equality to balanced low-degree character sums, Hadamard existence in the dense quadratic case, and the separately resolved high-degree endpoints.

**Prerequisites.** M07, M18, M20, M23, M24.

**Conceptual connection.** Link special exact finite counts to classical orthogonal-array existence, not just to asymptotics.

**Canonical sources.** [Science](../science/exact-fibers.md); [Watrous bridge](WATROUS_BRIDGE.md) (Watrous 1.1.2–1.1.3).

### M27 Four queries and graph coloring

**Central question.** How can phase-term topology change the optimal count?

**Understanding target.** For singleton and graph-edge phases, explain the covering-fiber condition forcing each edge's four bit combinations at four calls, then the three balanced column types modulo complement.

**Prerequisites.** M05, M18, M20, M26.

**Conceptual connection.** Proper coloring constructs a schedule; the lower bound rules out every adaptive cleaner in its absence.

**Canonical sources.** [Science](../science/topology.md); [Watrous bridge](WATROUS_BRIDGE.md) (Watrous 1.1.1–1.1.2).

### M28 Changed access and signed phase moments

**Central question.** Which altered assumptions invalidate or specialize the comparison?

**Understanding target.** Distinguish continuous static coefficients, equal-angle finite alphabets permitting frequency aliasing, inverse access and per-call drift. Explain the exact repetition upper bound and no-alias threshold. For the sister search, reproduce the five-forward/one-inverse signed moment identity and four-anchor active-slot coverage, and distinguish exact cancellation from the fixed-sweep-only rank obstruction.

**Prerequisites.** M12, M13, M17, M25.

**Conceptual connection.** Identify which proof premise changes under increased oracle control or decreased phase uncertainty. Distinguish the finite-alphabet minimum of two query scales from uncharged rounding of continuous phase coefficients.

**Canonical sources.** [Finite-alphabet theorem](../science/exact-fibers.md); [signed search](../science/signed-search.md); [Childs bridge](CHILDS_BRIDGE.md) (Childs 4, 18–20); [access comparison](../science/interpretation.md); [Watrous bridge](WATROUS_BRIDGE.md) (Watrous 2.2.3, 3.3.3).

### M29 Charged calibration and randomized search

**Central question.** Why can approximate calibration help search even though it does not implement a uniformly accurate channel?

**Understanding target.** Derive the Boolean-coordinate calibration from singleton and pair relative phases, its hard forward-query cost and residual guarantee. Identify independent regrouping and persistent resonance transport as the sister mechanism controlling mean error rather than uniformly cleaning every call. Distinguish finite checks from the analytical proof and credit the separate contributions.

**Prerequisites.** M16, M20, M25–M28.

**Conceptual connection.** Contrast a moment-rank obstruction for a deterministic sweep with a directional product lower bound for arbitrary search; see why the former cannot prove the latter.

**Canonical sources.** [Signed-search calibration](../science/signed-search.md); [Childs bridge](CHILDS_BRIDGE.md) (Childs 4, 18–21, 23); [sister proof](https://github.com/GoGoKo699/Phase-Uncertain-Search-Tradeoff/blob/main/science/random_regrouping.md). See also [related work](../references/RELATED_WORK.md) and [verification](../verification/README.md).

### M30 The complete resource story

**Central question.** What can a user of stable imperfect queries now establish?

**Understanding target.** Unify the model, exact circuit, arbitrary-protocol lower bound, fixed-error law, finite characterization and graph-topology consequence. Contrast these with the joint bounded-error search theorem and its separate charged directional frontier, preserving inherited and new result ownership.

**Prerequisites.** M12, M16, M20, M25–M29.

**Conceptual connection.** Distinguish supplied-query complexity from an end-to-end hardware claim; identify assumptions that would require further research.

**Canonical sources.** [Science](../science/interpretation.md); [Signed-search account](../science/signed-search.md); [Childs bridge](CHILDS_BRIDGE.md) (Childs 1, 4, 21, 23, 26); supporting [Watrous bridge](WATROUS_BRIDGE.md) (Watrous 2.2.1–2.2.3, 3.3.2–3.3.3).

