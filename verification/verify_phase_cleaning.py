#!/usr/bin/env python3
"""Finite checks for the forward-only structured phase-cleaning theorems.

No optimization claims are inferred from these tests: the Fourier history and
moment-rank arguments establish the arbitrary-size converse. Requires NumPy.
"""
from collections import defaultdict
from itertools import combinations, combinations_with_replacement, product
from math import gcd
import numpy as np


def chars(n, d, *, constant=True):
    lo = 0 if constant else 1
    return [s for s in range(1 << n) if lo <= s.bit_count() <= d]


def chi(s, x):
    return 1 - 2 * ((s & x).bit_count() & 1)


def xor_all(values):
    z = 0
    for v in values:
        z ^= v
    return z


# Irreducible binary polynomials through degree six. (The field routine need
# not assume primitivity.)
POLYS = {1: 0b11, 2: 0b111, 3: 0b1011, 4: 0b10011,
         5: 0b100101, 6: 0b1000011}


def gf_mul(a, b, m):
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a >> m:
            a ^= POLYS[m]
    return out


def gf_pow(a, e, m):
    out = 1
    for _ in range(e):
        out = gf_mul(out, a, m)
    return out


def rowspace(rows):
    w = {0}
    for row in rows:
        w |= {x ^ row for x in list(w)}
    return sorted(w)


def bch_columns(n, d):
    k = d // 2
    m = n.bit_length()  # ceil(log2(n+1))
    # Concatenate odd powers over GF(2^m), then append a parity coordinate
    # when odd strength is requested.
    columns = [
        sum(gf_pow(a, 2*j+1, m) << (m*j) for j in range(k))
        | ((1 << (m*k)) if d & 1 else 0)
        for a in range(1, n+1)
    ]
    return columns, m*k + (d & 1)


def subspace_for_columns(columns, rows):
    return rowspace([
        sum(((c >> b) & 1) << j for j, c in enumerate(columns))
        for b in range(rows)
    ])


def check_orthogonal_array(n, d, schedule):
    for s in chars(n, min(n,d), constant=False):
        assert sum(chi(s, a) for a in schedule) == 0, (n, d, s)


def check_bch():
    cases = [(1,1), (2,2), (3,2), (4,3), (6,4), (7,2), (7,5),
             (10,4), (15,2), (15,4), (15,6)]
    for n,d in cases:
        cols, rows = bch_columns(n,d)
        for t in range(1,min(n,d)+1):
            for subset in combinations(cols,t):
                assert xor_all(subset) != 0, (n,d,subset)
        schedule = subspace_for_columns(cols,rows)
        check_orthogonal_array(n,d,schedule)
        assert len(schedule) <= 2**rows
        print(f"BCH/OA n={n:2d} d={d}: {len(schedule):4d} calls; all low-degree moments zero")
    print("Known equality: n=3,d=2 -> 4 calls; n=7,d=2 -> 8 calls.")
    # Affine field labels (parity bit + distinct m-bit values) give exact
    # strength 3 with 2n rows for n a power of two.
    for n in (2,4,8,16):
        m = (n-1).bit_length()
        cols = [(1 << m) | a for a in range(n)]
        schedule = subspace_for_columns(cols,m+1)
        assert len(schedule) == 2*n
        check_orthogonal_array(n,3,schedule)
    print("Affine columns: exact strength-3 schedules of size 2n at n=2,4,8,16.")


def physical_call(state, f, theta, supports, shift, real_target):
    """State indexed by (logical address, real response, dummy response, ref).

    Routing translates the address during the oracle, then translates back.
    Known routing puts the same logical y in the response only for real_target.
    """
    out = np.zeros_like(state)
    for x in range(len(f)):
        a = x ^ shift
        ph = np.exp(1j*sum(t*chi(s,a) for s,t in zip(supports,theta)))
        for y,z in product(range(2),repeat=2):
            new_y = y ^ f[a] if real_target else y
            new_z = z if real_target else z ^ f[a]
            out[x,new_y,new_z] += ph*state[x,y,z]
    return out


def check_finite_phase_and_coherent_output():
    rng = np.random.default_rng(155)
    for n,d in [(1,1),(2,2),(3,2),(4,3),(5,4)]:
        support = chars(n,d)
        cols, rows = bch_columns(n,d)
        schedule = subspace_for_columns(cols,rows)
        f = rng.integers(0,2,size=1<<n)
        for m in [None,2,3,5,9]:
            if m is None:
                theta = rng.uniform(0,2*np.pi,size=len(support))
                shifts = schedule
            else:
                theta = 2*np.pi*rng.integers(0,m,size=len(support))/m
                r = m//gcd(m,2)
                shifts = [0]*r if r < len(schedule) else schedule
            data = rng.normal(size=(1<<n,2,3)) + 1j*rng.normal(size=(1<<n,2,3))
            data /= np.linalg.norm(data)
            # Prepare a + dummy response, including a nontrivial reference.
            state = np.repeat(data[:,:,None,:],2,axis=2)/np.sqrt(2)
            ideal = np.zeros_like(state)
            for x in range(1<<n):
                for y in range(2):
                    ideal[x,y^f[x]] = state[x,y]
            out = state
            for j,a in enumerate(shifts):
                out = physical_call(out,f,theta,support,a,j==0)
            ov = np.vdot(ideal,out)
            assert abs(abs(ov)-1) < 2e-11, (n,d,m,ov)
            assert np.linalg.norm(out-ov*ideal) < 2e-11, (n,d,m)
    print("Phase-clean circuit: all 25 continuous/discrete phase tests returned dummy and coherent reference-entangled data.")

    # Fixed-length moments all have parity T. Residues distinguish them if
    # T < r=m/gcd(m,2), and alias at the boundary via ±r.
    for m in range(2,18):
        r = m//gcd(m,2)
        for T in range(r):
            vals = list(range(-T,T+1,2))
            assert len({j % m for j in vals}) == len(vals)
        assert r % m == -r % m
    print("Finite alphabet parity-sharp anti-alias boundary for m=2,...,17 passed.")


def history_fibers(n, support, T):
    """Map moment vector to union of supports of all length-T multisets."""
    N = 1 << n
    vals = [[chi(s,x) for s in support] for x in range(N)]
    fibers = defaultdict(int)
    for hist in combinations_with_replacement(range(N),T):
        nu = tuple(sum(vals[x][i] for x in hist) for i in range(len(support)))
        mask = 0
        for x in hist:
            mask |= 1 << x
        fibers[nu] |= mask
    return fibers


def check_moment_rank_and_exact_fibers():
    expected = {1:2,2:4,3:4}
    for n in range(1,4):
        N = 1 << n
        support = chars(n,min(n,2))
        feature = chars(n,1)
        B = len(feature)
        idx = {s:i for i,s in enumerate(support)}
        full = (1 << N)-1
        first = None
        for T in range(1,expected[n]+1):
            for nu,mask in history_fibers(n,support,T).items():
                M = np.array([[nu[idx[s^u]] for s in feature] for u in feature])
                r = np.linalg.matrix_rank(M)
                assert r <= T
                assert mask.bit_count()*B <= r*N
                if mask == full:
                    if first is None:
                        first=T
                    assert T >= B
                    if T==B:
                        assert np.array_equal(M,T*np.eye(B,dtype=int))
            if first is not None: break
        assert first==expected[n], (n,first)
        print(f"Moment-fiber exhaustive n={n}, full degree≤2: first covering fiber at T={first}; rank/coverage bounds pass.")


def is_3colorable(n, edges):
    return any(all(labels[i]!=labels[j] for i,j in edges)
               for labels in product(range(3),repeat=n))


def check_graph_exact_criterion():
    # Exhaust every labeled graph with n<=4. Every graph with an edge has a
    # covering T=4 fiber iff it admits a proper 3-coloring.
    for n in range(2,5):
        pairs = list(combinations(range(n),2))
        checked = 0
        for bits in range(1,1<<len(pairs)):
            edges = [e for i,e in enumerate(pairs) if (bits>>i)&1]
            support = [0]+[1<<i for i in range(n)]+[(1<<i)|(1<<j) for i,j in edges]
            full = (1<<(1<<n))-1
            for T in range(1,4):
                assert full not in history_fibers(n,support,T).values(), (n,edges,T)
            feasible = full in history_fibers(n,support,4).values()
            assert feasible == is_3colorable(n,edges), (n,edges,feasible)
            checked += 1
        print(f"Graph criterion: {checked} nonempty labeled graphs on {n} vertices checked.")


def main():
    check_bch()
    check_finite_phase_and_coherent_output()
    check_moment_rank_and_exact_fibers()
    check_graph_exact_criterion()
    print("All finite checks passed.")


if __name__ == "__main__":
    main()
