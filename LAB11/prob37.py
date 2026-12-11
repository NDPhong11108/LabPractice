def print_inverted_sequential(n):
    for i in range(n, 0, -1):
        print("*" * i)


def print_inverted_recursive(n):
    if n == 0:
        return
    print("*" * n)
    print_inverted_recursive(n - 1)


n = int(input())
print("Sequential:")
print_inverted_sequential(n)
print("Recursive:")
print_inverted_recursive(n)
