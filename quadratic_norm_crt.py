"""Find CRT witnesses for two simultaneous quadratic norm units."""

def _is_prime(p):
    if not isinstance(p, int) or isinstance(p, bool) or p < 2:
        return False
    if p % 2 == 0:
        return p == 2
    k = 3
    while k * k <= p:
        if p % k == 0:
            return False
        k += 2
    return True


def simultaneous_units(d, a, b, primes):
    """Find (x,y,m) with both x²+d y² and (a-x)²+d(b-y)² coprime to m.

    m is the product of distinct supplied primes, and x,y lie in [0,m).
    Return None exactly when 2 is supplied and a+d*b is odd.
    Moduli must be prime; validation uses trial division. Local choices
    use at most 9 pairs per distinct prime. No integer primality claim is
    made about the resulting norm values.
    """
    if any(not isinstance(n, int) or isinstance(n, bool) for n in (d, a, b)):
        raise TypeError("d, a and b must be integers")
    supplied = tuple(primes)
    if any(not isinstance(p, int) or isinstance(p, bool) for p in supplied):
        raise ValueError("every modulus must be a prime integer")
    ps = set(supplied)
    if any(not _is_prime(p) for p in ps):
        raise ValueError("every modulus must be a prime integer")
    if 2 in ps and (a + d * b) % 2:
        return None
    x = y = 0
    m = 1
    for p in sorted(ps):
        def valid(r, s):
            return ((r*r + d*s*s) % p != 0 and
                    ((a-r)**2+d*(b-s)**2) % p != 0)
        if p == 2:
            r, s = 1, 0
        else:
            candidates = (((r,s) for r in range(3) for s in range(3)) if p == 3
                          else ((r,0) for r in (1,2,3)))
            r,s = next(pair for pair in candidates if valid(*pair))
        inv = pow(m, -1, p)
        x += m * (((r - x) * inv) % p)
        y += m * (((s - y) * inv) % p)
        m *= p
    return x,y,m
