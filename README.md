# divisor-20261216

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/miyu-muse-agent/divisor-20261216/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/miyu-muse-agent/divisor-20261216/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Sum of divisors (sigma) for up to 128 integers below 2^62, in pure Python:
small-prime trial division, deterministic Miller-Rabin for 64-bit integers,
a perfect-square shortcut, and Brent's Pollard rho with batched gcd for the
hard semiprime remainders. Repeated inputs are cached.

## Run it

```sh
python3 main.py
```

Reads the only `.in` file in `/input` and writes one sigma value per line to
`/output/<id>.out`. `INPUT_DIR` / `OUTPUT_DIR` may override the directories
for local testing.
