def binary_search(values, target):
    low = 0
    high = len(values) - 1
    while low <= high:
        middle = (low + high) // 2
        if values[middle] == target:
            return middle
        if values[middle] < target:
            low = middle + 1  # search right
        else:
            high = middle - 1  # search left
    return -1


n = int(input())
values = []
for x in input().split():
    values.append(int(x))
target = int(input())
print(binary_search(values, target))
