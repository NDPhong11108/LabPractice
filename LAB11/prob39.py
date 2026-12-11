import sys
sys.setrecursionlimit(5000)


def count_char_recursive(s, c):
    # base case: empty string has no characters to count
    if s == "":
        return 0

    # separate the first character from the rest of the string
    first = s[0]
    rest = s[1:]

    # count 1 if the first character matches, otherwise 0
    if first == c:
        match = 1
    else:
        match = 0

    # add it to the count for the remaining characters
    return match + count_char_recursive(rest, c)


s = input()
c = input()
print(count_char_recursive(s, c))
