tup=(1,2,3,4,5,5,6,6,77,7,8,9)
list1=list(tup)



listeven=[]
listodd=[]






for i in list1:
    if(i%2==0):
        listeven.append(i)
    else:
        listodd.append(i)


tupodd=tuple(listeven)
tupeven=tuple(listodd)


print(tupodd)
print(tupeven)
print(listeven)
print(listodd)

