list1 =[1,2,3,3,3]


seen=set()
duplicat=set()
for i in list1:
    if i in seen:
        duplicat.add(i)
    else:
        seen.add(i)


print(duplicat)