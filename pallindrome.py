s1=input("enter the word:")
s1=s1.lower()
s2=s1[::-1].lower()
if s1==s2:
    print("Palindrom")
else:
    print("Not")