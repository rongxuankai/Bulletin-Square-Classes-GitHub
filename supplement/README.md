# Computational supplement

**Square classes on the Bremner–Macleod cubic and the Hasse principle**  
Xuankai Rong, Shijiazhuang Tiedao University

Run this command from the directory containing the script, with Python 3.9 or later:

    python verify.py

All tests use the standard library and exact arithmetic. No downloaded data,
random seeds, environment variables or computer algebra packages are needed.
Use normal Python so that assertions are enabled. A successful run exits with
code 0 and prints the results in expected-output.txt. To compare the transcript
on Linux or macOS:

    python3 verify.py > actual-output.txt
    diff -u expected-output.txt actual-output.txt

| Manuscript result | Function | What is checked |
| --- | --- | --- |
| Section 2 and Table 1 | sieve_test | Orders of the reduced generators, all entries at 19 and 29, and the nonzero squares at 181 and 389. Odd multiples reaching infinity are listed with their torsion indices. |
| Section 2, second computation | independent_reduction | Rational group arithmetic followed by reduction of primitive projective cubic coordinates. |
| Theorem 1.2 and Lemma 3.1 | weight_tests | The 13 of 16 quadratic sign patterns and a finite cross-check of the general local criterion for weights up to 35 and primes up to 201. |
| Lemma 3.2 and Table 2 | local_tests | All relevant odd primes through 397, smooth lifting witnesses at soluble primes, the five valuation pairs and the obstructed classes modulo 16. |
| Section 4 and Figure 2 | cosets | All 48 elliptic points over the field of 47 elements, the rational reduction subgroup, and the 21 liftable points by coset. |
| Section 5 | counts | Least parameters and the squarefree/prime counts at one million from the local criteria. |

The elliptic group identity is represented by Python's None. In cubic
coordinates it is (1, -1, 0), and its coordinate product is -1.
The published Mordell–Weil generators are inputs. The manuscript proves the
infinite-family statements, prime equidistribution and asymptotics.
