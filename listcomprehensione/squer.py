#normal way to 

'''squer=[]

for i in range(6):
    squer.append(i*i)

print(squer)
'''

#usinge list comprehansions

squer=[i*i for i in range(6)]
print(squer)


#find odd numbers squer 
n=int(input("Enter the number"))
odd=[i*i for i in range(n) if(i%2!=0)]
print(odd)


#find even squer

n=int(input("enter the number:"))

even=[i*i for i in range(n) if(i%2 ==0)]
print(even)