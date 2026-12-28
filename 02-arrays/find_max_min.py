def f_mx_mn (arr):
    if not arr:
        return None

    mx = arr[0]
    mn = arr[0]

    for num in arr:
        if num > mx:
            mx=num
        if num < mn:
            mn=num

    return mx,mn

arr = [7,5,4,8]

max,min = f_mx_mn(arr)

print("Max",max)
print("Min",min)