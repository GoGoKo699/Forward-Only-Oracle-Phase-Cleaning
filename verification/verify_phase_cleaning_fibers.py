#!/usr/bin/env python3
"""Exhaust fixed-length multisets by their exact (integer) Walsh moments.

No floating-point arithmetic or heuristic search is used. Nonexistence is
certified only for the supplied n,d,T. A covering fiber is certified by
explicit histories with a shared moment vector and full union of addresses.
"""
import argparse
from itertools import combinations_with_replacement
from math import comb
from time import perf_counter


def moments(history, masks):
    return tuple(sum(1 - 2 * ((x & s).bit_count() & 1) for x in history)
                 for s in masks)


def address_mask(history):
    return sum(1 << x for x in set(history))


def covering_fiber(n, d, T):
    if not 1 <= n or not 0 <= d <= n or not 1 <= T:
        raise ValueError("require n >= 1, 0 <= d <= n, T >= 1")
    N = 1 << n
    full = (1 << N) - 1
    masks = [s for s in range(1, N) if s.bit_count() <= d]
    # Use counts of negative characters rather than signed moments. For
    # fixed T they are equivalent: nu_s = T - 2 count_s. Base T+1
    # avoids carries because every count is between 0 and T.
    radix = T + 1
    weights = [radix**i for i in range(len(masks))]
    vals = [
        sum(w for s, w in zip(masks, weights) if (s & x).bit_count() & 1)
        for x in range(N)
    ]
    fibers = {}
    for checked, hist in enumerate(combinations_with_replacement(range(N), T), 1):
        key = sum(vals[x] for x in hist)
        fibers[key] = fibers.get(key, 0) | address_mask(hist)
        if fibers[key] == full:
            witness, seen = [], 0
            for h in combinations_with_replacement(range(N), T):
                if sum(vals[x] for x in h) == key:
                    bits = address_mask(h)
                    if bits & ~seen:
                        witness.append(h)
                        seen |= bits
                    if seen == full:
                        break
            # Recheck via signed Walsh moments, independently of radix key.
            if seen != full or not witness:
                raise AssertionError("incomplete witness")
            mu = moments(witness[0], masks)
            if any(moments(h, masks) != mu for h in witness):
                raise AssertionError("witness moments differ")
            return {"found": True, "checked": checked, "fibers": len(fibers),
                    "maxcoverage": N, "witness": witness, "moments": mu}

    if checked != comb(N + T - 1, T):
        raise AssertionError("incomplete enumeration")
    return {"found": False, "checked": checked, "fibers": len(fibers),
            "maxcoverage": max(bits.bit_count() for bits in fibers.values()),
            "witness": [], "moments": None}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("-n", type=int, required=True)
    p.add_argument("-d", type=int, required=True)
    p.add_argument("-T", type=int, required=True)
    p.add_argument("--expect", choices=["found", "none"])
    p.add_argument("--maxcoverage", type=int)
    args = p.parse_args()
    start = perf_counter()
    result = covering_fiber(args.n, args.d, args.T)
    status = "FOUND" if result["found"] else "NONE"
    print(f"{status} n={args.n} d={args.d} T={args.T}; "
          f"{result['checked']} histories visited, {result['fibers']} fibers, "
          f"maxcoverage={result['maxcoverage']}; "
          f"{perf_counter()-start:.3f}s")
    if result["found"]:
        print("Signed nonconstant moments:", result["moments"])
        print("Cover witness:", result["witness"])
    if args.expect is not None and status.lower() != args.expect:
        p.exit(1, f"Expected {args.expect}, observed {status.lower()}\n")
    if args.maxcoverage is not None and result["maxcoverage"] != args.maxcoverage:
        p.exit(1, f"Expected maxcoverage={args.maxcoverage}\n")


if __name__ == "__main__":
    main()
