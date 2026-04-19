def reverseString(s):
    result = ""

    for char in s:
        result = char + result
    return result

s = "Hello World"
print("Reversed String: ", reverseString(s))