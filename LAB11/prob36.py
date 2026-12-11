def power_sequential(a, b):
    result = 1
    for _ in range(b):
        result *= a
    return result


def power_recursive(a, b):
    if b == 0:
        return 1
    return a * power_recursive(a, b - 1)


a, b = map(int, open(0).read().split())
print("Sequential:", power_sequential(a, b))
print("Recursive:", power_recursive(a, b))
