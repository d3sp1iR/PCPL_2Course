
# используется для сортировки
from operator import itemgetter


class Musician:
    """Музыкант"""

    def __init__(self, id, name, salary, orchestra_id):
        self.id = id
        self.name = name
        self.salary = salary
        self.orchestra_id = orchestra_id


class Orchestra:
    """Оркестр"""

    def __init__(self, id, name):
        self.id = id
        self.name = name


class MusicianOrchestra:
    """
    'Музыканты оркестра' для реализации
    связи многие-ко-многим
    """

    def __init__(self, orchestra_id, musician_id):
        self.orchestra_id = orchestra_id
        self.musician_id = musician_id


# Оркестры
orchestras = [
    Orchestra(1, 'Государственный симфонический оркестр'),
    Orchestra(2, 'Молодёжный оркестр'),
    Orchestra(3, 'Камерный ансамбль'),
    Orchestra(4, 'Джазовый оркестр'),
]

# Музыканты
musicians = [
    Musician(1, 'Анна Соколова', 70000, 1),
    Musician(2, 'Борис Миронов', 85000, 1),
    Musician(3, 'Виктор Орлов', 60000, 2),
    Musician(4, 'Дарья Белова', 90000, 3),
    Musician(5, 'Егор Волков', 75000, 4),
]

# Связи музыкантов и оркестров
musicians_orchestras = [
    MusicianOrchestra(1, 1),
    MusicianOrchestra(1, 2),
    MusicianOrchestra(2, 2),
    MusicianOrchestra(2, 3),
    MusicianOrchestra(4, 5),
]


def main():
    """Основная функция"""

    # Соединение данных один-ко-многим
    one_to_many = [
        (m.name, m.salary, o.name)
        for o in orchestras
        for m in musicians
        if m.orchestra_id == o.id
    ]

    # Соединение данных многие-ко-многим
    many_to_many_temp = [
        (o.name, mo.orchestra_id, mo.musician_id)
        for o in orchestras
        for mo in musicians_orchestras
        if o.id == mo.orchestra_id
    ]

    many_to_many = [
        (m.name, m.salary, orchestra_name)
        for orchestra_name, orchestra_id, musician_id
        in many_to_many_temp
        for m in musicians
        if m.id == musician_id
    ]

    print('Задание А1')

    # Сортировка по названию оркестра
    res_11 = sorted(one_to_many, key=itemgetter(2))
    print(res_11)

    print('\nЗадание А2')

    res_12_unsorted = []

    # Перебираем все оркестры
    for o in orchestras:

        # Список музыкантов оркестра
        o_musicians = list(
            filter(lambda i: i[2] == o.name, one_to_many)
        )

        # Если оркестр не пустой
        if len(o_musicians) > 0:

            # Зарплаты музыкантов оркестра
            salaries = [salary for _, salary, _ in o_musicians]

            # Суммарная зарплата музыкантов
            salary_sum = sum(salaries)

            res_12_unsorted.append((o.name, salary_sum))

    # Сортировка по суммарной зарплате
    res_12 = sorted(
        res_12_unsorted,
        key=itemgetter(1),
        reverse=True
    )

    print(res_12)

    print('\nЗадание А3')

    res_13 = {}

    # Перебираем все оркестры
    for o in orchestras:

        if 'оркестр' in o.name.lower():

            # Список музыкантов оркестра
            o_musicians = list(
                filter(
                    lambda i: i[2] == o.name,
                    many_to_many
                )
            )

            # Только имена музыкантов
            musician_names = [x for x, _, _ in o_musicians]

            # Добавляем результат в словарь
            # ключ - название оркестра,
            # значение - список музыкантов
            res_13[o.name] = musician_names

    print(res_13)


if __name__ == '__main__':
    main()
