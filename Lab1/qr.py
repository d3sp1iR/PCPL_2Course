import sys
import math

def get_coef(index, prompt):
    '''Читаем корректный коэффициент из командной строки или с клавиатуры.'''
    value = sys.argv[index] if len(sys.argv) > index else None
    while True:
        try:
            if value is None:
                value = input(prompt)
            return float(value)
        except ValueError:
            print('Некорректное значение. Повторите ввод.')
            value = None


def get_roots(a, b, c):
    '''Вычисление действительных корней биквадратного уравнения.'''
    discriminant = b * b - 4 * a * c
    if a == 0:
        y_values = [-c / b] if b != 0 else ([0.0] if c == 0 else [])
    elif discriminant >= 0:
        root_d = math.sqrt(discriminant)
        y_values = [(-b + root_d) / (2 * a)]
        if discriminant != 0:
            y_values.append((-b - root_d) / (2 * a))
    else:
        y_values = []
    result = []
    for y in y_values:
        if y > 0:
            result.extend((math.sqrt(y), -math.sqrt(y)))
        elif y == 0:
            result.append(0.0)
    return sorted(set(result))


def main():
    '''
    Основная функция
    '''
    a = get_coef(1, 'Введите коэффициент А:')
    b = get_coef(2, 'Введите коэффициент B:')
    c = get_coef(3, 'Введите коэффициент C:')
    # Вычисление корней
    roots = get_roots(a,b,c)
    # Вывод корней
    len_roots = len(roots)
    if len_roots == 0:
        print('Нет корней')
    elif len_roots == 1:
        print('Один корень: {}'.format(roots[0]))
    elif len_roots == 2:
        print('Два корня: {} и {}'.format(roots[0], roots[1]))
    

# Если сценарий запущен из командной строки
if __name__ == "__main__":
    main()

# Пример запуска
# qr.py 1 0 -4