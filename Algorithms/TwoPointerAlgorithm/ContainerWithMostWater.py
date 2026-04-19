def containerWithMostWater(arr):
    left = 0
    right = len(arr) - 1
    max_area = 0

    while left < right:
        width = right - left
        area = width * min(arr[left], arr[right])

        max_area = max(max_area, area)

        if arr[left] < arr[right]:
            left += 1
        else:
            right -= 1
    return max_area

arr = [1,8,6,2,5,4,8,3,7]
print("Maximum water:", containerWithMostWater(arr))