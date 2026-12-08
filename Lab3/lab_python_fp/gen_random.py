"""Random integer generator."""

import random


def gen_random(num_count, begin, end):
    """Yield *num_count* random integers in the inclusive interval."""
    if num_count < 0:
        raise ValueError("num_count must be non-negative")
    if begin > end:
        raise ValueError("begin must not exceed end")
    for _ in range(num_count):
        yield random.randint(begin, end)


if __name__ == "__main__":
    print(list(gen_random(5, 1, 3)))
