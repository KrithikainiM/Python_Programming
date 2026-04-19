def printSubsets(arr, index = 0, current = []):
    if index == len(arr):
        print(current)
        return

    printSubsets(arr, index + 1, current)

    printSubsets(arr, index + 1, current + [arr[index]])

arr = [1, 2, 3]
printSubsets(arr)