def count_in_range(values, lower, upper):
    bounds = []
    # first index with value >= lower, then first index with value > upper (>= upper + 1)
    for x in (lower, upper + 1):
        low = 0
        high = len(values)
        while low < high:
            middle = (low + high) // 2
            if values[middle] < x:
                low = middle + 1
            else:
                high = middle
        bounds.append(low)
    return bounds[1] - bounds[0]


n, q = input().split()
values = []
for x in input().split():
    values.append(int(x))
for _ in range(int(q)):
    lower, upper = input().split()
    print(count_in_range(values, int(lower), int(upper)))
