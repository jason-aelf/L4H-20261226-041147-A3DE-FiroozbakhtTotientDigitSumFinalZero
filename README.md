# Must every multidigit solution of Firoozbakht’s divisor sum equation end in zero

## Original statement

For a positive integer $k$, let $\sigma(k)$ be the sum of all its positive divisors, $\varphi(k)$ the number of integers in $\{1,\ldots,k\}$ coprime to $k$, and $s(k)$ the sum of its decimal digits. Consider the equation
$$\sigma(k)=\varphi(k)s(k).$$

Must every integer solution $k\ge 10$ be divisible by $10$?

## Source or original work

Farideh Firoozbakht posed the question in 2008. Amiram Eldar later supplied an extended table using Jud McCranie’s data.

## Definitions and assumptions

Divisors include $1$ and $k$. Use the usual decimal expansion. In particular $\varphi(1)=1$.

[Portal preparation and Lean input](lean/preparation/portal-publication/README.md)

## Original paper

Farideh Firoozbakht on divisor sums, totients and decimal digit sums

https://raw.githubusercontent.com/oeis/oeisdata/faa633fea89877e0ae9f325dad0f9609bc33431e/seq/A140/A140173.seq

Paper 6b2f2a9efe0c2a492ddaa024 / 3 / root

SHA-256: 4fe7bc00cd4dfb4bc02119e714794af7ad16b5ab49f5b0e423917cbbab9d03e8

Farideh Firoozbakht, OEIS A140173, revision twenty four, lines five and six, the question about every term with at least two digits.

%N A140173 Numbers k such that sigma(k) = phi(k)*(sum of the digits of k).
%C A140173 Is it true that 10 divides all multi-digit terms of the sequence?
