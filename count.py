def count(s,l):
    c=0
    for i in s:
        if i==l:
            c=c+1
    return c
        
p=(input("enter the word:"))
j = set(p)
for i in j:
    print(i,count(p,i))