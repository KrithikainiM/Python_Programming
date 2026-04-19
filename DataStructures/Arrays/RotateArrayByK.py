def reverse(arr, start, end):
    while start < end:
        arr[start], arr[end] = arr[end], arr[start]
        start += 1
        end -= 1

def RightRotateArrayByK(arr, k):
    n = len(arr)
    k = k % n

    # Reverse entire array
    reverse(arr, 0, n - 1)

    # Reverse first k elements
    reverse(arr, 0, k - 1)

    # Reverse remaining elements
    reverse(arr, k, n - 1)

    return arr


def LeftRotateArrayByK(arr, k):
    n = len(arr)
    k = k % n

    # Step 1: Reverse first k elements
    reverse(arr, 0, k - 1)

    # Step 2: Reverse remaining n-k elements
    reverse(arr, k, n - 1)

    # Step 3: Reverse entire array
    reverse(arr, 0, n - 1)

    return arr


arr1 = [2, 3, 4, 5, 6, 7, 8]
arr2 = [2, 3, 4, 5, 6, 7, 8]
print("Right Array rotated by k: ", RightRotateArrayByK(arr1, 4))
print("Left Array rotated by k: ", LeftRotateArrayByK(arr2, 4))