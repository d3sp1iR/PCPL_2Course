"""Решение биквадратного уравнения объектно-ориентированным способом."""
import math
import sys


class BiquadraticEquation:
    def __init__(self, a, b, c):
        self.a, self.b, self.c = a, b, c

    def solve(self):
        d = self.b ** 2 - 4 * self.a * self.c
        y_values = []
        if self.a != 0 and d >= 0:
            root_d = math.sqrt(d)
            y_values = [(-self.b + root_d) / (2 * self.a)]
            if d != 0:
                y_values.append((-self.b - root_d) / (2 * self.a))
        elif self.a == 0 and self.b != 0:
            y_values = [-self.c / self.b]
        elif self.a == 0 and self.b == 0 and self.c == 0:
            return d, [0.0]
        roots = []
        for y in y_values:
            if y > 0:
                roots.extend([math.sqrt(y), -math.sqrt(y)])
            elif y == 0:
                roots.append(0.0)
        return d, sorted(set(roots))


def read_coefficient(position, prompt):
    value = sys.argv[position] if len(sys.argv) > position else None
    while True:
        try:
            if value is None:
                value = input(prompt)
            return float(value)
        except ValueError:
            print("Некорректное значение. Повторите ввод.")
            value = None


def main():
    equation = BiquadraticEquation(*(read_coefficient(i, f"Введите коэффициент {name}: ")
                                     for i, name in ((1, "A"), (2, "B"), (3, "C"))))
    discriminant, roots = equation.solve()
    print(f"Дискриминант: {discriminant:g}")
    print("Действительные корни:" if roots else "Действительных корней нет",
          " ".join(f"{root:g}" for root in roots))


if __name__ == "__main__":
    main()
