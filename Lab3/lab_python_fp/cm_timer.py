"""Two equivalent context managers for measuring elapsed time."""

from contextlib import contextmanager
from time import perf_counter


class cm_timer_1:
    def __enter__(self):
        self._started = perf_counter()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print(f"time: {perf_counter() - self._started:.6f}")
        return False


@contextmanager
def cm_timer_2():
    started = perf_counter()
    try:
        yield
    finally:
        print(f"time: {perf_counter() - started:.6f}")


if __name__ == "__main__":
    with cm_timer_1():
        sum(range(10000))
    with cm_timer_2():
        sum(range(10000))
