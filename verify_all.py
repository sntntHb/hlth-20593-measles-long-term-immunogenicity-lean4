import random
from fractions import Fraction

def reff(R0, p, e):
    return R0 * (1 - p * e)

def main():
    rng = random.Random(20593)
    for _ in range(5000):
        R0 = Fraction(rng.randint(12, 18), 1)
        p = Fraction(rng.randint(80, 99), 100)
        e1 = Fraction(rng.randint(60, 89), 100)
        e0 = e1 + Fraction(rng.randint(1, 10), 100)
        assert reff(R0, p, e1) - reff(R0, p, e0) == R0 * p * (e0 - e1) > 0
        assert (reff(R0, p, e0) < 1) == ((R0 - 1) / R0 < p * e0)

        r = Fraction(rng.randint(50, 99), 100)
        ePost = e1 + (1 - e1) * r
        assert reff(R0, p, e1) - reff(R0, p, ePost) == R0 * p * (1 - e1) * r > 0

        f1 = Fraction(rng.randint(1, 20), 100)
        f2 = Fraction(rng.randint(1, 30), 100)
        assert 1 - (1 - f1) * (1 - f2) == f1 + f2 - f1 * f2
        assert f1 < 1 - (1 - f1) * (1 - f2) < f1 + f2

    # Exact Lean RatQ witness (R0=15, p=0.95, e=0.90 -> Reff=2.175 > 1; booster r=0.90 -> ePost=0.99 -> Reff=0.8925 < 1)
    R0, p, e, r = Fraction(15), Fraction(19, 20), Fraction(9, 10), Fraction(9, 10)
    assert reff(R0, p, e) > 1 and reff(R0, p, e + (1 - e) * r) < 1
    print("HLTH-20593 VERIFY_ALL_PASS (5000 randomized Fraction trials + exact witness)")

if __name__ == "__main__":
    main()
