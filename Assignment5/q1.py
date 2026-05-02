file1=open("names.txt",'w')
file1.write("shyam")
file1.write("komal")
file1.write("shyam")
file1.write("komal")
file1.write("shyam")


file1=open("names.txt",'r')
data=file1.read()
print(data)