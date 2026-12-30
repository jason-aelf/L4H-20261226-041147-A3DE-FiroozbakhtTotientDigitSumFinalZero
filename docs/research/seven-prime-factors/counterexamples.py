"""Exhaustive Firoozbakht candidates with a fixed prime-factor count."""
from math import isqrt
from sys import argv


def prime(p):
    if p < 2:
        return False
    small_primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for divisor in small_primes:
        if p % divisor == 0:
            return p == divisor
    odd = p - 1
    twos = 0
    while odd % 2 == 0:
        odd //= 2
        twos += 1
    for base in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if base % p == 0:
            continue
        value = pow(base, odd, p)
        if value in (1, p - 1):
            continue
        for _ in range(twos - 1):
            value = value * value % p
            if value == p - 1:
                break
        else:
            return False
    # This fixed list is deterministic below 2**64.
    return p < 2**64 or all(p % d for d in range(41, isqrt(p) + 1, 2))


def factor(value):
    pairs = []
    d = 2
    while d * d <= value:
        exponent = 0
        while value % d == 0:
            value //= d
            exponent += 1
        if exponent:
            pairs.append((d, exponent))
        d = 3 if d == 2 else d + 2
    if value > 1:
        pairs.append((value, 1))
    return pairs


def divisors(*components):
    from collections import Counter

    factors = Counter()
    for component in components:
        for p, e in factor(component):
            factors[p] += e
    result = [1]
    for factor_value, exponent in factors.items():
        result = [old * factor_value**e for old in result for e in range(exponent + 1)]
    return result


def two_left(p_min, n, sigma, phi, target):
    upper = sigma * (p_min + 1)**2 // (phi * (p_min - 1)**2)
    for ratio in range(target, upper + 1):
        difference = ratio * phi - sigma
        total = ratio * phi + sigma
        discriminant = total**2 + 4 * difference * sigma
        root = isqrt(discriminant)
        if root**2 == discriminant:
            p, residue = divmod(total + root, 2 * difference)
            if residue == 0 and p >= p_min and prime(p):
                yield n * p**2, ratio
        constant = 4 * sigma * ratio * phi
        for u in divisors(4, sigma, ratio, phi):
            if u * u >= constant:
                continue
            p, p_rem = divmod(u + total, difference)
            q, q_rem = divmod(constant // u + total, difference)
            if p_rem == q_rem == 0 and p >= p_min and prime(p) and prime(q):
                yield n * p * q, ratio


def integral_ratio(remaining, previous=1, n=1, sigma=1, phi=1):
    if n % 10 == 0:
        return
    if remaining == 0:
        if sigma % phi == 0:
            yield n, sigma // phi
        return

    target = sigma // phi + 1
    p = previous + 1
    if remaining == 2:
        yield from two_left(p, n, sigma, phi, target)
        return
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
    candidates = sorted((n, ratio) for n, ratio in integral_ratio(omega) if n % 10)
    solutions = [(n, s) for n, s in candidates if sum(map(int, str(n))) == s]
    print(omega, "integral ratios", len(candidates),
          "largest candidate", candidates[-1][0] if candidates else None,
          "solutions", solutions, flush=True)
