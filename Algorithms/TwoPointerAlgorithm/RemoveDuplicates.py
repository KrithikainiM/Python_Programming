def removeDuplicates(arr):
    if len(arr) == 0:
        return 0

    i = 0 # slow pointer

    for j in range(1, len(arr)):
        if arr[i] != arr[j]:
            i += 1
            arr[i] = arr[j]

    return arr[:i+1]

arr = [1, 1, 2, 3, 3, 4, 4, 5]
print("Array after removing duplicates: ", removeDuplicates(arr))
