import sys

# allow recursion for strings up to 1000 characters
sys.setrecursionlimit(5000)


def count_char_recursive(s, c, i):
    # base case: passed the last character
    if i == len(s):
        return 0

    # 1 if the current character matches, otherwise 0
    if s[i] == c:
        match = 1
    else:
        match = 0

    # add the count for the remaining characters
    return match + count_char_recursive(s, c, i + 1)


# read both lines, remove only the line ending (keep spaces)
lines = sys.stdin.read().split("\n")
s = lines[0].rstrip("\r")
c = lines[1].rstrip("\r") if len(lines) > 1 else ""

# an empty target line means the character was a space
if c == "":
    c = " "

print(count_char_recursive(s, c[0], 0))
