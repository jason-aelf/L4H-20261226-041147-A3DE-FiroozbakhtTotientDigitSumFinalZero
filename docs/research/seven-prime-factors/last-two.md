# Exact completion with two remaining prime factors

Write \(S/F\) for the current divisor-sum to totient ratio. For a
prospective final ratio \(J\), put \(a=JF\) and \(b=S\).
Since further local factors exceed one, \(a>b\).

If the remaining factors are distinct primes \(p<q\), the candidate
equation is \(a(p-1)(q-1)=b(p+1)(q+1)\). It is equivalent to
\[
((a-b)p-(a+b))((a-b)q-(a+b))=4ab.
\]
Both factors on the left are positive: \(a/b\) exceeds each of the
two individual prime ratios. Thus it suffices to enumerate pairs of
positive divisors of \(4ab\) in increasing order, solve the two linear
equations for \(p,q\), and keep the admissible primes. The strict
divisor ordering implements \(p<q\).

If both factors are \(p\), the equation is
\(ap(p-1)=b(p^2+p+1)\). It reduces to
\[
(2(a-b)p-(a+b))^2=(a+b)^2+4(a-b)b.
\]
The second integer root, if any, is negative because the product
of the two roots of the corresponding quadratic in \(p\) is negative.
The positive candidate is therefore obtained by taking an exact square
root and checking the resulting integer quotient.

The bound on \(J\) from the original search applies unchanged. The
Lean file checks both integer identities. The candidate filter for the
final-zero conjecture prunes a prefix once it contains both 2 and 5,
since every extension is then divisible by ten.

## Reproduction and order-seven result

At multiplicity seven, all 70,000 integral-ratio candidates were
checked. The only digit-sum solution is 25,080, an existing A140173
term with digit sum 15. The run restricted to labels not divisible
by 10 checked 61,437 candidates and found no solution.

Run the full search with python3 factors_two_left.py 1 2 3 4 5 6 7,
and the restricted search with python3 counterexamples.py 4 5 6 7.
Run LastTwo.lean with Lean 4.35.0 at trust zero and with warnings
treated as errors.

The primality test uses the established seven-base deterministic
range below 2^64. Above it, a passing candidate is checked by exact
trial division. The divisor product is factored by exact trial
division. [Deterministic base bound](https://miller-rabin.appspot.com/)
