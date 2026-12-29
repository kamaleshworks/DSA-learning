def m_n (arr):
    n = len(arr) + 1
    exp_sum = n * (n+1) // 2
    act_sum = sum(arr)
    return exp_sum-act_sum

arrr = [1,2,3,5,6]
arrrr = [1,2,3,4,5,6,8,9]

print(m_n(arrr))
print(m_n(arrrr))