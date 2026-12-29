def frequency (s):
    freq = {}

    for ch in s:
        if ch in freq:
            freq[ch]+=1
        else:
            freq[ch]=1
    return freq

print(frequency("kamalesh"))