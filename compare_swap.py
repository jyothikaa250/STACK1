arr1=[1,3,2,6,5,4]
length=len(arr1)
for x in range(length):
    for y in range(x):
        if arr1[x] < arr1[y]:
            temp=arr1[x]
            arr1[x]=arr1[y]
            arr1[y]=temp

print(arr1)