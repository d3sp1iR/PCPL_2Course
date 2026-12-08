"""Решение биквадратного уравнения с сопоставлением с образцом."""
import math
import sys


def roots_for_y(y):
    match y:
        case value if value > 0:
            root = math.sqrt(value)
            return (root, -root)
        case 0:
            return (0.0,)
        case _:
            return ()


def solve(a, b, c):
    discriminant = b * b - 4 * a * c
    match (a, b, c, discriminant):
        case (0, 0, 0, _):
            roots = (0.0,)
        case (0, 0, _, _):
            roots = ()
        case (0, _, _, _):
            roots = roots_for_y(-c / b)
        case (_, _, _, d) if d < 0:
            roots = ()
        case (_, _, _, d):
            y1 = (-b + math.sqrt(d)) / (2 * a)
            y2 = (-b - math.sqrt(d)) / (2 * a)
            roots = roots_for_y(y1) + roots_for_y(y2)
    return discriminant, sorted(set(roots))


def coefficient(position, name):
    value = sys.argv[position] if len(sys.argv) > position else None
    while True:
        try:
            if value is None:
                value = input(f"Введите коэффициент {name}: ")
            return float(value)
        except ValueError:
            print("Некорректное значение. Повторите ввод.")
            value = None


def main():
    a, b, c = (coefficient(i, name) for i, name in ((1, "A"), (2, "B"), (3, "C")))
    discriminant, roots = solve(a, b, c)
    print(f"Дискриминант: {discriminant:g}")
    print("Действительные корни:" if roots else "Действительных корней нет",
          " ".join(f"{root:g}" for root in roots))


if __name__ == "__main__":
    main()
