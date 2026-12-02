"""Recompute the tables, the coset diagram and the counts using Python >= 3.9."""
from itertools import product
from math import isqrt


def cubic(a, b, c):
    s = a + b + c
    return s**3 - 6*s*(a*b + b*c + c*a) + 7*a*b*c


def derivative(a, b, c):
    """Derivative of the cubic with respect to its first argument."""
    s = a + b + c
    return 3*s*s - 6*(a*b+b*c+c*a+s*(b+c)) + 7*b*c


def add(P, Q, p):
    if P is None:
        return Q
    if Q is None:
        return P
    x, y = P
    u, v = Q
    if x == u and (y+v) % p == 0:
        return None
    num, den = (3*x*x+218*x+224, 2*y) if P == Q else (v-y, u-x)
    slope = num*pow(den, -1, p) % p
    w = (slope*slope-109-x-u) % p
    return w, (slope*(x-w)-y) % p


def cyclic(point, p):
    points = [None]
    while True:
        new = add(points[-1], point, p)
        if new is None:
            return points
        points.append(new)


def coords(P):
    if P is None:
        return 1, -1, 0
    x, y = P
    return 56-x+y, 56-x-y, -56-12*x


def sieve_test():
    for p, order in [(19, 6), (29, 4), (181, 16), (389, 12)]:
        G = cyclic((-4 % p, 28 % p), p)
        T = cyclic((56 % p, 728 % p), p)
        assert len(G) == order and len(T) == 6
        rows = []
        at_infinity = []
        for j, t in enumerate(T):
            row = set()
            for m in range(1, order, 2):
                point = add(t, G[m], p)
                if point is None:
                    at_infinity.append((m,j))
                a, b, _ = coords(point)
                row.add(a*b % p)
            rows.append(row)
        assert at_infinity == ([(3,3)] if p == 19 else [])
        print(f"p = {p}: odd (m,j) giving O:", at_infinity)
        squares = {i*i % p for i in range(p)}
        survivors = [j for j, row in enumerate(rows) if row & squares]
        if p in (181,389):
            values = set.union(*rows)
            expected = ({5,38,60,75,79,82,87,101,102,132,137,176} if p == 181
                        else {86,87,93,99,187,304})
            assert values == expected
            assert values <= squares-{0} and 2 not in squares
        else:
            assert survivors == ([0, 1, 5] if p == 19 else [2, 3, 4])
            table = ([[1,4],[0,7,13],[2,3,18],[12,18],[2,3,18],[0,7,13]]
                     if p == 19 else [[3],[11,14],[4,26],[23],[4,26],[11,14]])
            assert list(map(sorted, rows)) == table
        print("p =", p, "residues by torsion class:", list(map(sorted, rows)))


def cosets():
    p = 47
    points = [None] + [(x, y) for x, y in product(range(p), repeat=2)
                        if (y*y-x**3-109*x*x-224*x) % p == 0]
    G = cyclic((43, 28), p)
    assert len(points) == 48 and len(G) == 12 and G[10] == (56 % p, 728 % p)
    residues = {i*i % p for i in range(p)}
    remaining = set(points)
    marked = []
    for rep in [None, (6, 19), (7, 22), (7, 25)]:
        hits = []
        for j, g in enumerate(G):
            point = add(rep, g, p)
            remaining.remove(point)
            a, b, c = coords(point)
            if all(n % p in residues for n in (2*a*b, 3*a*c, 6*b*c)):
                hits.append(j)
        marked.append(hits)
    assert not remaining
    assert marked == [[], [0,1,2,4,5,6,8,9,10], [0,3,4,7,8,11], [0,1,4,5,8,9]]
    print("Figure 2. Liftable columns:", marked)


def valuation(n):
    return (abs(n) & -abs(n)).bit_length()-1 if n else float("inf")


def local_tests():
    bad = []
    for p in range(3, 398, 4):
        if any(p % q == 0 for q in range(2, isqrt(p)+1)):
            continue
        found, smooth = False, False
        for y in range((p+1)//2):
            for x in range(y+1):
                a, b = x*x % p, y*y % p
                if cubic(a, b, 1) % p == 0:
                    found = True
                    if 2*x*derivative(a, b, 1) % p or 2*y*derivative(b, a, 1) % p:
                        smooth = True
                        break
            if smooth:
                break
        if not found:
            bad.append(p)
        else:
            assert smooth
    assert bad == [3, 11, 19, 31]
    for k,d,(x,y,z),v in [(1,1,(1,2,3),5), (1,3,(1,1,1),6), (1,5,(1,1,2),8),
                            (1,7,(1,1,1),5), (2,3,(1,2,3),5)]:
        a,b,c = x*x,k*y*y,d*z*z
        gradient = [2*x*derivative(a,b,c), 2*k*y*derivative(b,a,c), 2*d*z*derivative(c,a,b)]
        assert valuation(cubic(a,b,c)) == v and min(map(valuation,gradient)) == 2
        print(f"Table 2: (k,d)=({k},{d}), witness={(x,y,z)}, (v,e)=({v},2)")
    for k,d in [(2,1),(2,5),(1,2),(1,6),(1,10),(1,14)]:
        for a,b,c in product((0,1,4,9), repeat=3):
            if (a|b|c) & 1:
                assert cubic(a,k*b,d*c) % 16
    print("Odd exceptional primes:", bad, "; all 2-adic tests passed.")


def counts(bound=10**6):
    smallest = [0]*(bound+1)
    for p in range(2, bound+1):
        if not smallest[p]:
            for j in range(p, bound+1, p):
                if not smallest[j]:
                    smallest[j] = p
    total, primes, first = [0,0], [0,0], [None,None]
    for d in range(1, bound+1, 2):
        n, factors = d, []
        while n > 1:
            p = smallest[n]
            n //= p
            if n % p == 0:
                break
            factors.append(p)
        else:
            ok1 = (all(p % 24 in {1,5,13,17,23} for p in factors) and
                   all(pow(d,(q-1)//2,q) == q-1 for q in (3,11,19,31)))
            ok2 = (all(p % 24 not in {5,7} for p in factors) and
                   d % 4 == 3 and pow(d,15,31) == 30)
            for i, ok in enumerate((ok1,ok2)):
                if ok:
                    total[i] += 1
                    primes[i] += int(len(factors) == 1)
                    if first[i] is None:
                        first[i] = d
    assert (first,total,primes) == ([29,3],[7616,46774],[3683,14785])
    print("Least parameters, counts to 10^6, prime counts:",first,total,primes)


def weight_tests():
    """Compare the local character test with direct axis-root enumeration."""
    checked = 0
    for p in range(5, 202):
        if any(p % q == 0 for q in range(2, isqrt(p) + 1)):
            continue
        squares = {r*r % p for r in range(p)}
        for k in range(1, 36):
            if k % p == 0:
                continue
            character = -k % p in squares or (2*k % p in squares and 3 in squares)
            root = any(cubic(r*r,k,0) % p == 0 for r in range(p))
            assert character == root, (k,p)
            checked += 1
    from itertools import product
    excluded = sum(a < 0 or b < 0 or (c == d == 1)
                   for a,b,c,d in product((-1,1), repeat=4))
    assert excluded == 13
    print("Four-character sieve:", excluded, "of 16 sign patterns")
    print("Local axis criterion:", checked, "weight-prime checks")


def independent_reduction():
    """Compute rational multiples first, then reduce primitive cubic coordinates."""
    from fractions import Fraction
    from functools import reduce
    from math import gcd, lcm
    def rational_add(P,Q):
        if P is None:
            return Q
        if Q is None:
            return P
        x,y = P
        u,v = Q
        if x == u and y == -v:
            return None
        m = (3*x*x+218*x+224)/(2*y) if P == Q else (v-y)/(u-x)
        z = m*m-109-x-u
        return z, m*(x-z)-y
    G = (Fraction(-4),Fraction(28))
    T = (Fraction(56),Fraction(728))
    classes = {p: [set() for _ in range(6)] for p in (19,29,181,389)}
    P = G
    for m in range(1,16,2):
        Q = P
        for j in range(6):
            a,b,c = coords(Q)
            den = lcm(a.denominator,b.denominator,c.denominator)
            A = [int(t*den) for t in (a,b,c)]
            g = reduce(gcd,A)
            A = [n//g for n in A]
            assert cubic(*A) == 0
            for p,rows in classes.items():
                value = pow(A[0]*A[1] % p,(p-1)//2,p)
                rows[j].add(0 if value == 0 else (1 if value == 1 else -1))
            Q = rational_add(Q,T)
        P = rational_add(rational_add(P,G),G)
    assert all(row == {1} for p in (181,389) for row in classes[p])
    for p,expected in ((19,[0,1,5]),(29,[2,3,4])):
        assert [i for i,row in enumerate(classes[p]) if row & {0,1}] == expected
    print("Independent check via rational multiples and primitive reduction passed.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O so that the certificate checks run.")
    assert 16*224**2*(109**2-896) == 2**14*5*7**2*13**3
    sieve_test()
    independent_reduction()
    weight_tests()
    cosets()
    local_tests()
    counts()
