def ts(arr,target):
    for i in range(len(arr)):
        for j in range(i+1,len(arr)):
            if arr[i] + arr[j] == target:
                return True
    return False

arr = [5,6,4,3]
target = 8

print(ts(arr,target))