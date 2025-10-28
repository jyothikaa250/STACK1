arr1=[1,2,3,4,5]
start=0
end=len(arr1)-1
for x in range(len(arr1)):
    arr1[start],arr1[end]=arr1[end],arr1[start]
    start+=1
    end-=1
print(arr1)