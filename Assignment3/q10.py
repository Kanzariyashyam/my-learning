'''
String1=input("Enter thr number :")
count=0
seenstring=set()
duplicatstring=set()
for i in String1:
    if i in seenstring:
        duplicatstring.add(i)
        count+=1
    else:
        seenstring.add(i)    



duplicatstring1="".join(duplicatstring)
print(duplicatstring1)
print(count)

'''


'''
String1=input("Enter the number :")

unic_ch=set(String1)

print(unic_ch)

'''

String1 = input("Enter the string: ")

unique_chars = set(String1)

print("Unique characters:", "".join(unique_chars))
print("Count:", len(unique_chars))