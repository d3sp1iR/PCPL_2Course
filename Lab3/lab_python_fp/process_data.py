"""Process vacancy data with the functional-programming helpers."""

import json
import os
import sys

try:
    from lab_python_fp.cm_timer import cm_timer_1
    from lab_python_fp.gen_random import gen_random
    from lab_python_fp.print_result import print_result
    from lab_python_fp.unique import Unique
except ModuleNotFoundError:  # Direct execution as ``python process_data.py``.
    from cm_timer import cm_timer_1
    from gen_random import gen_random
    from print_result import print_result
    from unique import Unique


def _vacancy_name(vacancy):
    """Extract a vacancy name from the supported JSON field names."""
    if isinstance(vacancy, dict):
        return vacancy.get("name", vacancy.get("title", ""))
    return str(vacancy)


@print_result
def f1(arg):
    return sorted(Unique(map(_vacancy_name, arg), ignore_case=True), key=str.casefold)


@print_result
def f2(arg):
    return list(filter(lambda name: name.casefold().startswith("программист"), arg))


@print_result
def f3(arg):
    return list(map(lambda name: f"{name} с опытом Python", arg))


@print_result
def f4(arg):
    salaries = gen_random(len(arg), 100000, 200000)
    return [f"{name}, зарплата {salary} руб." for name, salary in zip(arg, salaries)]


def load_data(path):
    with open(path, encoding="utf-8") as file:
        return json.load(file)


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.dirname(__file__)), "data_light.json"
    )
    data = load_data(path)
    with cm_timer_1():
        f4(f3(f2(f1(data))))
