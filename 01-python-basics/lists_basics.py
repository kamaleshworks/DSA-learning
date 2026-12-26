num=[23,45,67,89,11]

print(num) #displays the list

print(num[0]) #displays the particular index elt

print(num[1:4]) #displays the set of elts between index values

num.append(77) #adds the no 77 to the end of the list
print(num)

num.remove(11) #removes the number 11 from the list
print(num)

num.insert(0,32) #insert the elt 32 at the index value 0
print(num)

num.pop() #removes the last elt of the list
print(num)

print(len(num)) #returns the no of elts in the list

print(30 in num) #checks whether the particular elt is present in the list

'''Expected Output 
[23, 45, 67, 89, 11]
23
[45, 67, 89]
[23, 45, 67, 89, 11, 77]
[23, 45, 67, 89, 77]
[32, 23, 45, 67, 89, 77]
[32, 23, 45, 67, 89]
5
False '''
