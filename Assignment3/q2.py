

#normal way  
'''list1=[1,2,3,4,56,7,8,899,9,9,0]
sum=0
count=0
for i in list1:
    sum=sum+i
    count+=1
   
    
print(sum)
print(f"avg of list is {sum/count}")'''


# using python function 

list1=[1,2,3,4,56,7,8,899,9,9,0]
avg=sum(list1)/len(list1)

print(avg)