file1=open("log.txt",'a')
file1.write("Program run successfully")


file1=open("log.txt",'r')
data=file1.read()
print(data)