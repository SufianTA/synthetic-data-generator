"""Generate two reproducible Gaussian test signals with a specified population correlation."""

import argparse
import json
import math
import sys


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def number(value):
    need(type(value) in (int, float) and math.isfinite(value), "expected a finite number")
    return value


def integer(value, minimum=1):
    need(type(value) is int and value >= minimum, f"expected integer >= {minimum}")
    return value


def generate(rows, rho, seed):
    import random
    need(integer(rows) <= 100000, "too many rows")
    need(abs(number(rho)) <= 1, "correlation outside [-1, 1]")
    rng = random.Random(integer(seed, 0))
    weight = math.sqrt((1 - rho) * (1 + rho))
    result = []
    for _ in range(rows):
        x, noise = rng.gauss(0, 1), rng.gauss(0, 1)
        result.append([x, x * rho + noise * weight])
    return result


EXAMPLE = {'rows': 4, 'rho': -0.8, 'seed': 17}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", default="-", help="JSON file or - for standard input")
    parser.add_argument("--example", action="store_true", help="run the example from the README")
    args = parser.parse_args()
    try:
        if args.example:
            data = EXAMPLE
        elif args.path == "-":
            data = json.load(sys.stdin)
        else:
            with open(args.path, encoding="utf-8") as stream:
                data = json.load(stream)
        need(isinstance(data, dict), "expected a JSON object")
        print(json.dumps(generate(**data), indent=2, allow_nan=False, ensure_ascii=False))
    except (OSError, TypeError, ValueError, KeyError, ArithmeticError) as exc:
        print(f"Input error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
