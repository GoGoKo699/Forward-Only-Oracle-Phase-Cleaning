# Reproduce the finite checks

The analytic arguments establish the unrestricted query lower bound, the exact covering-fiber criterion, and the upper constructions. These scripts check their finite algebraic consequences and simulate the explicit cleaning circuit; they do not search over arbitrary quantum protocols, prove asymptotic bounds, or independently certify the general robust converse.

## Run the suite

Use Python 3.10 or newer with NumPy. From the repository root:

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/run_all.py
```

The runner stops with a nonzero exit status on a failed check. It locates the scripts relative to itself, so it can also be invoked from another working directory. The scripts use a fixed random seed where numerical test inputs are needed. The finite suite was tested with Python 3.12.16 and NumPy 2.3.5.

## What is checked?

| Script | Finite check | Arithmetic |
|---|---|---|
| [`verify_phase_cleaning.py`](verify_phase_cleaning.py) | Eleven binary-code schedules up to 15 address bits; strength-three affine schedules for 2, 4, 8 and 16 bits | Exact integers |
| Same script | 25 state-vector checks of the supplied forward oracle, with continuous and finite-alphabet phases, arbitrary sampled Boolean functions, a coherent input and a three-dimensional reference; verifies the returned dummy response and output up to global phase | Floating point, tolerance 2 × 10⁻¹¹ |
| Same script | Fixed-length finite-alphabet anti-alias boundary for alphabet sizes 2 through 17 | Exact residues |
| Same script | Small even-degree covering fibers for 1–3 address bits; all 71 labeled graphs with a nonempty edge set on 2–4 vertices, comparing four-call coverage with three-colorability | Exact enumeration; numerical rank in this script |
| [`verify_exact_bounds.py`](verify_exact_bounds.py) | Exact even/odd conditional moment rank and coverage inequalities on 14,448 fibers in the finite ranges below | Rational rank, exact integer coverage |
| [`verify_phase_cleaning_fibers.py`](verify_phase_cleaning_fibers.py) | Four-bit, degree-two moment fibers at lengths 5–8, including a covering witness at length 8 | Exact integer enumeration |
| [`verify_signed_search.py`](verify_signed_search.py) | Signed Walsh sums and Gram at four bits; degree-two arrays through 32 bits; all 16 marked cases and null at six phases with sampled quadratic nuisance; full physical routing and one-step success; modular calibration at 2–8 bits | Exact integer identities and finite seeded numerical checks |

The signed-search checks do not independently prove randomized amplification or an unrestricted search lower bound. That proof and its complementary verification belong to the [sister repository](https://github.com/GoGoKo699/Phase-Uncertain-Search-Tradeoff/blob/main/science/random_regrouping.md).

The rational-rank check includes the degree-zero, degree-one and full-Walsh boundaries. Its cases are:

| Address bits | Degree | Lengths checked |
|---:|---:|---:|
| 2 | 0 | 1 |
| 2, 3 | 1 | 1–2 |
| 2, 3 | 2 | 1–4 |
| 3 | 3 | 1–8 |
| 4 | 3 | 1–3 |

For odd degree the test constructs both last-bit conditional moment matrices (scaled by two to keep the entries integral) and uses their summed exact ranks. It also checks that a covering fiber at the moment-rank lower bound has zero nonconstant moments. The graph test deliberately compares arbitrary covering fibers against a separate exhaustive coloring check, not just against the linear-schedule construction.

## Exact four-bit example

At four address bits, there are 16 possible addresses. For degree two, the analytic even-degree rank lower bound is five calls. The integer enumeration gives:

| Calls | Histories visited | Maximum fiber coverage | Cover exists? |
|---:|---:|---:|---|
| 5 | 15,504 (all) | 9 | No |
| 6 | 54,264 (all) | 12 | No |
| 7 | 170,544 (all) | 15 | No |
| 8 | 132,261 (until first witness) | 16 | Yes |

A fixed-length multiset is represented by counts of negative Walsh characters. Each count lies between zero and the length, so base length-plus-one encoding has no carries and preserves equality of moment vectors exactly. For a negative result, the script exhausts every multiset. For a positive result it reconstructs individual witness multisets, checks equality of their signed moments without using the encoded key, and checks their full address union. The length-eight witness has zero nonconstant moments.

For other small cases, use the enumerator directly. For example:

```bash
python3 verification/verify_phase_cleaning_fibers.py -n 4 -d 2 -T 7 --expect none --maxcoverage 15
python3 verification/verify_phase_cleaning_fibers.py -n 4 -d 2 -T 8 --expect found --maxcoverage 16
```

The number of length-T multisets on N = 2ⁿ addresses is the binomial coefficient “N + T − 1 choose T”. The enumerator uses memory proportional to the number of distinct encountered fibers, and is only intended for small instances. It is not an efficient general compiler.

## Limits of verification

The circuit simulation is a seeded finite numerical check, not process tomography or a numerical diamond-distance computation. The rank and graph checks verify finite instances of the mathematical criteria, not their general necessity for arbitrary adaptive quantum circuits. The supplied black-box oracle, ideal known controls, and static phase coefficients remain model assumptions. These checks do not establish a physical oracle-loading cost, tolerance of arbitrary angle drift between calls, or a fault-tolerant hardware implementation.
