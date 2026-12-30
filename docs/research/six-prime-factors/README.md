# Firoozbakht's equation with at most six prime factors

The search counts prime factors with multiplicity and puts no bound on
the integer itself. For multiplicities 1 through 6, the numbers of
candidates with integral divisor-sum to totient ratio are 2, 4, 10,
37, 225, and 2497. Applying the decimal digit-sum condition leaves
6 at multiplicity 2 and 3720 at multiplicity 6. The latter is an
existing entry in A140173 and has digit sum 12. Therefore the original
final-zero conclusion holds for every solution at least 10 with at
most six prime factors counted with multiplicity.

## Why the search is finite and exhaustive

Enumerate distinct primes in increasing order. At each step choose the
positive multiplicity of the new prime, bounded by the remaining factor
count \(t\). Let the ratio for the current prefix be \(S/F\). Every
local factor in the ratio is strictly greater than one. If \(t>0\), an
integral final ratio is therefore at least \(T=\lfloor S/F\rfloor+1\).

For a prime \(p\) and exponent \(e=1\), the local ratio is
\((p+1)/(p-1)\). For \(e\ge2\), the geometric sum gives
\[
\frac{\sigma(p^e)}{\varphi(p^e)}<
\left(\frac{p}{p-1}\right)^2
\le\left(\frac{p+1}{p-1}\right)^e.
\]
The rightmost bound decreases with \(p\). If the next prime is \(p\),
the entire remaining product is consequently at most
\(((p+1)/(p-1))^t\). The next-prime loop can stop as soon as
\(S(p+1)^t<TF(p-1)^t\), a comparison of integers. Since \(T>S/F\),
this happens at a finite cutoff for each prefix. All factorization
branches are visited exactly once by unique factorization.

If only one factor remains, it has exponent one. For an integer
target ratio \(J\), solving \(S(p+1)=JF(p-1)\) gives
\(p=(JF+S)/(JF-S)\). The trial values of \(J\) start at \(T\) and end at
the ratio bound computed from the least permitted next integer. Only
integer quotients that are prime and in order are accepted.

Run python3 factors_fast.py 1 2 3 4 5 6. The independent slower loop
agreed at multiplicities 1 through 5. Lean checks the geometric sum
identity in PrimePowerBound.lean. The search, its transfer through
multiplicativity, and the digit checks use the written argument and
Python integers. The universal conjecture is open.

[Original OEIS entry](https://oeis.org/A140173) ·
[Prior smaller-multiplicity formalization](https://github.com/lean4human/L4H-20261226-041147-A3DE-FiroozbakhtTotientDigitSumFinalZero/issues/2)

Codex developed and checked the search and its pruning argument. Original
explanations are offered under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Code follows the repository license.
