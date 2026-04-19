def max_sum_subarray(arr, k):
    # sum of first window
    window_sum = sum(arr[:k])
    max_sum = window_sum

    for i in range(k, len(arr)):
        window_sum += arr[i] - arr[i - k]
        max_sum = max(window_sum, max_sum)

    return max_sum

arr = [3, 2, 1, 5, 6]
k = 1
print("Maximum sum subarray of size K: ", max_sum_subarray(arr, k))