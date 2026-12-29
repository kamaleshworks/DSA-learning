def rem_dup (arr):
    if not arr:
        return 0

    i = 0
    for j in range(1,len(arr)):
        if arr[j]!=arr[i]:
            i+=1
            arr[i]=arr[j]

    return i+1

arr = [1,2,3,3,4]

new_arr = rem_dup(arr)

print("original array",arr)
print("Array after removing dups",arr[:new_arr])
print("Total no of elts After removing dups",new_arr)