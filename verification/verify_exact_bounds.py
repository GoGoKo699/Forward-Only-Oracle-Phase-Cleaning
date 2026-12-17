#!/usr/bin/env python3
"""Small exact checks of both even and odd moment-rank inequalities."""
from fractions import Fraction

from verify_phase_cleaning import chars, history_fibers


def rank(A):
    """Exact rational row rank (tiny matrices only)."""
    work = [[Fraction(x) for x in row] for row in A]
    if not work:
        return 0
    r = 0
    for j in range(len(work[0])):
        pivot = next((i for i in range(r, len(work)) if work[i][j]), None)
        if pivot is None:
            continue
        work[r], work[pivot] = work[pivot], work[r]
        scale = work[r][j]
        for i in range(r + 1, len(work)):
            factor = work[i][j] / scale
            if factor:
                work[i] = [x - factor*y for x, y in zip(work[i], work[r])]
        r += 1
        if r == len(work):
            break
    return r


def check(n, d, T_values, expected_first=None):
    support = chars(n, d)
    idx = {s: i for i, s in enumerate(support)}
    k = d // 2
    N = 1 << n
    full = (1 << N) - 1
    odd = d & 1
    pivot_bit = 1 << (n - 1)
    features = chars(n-odd, k)
    B = len(features)
    B_d = 2*B if odd else B
    total = 0
    first = None

    for T in T_values:
        fibers = history_fibers(n, support, T)
        total += len(fibers)
        # Each moment vector carries its constant count T.
        for nu, mask in fibers.items():
            assert nu[idx[0]] == T
            if odd:
                # 2*M_{±}: multiply by two to avoid halves. These are
                # conditional Gram matrices on the final-address bit.
                blocks = [
                    [[nu[idx[s^u]] + sign*nu[idx[(s^u)^pivot_bit]]
                      for u in features] for s in features]
                    for sign in (1, -1)
                ]
                r = sum(rank(A) for A in blocks)
                assert all(v % 2 == 0 for A in blocks for row in A for v in row)
            else:
                A = [[nu[idx[s^u]] for u in features] for s in features]
                r = rank(A)
            assert r <= T
            # Tight-frame coverage |R| / N <= rank / B_d.
            assert mask.bit_count()*B_d <= N*r
            if mask == full:
                if first is None:
                    first = T
                assert T >= B_d
                if T == B_d:
                    # Tight covering fibers have zero nonconstant moments,
                    # including degree-d terms when d is odd.
                    assert all(nu[idx[s]] == 0 for s in support if s)
    if expected_first is not None:
        assert first == expected_first, (n,d,first,expected_first)
    print(f"Exact ranks n={n} d={d}, T={list(T_values)}: "
          f"{total} fibers; B_d={B_d}; first cover={first}")


def main():
    # Include d=0 (one ordinary call), odd d=1, and full Walsh d=n.
    check(2, 0, range(1, 2), 1)
    check(2, 1, range(1, 3), 2)
    check(3, 1, range(1, 3), 2)
    check(2, 2, range(1, 5), 4)
    check(3, 2, range(1, 5), 4)
    check(3, 3, range(1, 9), 8)
    check(4, 3, range(1, 4))
    print("All exact rank checks passed.")


if __name__ == "__main__":
    main()
