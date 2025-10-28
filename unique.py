arr=[1,2,3,4,1,3]
set_arr=set(arr)
for x in set_arr:
    if arr.count(x)==1:
        print(x)