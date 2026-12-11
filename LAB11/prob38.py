def sum_odd_digits(n):
    # base case: no digits left
    if n == 0:
        return 0

    # separate the last digit from the rest of the number
    last_digit = n % 10
    rest = n // 10

    # keep the last digit only if it is odd
    if last_digit % 2 == 1:
        odd_part = last_digit
    else:
        odd_part = 0

    # add it to the answer for the remaining digits
    return odd_part + sum_odd_digits(rest)


n = int(input())
print(sum_odd_digits(n))
