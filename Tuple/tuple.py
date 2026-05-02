'''tup=(1,2,3,4,5,5,56)
print(tup)'''


'''
#looping 
list1=[]
n=int(input("Enter the number :"))
for i in range(n):
    val=int(input("Enter the number:"))
    list1.append(val)
    
#print(list1)

tup=tuple(list1)

print(tup)

'''

tup=tuple(map(int,input("Enter the number : ").split()))
print(tup)