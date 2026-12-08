"""Sort values by descending absolute value."""


def abs_value(value):
    return abs(value)


data = [4, -30, 30, 100, -100, 123, 1, 0, -1, -4]

if __name__ == "__main__":
    result_with_lambda = sorted(data, key=lambda value: abs(value), reverse=True)
    print(result_with_lambda)

    result = sorted(data, key=abs_value, reverse=True)
    print(result)
