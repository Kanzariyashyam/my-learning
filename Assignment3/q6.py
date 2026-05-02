words =["apple","banana","kiwi","cherry","mango"]

dictionary={}
for i in words:
    word="".join(i)
    length=(len(word))
    dictionary[word]=length


print(dictionary)