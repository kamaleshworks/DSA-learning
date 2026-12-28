def rev_arr (arr):
    left = 0
    right = len(arr)-1

    while left < right:
        arr[left] , arr[right] = arr[right] , arr[left]
        left += 1
        right -= 1

    return arr

arr = [3,5,7,9]

print("Original",arr)
print("Reversed",rev_arr(arr))