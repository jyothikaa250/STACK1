s1=["abcba","malayalam","adda"]
palindrom=[]
for x in s1:
    s2=x[::-1]
    if s2==x:
        palindrom.append(x)

print(max(palindrom))