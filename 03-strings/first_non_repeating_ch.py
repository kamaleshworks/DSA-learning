def fnr_ch (s):
    freq={}
    for ch in s:
        if ch in freq:
            freq[ch]+=1
        else:
            freq[ch]=1
    for ch in s:
        if freq[ch] == 1:
            return ch
    return None

print(fnr_ch("Dhoni"))
print(fnr_ch("Swiss"))