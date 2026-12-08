"""Решение биквадратного уравнения процедурным способом.

Уравнение имеет вид A*x^4 + B*x^2 + C = 0.
"""
import math
import sys


def read_coefficient(position, prompt):
    """Получить действительный коэффициент из CLI или с клавиатуры."""
    command_line_value = sys.argv[position] if len(sys.argv) > position else None
    while True:
        value = command_line_value
        command_line_value = None
        if value is None:
            value = input(prompt)
        try:
            return float(value)
        except ValueError:
            print("Некорректное значение. Повторите ввод.")


def solve_biquadratic(a, b, c):
    """Вернуть дискриминант уравнения относительно y=x^2 и его корни x."""
    discriminant = b * b - 4 * a * c
    y_values = []

    if a != 0:
        if discriminant >= 0:
            sqrt_discriminant = math.sqrt(discriminant)
            y_values = [(-b + sqrt_discriminant) / (2 * a)]
            if discriminant != 0:
                y_values.append((-b - sqrt_discriminant) / (2 * a))
    elif b != 0:
        y_values = [-c / b]
    elif c == 0:
        return discriminant, [0.0]

    roots = []
    for y in y_values:
        if y > 0:
            roots.extend((math.sqrt(y), -math.sqrt(y)))
        elif y == 0:
            roots.append(0.0)
    return discriminant, sorted(set(roots))


def main():
    a = read_coefficient(1, "Введите коэффициент A: ")
    b = read_coefficient(2, "Введите коэффициент B: ")
    c = read_coefficient(3, "Введите коэффициент C: ")
    discriminant, roots = solve_biquadratic(a, b, c)
    print(f"Дискриминант: {discriminant:g}")
    if roots:
        print("Действительные корни:", " ".join(f"{root:g}" for root in roots))
    else:
        print("Действительных корней нет")


if __name__ == "__main__":
    main()
