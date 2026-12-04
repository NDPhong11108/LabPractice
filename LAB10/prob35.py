def first_at_least(values, x):
    # binary search for the first index whose value is >= x
    low = 0
    high = len(values)
    while low < high:
        middle = (low + high) // 2
        if values[middle] < x:
            low = middle + 1
        else:
            high = middle
    return low


def count_in_range(values, lower, upper):
    # values <= upper are the values < upper + 1 (all numbers are integers)
    return first_at_least(values, upper + 1) - first_at_least(values, lower)


n, q = input().split()
values = []
for x in input().split():
    values.append(int(x))
for _ in range(int(q)):
    lower, upper = input().split()
    print(count_in_range(values, int(lower), int(upper)))
