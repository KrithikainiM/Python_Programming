def smallest_subarray(arr, K):
    left = 0
    window_sum = 0
    min_length = float('inf')

    for right in range(len(arr)):
        window_sum += arr[right]

        while window_sum >= K:
            min_length = min(min_length, right - left + 1)
            window_sum -= arr[left]
            left += 1

    if min_length == float('inf'):
        return 0

    return min_length


# Example usage
arr = [2, 1, 5, 2, 3, 2]
K = 7

print("Smallest subarray length:", smallest_subarray(arr, K))