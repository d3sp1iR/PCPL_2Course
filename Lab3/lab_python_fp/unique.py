"""Iterator that yields each input value only once."""


class Unique:
    def __init__(self, items, **kwargs):
        self._items = iter(items)
        self._ignore_case = kwargs.get("ignore_case", False)
        if not isinstance(self._ignore_case, bool):
            raise TypeError("ignore_case must be bool")
        self._seen = set()

    def __iter__(self):
        return self

    def __next__(self):
        for item in self._items:
            key = item.casefold() if self._ignore_case and isinstance(item, str) else item
            try:
                already_seen = key in self._seen
            except TypeError:
                raise TypeError("Unique requires hashable values") from None
            if not already_seen:
                self._seen.add(key)
                return item
        raise StopIteration


if __name__ == "__main__":
    print(list(Unique([1, 1, 2, 2, 3])))
    print(list(Unique(["a", "A", "b", "B"], ignore_case=True)))
