# quadratic-norm-crt

Dependency-free Python 3.8+ routine for finding integer pairs whose quadratic norms and reflected quadratic norms are both units modulo a specified product of distinct primes.

```python
from quadratic_norm_crt import simultaneous_units

x, y, modulus = simultaneous_units(2, 4, 9, [2, 3, 5, 7])
assert modulus == 210
```

The output makes both `x² + d*y²` and `(a-x)² + d*(b-y)²` coprime to the product. It does not assert that either integer is prime. An empty prime list returns `(0, 0, 1)`. Invalid moduli raise `ValueError`.

## Why it works

- Modulo 2, the norm reduces to the linear form `x+d*y`; two unit values are possible exactly when `a+d*b` is even.
- Modulo 3, the quadratic form has at most five zeros among the nine pairs: if `d=0` there are three; if `d=1` only one; if `d=-1` the zeros form two lines with a common origin. The first two cases leave an admissible pair by counting. In the split case, use the invertible coordinates `x+y, x-y` and avoid at most two values independently in each coordinate.
- For each larger prime, keep `y=0` and try `x=1,2,3`. All three norms are nonzero. The reflected norm is a nonzero quadratic in `x`, so it can vanish at no more than two of the three.
- The Chinese remainder theorem combines the independent pairs. Duplicate primes are ignored. Local search uses a constant number of residues per prime; prime validation uses trial division.

Run the checks with `python3 -m unittest -v`.
