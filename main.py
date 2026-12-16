import os
from math import gcd, isqrt
from pathlib import Path

# Small primes up to 1000, by a plain sieve.
_sieve = bytearray(b"\x01") * 1001
_sieve[0:2] = b"\x00\x00"
for _i in range(2, 32):
    if _sieve[_i]:
        _sieve[_i * _i :: _i] = b"\x00" * len(_sieve[_i * _i :: _i])
SMALL = [i for i in range(1001) if _sieve[i]]
del _sieve, _i


def is_prime(n):
    """Deterministic Miller-Rabin for n < 2**64."""
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 325, 9375, 28178, 450775, 1795265022, 9780504):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    """Brent's Pollard rho; returns a nontrivial factor of composite n."""
    for c in range(1, 1000):
        y, r, q, g = 2, 1, 1, 1
        while g == 1:
            x, q = y, 1
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(256, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 256
            r *= 2
        if g == n:  # backtrack one step at a time
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
    raise RuntimeError("rho failed")


def factor(n):
    """Return {prime: exponent} for n >= 1."""
    out = {}
    for p in SMALL:
        if p * p > n:
            break
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        if n == 1:
            return out
    stack = [n] if n > 1 else []
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime(m):
            out[m] = out.get(m, 0) + 1
            continue
        r = isqrt(m)
        if r * r == m:
            stack += [r, r]
            continue
        d = rho(m)
        stack += [d, m // d]
    return out


def sigma(n):
    total = 1
    for p, e in factor(n).items():
        total *= (pow(p, e + 1) - 1) // (p - 1)
    return total


def main():
    in_dir = Path(os.environ.get("INPUT_DIR", "/input"))
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    src = next(in_dir.glob("*.in"))
    nums = list(map(int, src.read_bytes().split()))
    cache, lines = {}, []
    for x in nums[1 : 1 + nums[0]]:
        if x not in cache:
            cache[x] = sigma(x)
        lines.append(str(cache[x]))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / (src.stem + ".out")).write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
