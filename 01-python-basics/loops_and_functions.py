for i in range(1,7,2):
    print(i)

num = 0
while num < 3 :
    print("Count",num)
    num +=1 

def add (a,b):
    return a+b 

print(add(3,4))

def find_max(arr):
    if not arr:
        return None

    max_value = arr[0]

    for num in arr:
        if num > max_value:
            max_value = num

    return max_value

print(find_max([7,4,6,8,9,1]))