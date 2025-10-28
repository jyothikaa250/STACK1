str1 = input("enter the word1")
str2 = input( "enter the word2")
str3 = ""

for i in str2:
    if i.isalpha():
        str3 = str3 + i

if str1 == str3:
    print("Correct")
else:
    print("Not")
