def findMissingNumber(arr):
    n = len(arr) + 1

    total = n * (n + 1) // 2
    num =  total - sum(arr)

    return num

arr = [4, 3, 5, 2, 6]
missing_num = findMissingNumber(arr)
print("Missing number:", missing_num)