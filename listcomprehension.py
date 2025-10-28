s1 = "abcd123!@#"
s2 = []

for x in s1:
    if x.isalpha():   # checks if character is a letter (A-Z or a-z)
        s2.append(x)

print(s2)
