def sort_temperatures(temperatures):
    counts = [0] * 41  # index 0 is -20, index 40 is 20
    for t in temperatures:
        counts[t + 20] += 1
    result = []
    for i in range(41):
        for _ in range(counts[i]):
            result.append(i - 20)
    return result


n = int(input())
temperatures = []
for x in input().split():
    temperatures.append(int(x))
print(*sort_temperatures(temperatures))
