def MinAndMaxInArray(arr):
    if not arr:
        return None, None

    min = max = arr[0]

    for num in arr[1:]:
        if num < min:
            min = num
        elif num > max:
            max = num

    return min, max

arr = [1, 3, 2, 4, 7]
min, max = MinAndMaxInArray(arr)
print("Minimum element: ", min)
print("Maximum element: ", max)

'''
- Time Complexity: O(n)
- Space Complexity: O(1)

- Empty array → return (None, None) or raise an exception.
- Array with one element → min and max are the same.
- Large arrays → efficiency matters, so single traversal is preferred.
'''