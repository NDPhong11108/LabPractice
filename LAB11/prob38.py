def sum_odd_digits(n):
    if n == 0:
        return 0
    d = n % 10
    return (d if d % 2 == 1 else 0) + sum_odd_digits(n // 10)


print(sum_odd_digits(int(input())))
