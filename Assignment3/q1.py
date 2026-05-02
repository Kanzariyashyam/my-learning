String1="madam"




l1=list(String1)
l1.reverse()

l2="".join(l1)
print(l2)

if(String1==l2):
    print("Yes")
else:
    print("No")