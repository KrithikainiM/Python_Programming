def reverse_string(s):
    stack = []

    for char in s:
        stack.append(char)

    reversed = ""

    while stack:
        reversed += stack.pop()

    return reversed

s = "hello"
print("Original String:", s)
print("Reversed String:", reverse_string(s))