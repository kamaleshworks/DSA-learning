def pali (s):
    s=s.lower()
    left = 0
    right = len(s) - 1

    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True

print(pali("Madam"))
print(pali("Kamalesh"))
print(pali("Racecar"))