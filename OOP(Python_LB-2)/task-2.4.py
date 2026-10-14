
from math import gcd, isqrt

class MathUtils:
    """Provides mathematical utilities."""

    @staticmethod
    def gcd(a, b):
        """Returns greatest common divisor."""
        return gcd(a, b)

    @staticmethod
    def is_prime(n):
        """Checks whether n is prime."""
        return n >= 2 and all(n % i for i in range(2, isqrt(n) + 1))

    @staticmethod
    def factorial(n):
        """Calculates factorial."""
        if n < 0:
            raise ValueError("Negative number")
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result

    @staticmethod
    def fibonacci(n):
        """Returns first n Fibonacci numbers."""
        a, b, result = 0, 1, []
        for _ in range(n):
            result.append(a)
            a, b = b, a + b
        return result

print(MathUtils.gcd(12, 8))
print(MathUtils.factorial(5))
print(MathUtils.is_prime(7), MathUtils.fibonacci(5))

assert MathUtils.gcd(12, 8) == 4
assert MathUtils.is_prime(7)
assert MathUtils.factorial(0) == 1
assert MathUtils.fibonacci(5) == [0, 1, 1, 2, 3]
