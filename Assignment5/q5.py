try:
    file1=open("data.txt",'r')
    data=file1.read()
except FileNotFoundError:
    print("File not found!")