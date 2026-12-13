import itertools
import math
import random
import unittest

from quadratic_norm_crt import simultaneous_units


class UnitsTest(unittest.TestCase):
    @staticmethod
    def valid(d,a,b,x,y,m):
        return math.gcd(x*x+d*y*y,m)==math.gcd((a-x)**2+d*(b-y)**2,m)==1

    def test_empty(self):
        self.assertEqual(simultaneous_units(0,1,0,[]),(0,0,1))

    def test_invalid_moduli(self):
        for p in (-3,0,1,4,25,143,3.5,True):
            with self.subTest(p=p), self.assertRaises(ValueError):
                simultaneous_units(12,1,1,[p])

    def test_no_silent_coercion(self):
        with self.assertRaises(TypeError):
            simultaneous_units(1.25,0,0,[2])
        with self.assertRaises(ValueError):
            simultaneous_units(1,0,0,[3,3.0])

    def test_small_prime_exhaustive(self):
        for p in (2,3,5,7,11):
            for d,a,b in itertools.product(range(p),repeat=3):
                result=simultaneous_units(d,a,b,[p])
                exists=any(self.valid(d,a,b,x,y,p)
                           for x,y in itertools.product(range(p),repeat=2))
                self.assertEqual(result is not None,exists,(p,d,a,b))
                if result is not None:
                    self.assertTrue(self.valid(d,a,b,*result),(p,d,a,b,result))

    def test_parity_explicit(self):
        self.assertIsNone(simultaneous_units(3,2,1,[2,3,5,7]))
        self.assertIsNotNone(simultaneous_units(2,2,1,[2,3,5,7]))

    def test_random_large_integer_inputs(self):
        rng=random.Random(131205)
        pool=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,104729]
        for _ in range(5000):
            params=[rng.getrandbits(128)*rng.choice([-1,1]) for _ in range(3)]
            d,a,b=params
            ps=rng.sample(pool,rng.randrange(len(pool)+1))
            res=simultaneous_units(*params,ps)
            self.assertEqual(res is None,2 in ps and (a+d*b)%2==1)
            if res is not None:
                x,y,m=res
                self.assertEqual(m,math.prod(ps))
                self.assertTrue(0<=x<m and 0<=y<m)
                self.assertTrue(self.valid(*params,*res))

    def test_order_and_dups(self):
        self.assertEqual(simultaneous_units(5,2,0,[5,7,2,5]),
                         simultaneous_units(5,2,0,[7,2,5]))


if __name__ == "__main__":
    unittest.main()
