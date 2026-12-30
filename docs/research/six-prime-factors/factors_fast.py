"""Exhaustive Firoozbakht candidates with a fixed prime-factor count."""
from math import isqrt
from sys import argv


def prime(p):
    return all(p % d for d in range(2, isqrt(p) + 1))


def integral_ratio(remaining, previous=1, n=1, sigma=1, phi=1):
    if remaining == 0:
        if sigma % phi == 0:
            yield n, sigma // phi
        return

    target = sigma // phi + 1
    p = previous + 1
    if remaining == 1:
        upper = sigma * (p + 1) // (phi * (p - 1))
        for ratio in range(target, upper + 1):
            candidate, residue = divmod(ratio * phi + sigma, ratio * phi - sigma)
            if residue == 0 and candidate >= p and prime(candidate):
                yield n * candidate, ratio
        return
    while sigma * (p + 1)**remaining >= target * phi * (p - 1)**remaining:
        if prime(p):
            component_sigma = 1
            for exponent in range(1, remaining + 1):
                component_sigma = 1 + p * component_sigma
                component_phi = (p - 1) * p**(exponent - 1)
                yield from integral_ratio(
                    remaining - exponent, p, n * p**exponent,
                    sigma * component_sigma, phi * component_phi
                )
        p += 1


for omega in map(int, argv[1:]):
    candidates = sorted(integral_ratio(omega))
    solutions = [(n, s) for n, s in candidates if sum(map(int, str(n))) == s]
    print(omega, "integral ratios", len(candidates),
          "largest candidate", candidates[-1][0] if candidates else None,
          "solutions", solutions, flush=True)
