import sys

sys.setrecursionlimit(5000)


def count_char_recursive(s, c, i=0):
    # base case: reached the end of the string
    if i >= len(s):
        return 0

    # count 1 if the current character matches, otherwise 0
    if s[i] == c:
        match = 1
    else:
        match = 0

    # add it to the count for the remaining characters
    return match + count_char_recursive(s, c, i + 1)


# read the lines, removing only the line ending (keep spaces)
lines = sys.stdin.read().split("\n")
s = lines[0].rstrip("\r")
c = lines[1].rstrip("\r") if len(lines) > 1 else ""

# if the target line looks empty, the character was a space
if c == "":
    c = " "
# if extra characters were given, use the first one
c = c[0]

print(count_char_recursive(s, c))
