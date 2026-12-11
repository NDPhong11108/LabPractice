def count_char_recursive(s, c):
    # base case: empty string
    if s == "":
        return 0

    # base case: one character
    if len(s) == 1:
        if s == c:
            return 1
        return 0

    # split the string in half (keeps recursion shallow for long strings)
    middle = len(s) // 2
    left = s[:middle]
    right = s[middle:]

    # add the counts of both halves
    return count_char_recursive(left, c) + count_char_recursive(right, c)


s = input()

# read the target; if the line is missing or empty, it was a space
try:
    c = input()
except EOFError:
    c = ""
if c == "":
    c = " "

print(count_char_recursive(s, c[0]))
