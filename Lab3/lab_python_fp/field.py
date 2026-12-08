"""Generator for selecting fields from a sequence of dictionaries."""


def field(items, *args):
    """Yield selected values or dictionaries with selected non-None fields."""
    if not args:
        raise AssertionError("at least one field name is required")

    for item in items:
        if len(args) == 1:
            value = item.get(args[0])
            if value is not None:
                yield value
            continue

        selected = {name: item[name] for name in args
                    if item.get(name) is not None}
        if selected:
            yield selected


if __name__ == "__main__":
    goods = [
        {"title": "Ковер", "price": 2000, "color": "green"},
        {"title": "Диван для отдыха", "price": None, "color": "black"},
    ]
    print(list(field(goods, "title")))
    print(list(field(goods, "title", "price")))
