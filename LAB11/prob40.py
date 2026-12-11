def permute(remaining, current):
    # base case: nothing left to choose, print the permutation
    if len(remaining) == 0:
        print(*current)
        return

    # choose each remaining number in turn (list is sorted, so output is in order)
    for i in range(len(remaining)):
        permute(remaining[:i] + remaining[i + 1:], current + [remaining[i]])


numbers = sorted(map(int, input().split()))
permute(numbers, [])
