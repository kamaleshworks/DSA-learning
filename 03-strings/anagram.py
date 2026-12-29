def is_anag (s1,s2):
    if len(s1) != len(s2):
        return False
    return sorted(s1) == sorted(s2)

print(is_anag("king","queen"))
print(is_anag("listen","silent"))