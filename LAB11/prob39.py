def count_char_recursive(s, c):
    if s == "":
        return 0
    if s[0] == c:
        return 1 + count_char_recursive(s[1:], c)
    return count_char_recursive(s[1:], c)


s = input()
c = input()
print(count_char_recursive(s, c))
