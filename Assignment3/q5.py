Student={"ram":50,
         "shyam":99,
         "jay":74,
         "jaypal":87
}


print(Student,"\n")


print("choish A:Addastudent")
print("choish B:Updatemarks")
print("choish C:Searchforastudent")
print("choish D:Displayallstudentsandmarks")

choish=input("Enter up to choish A to D:")


#Addastudent

if(choish=="A"):
    name=input("Student name : ")
    marks=int(input("Student marks :"))
    Student[name]=marks
    print(Student)
elif(choish=="B"):                  #Updatemarks
    name=input("Student name : ")
    marks=int(input("Student marks :"))
    Student.update({name:marks,})
    print(Student)
elif(choish=="C"):               #Searchforastudent
    Student_name=input("Enter the Student name :")
    if Student_name in Student:
        print("found")
    else:
        print("not found")
elif(choish=="D"):        #Displayallstudentsandmarks
    for i in Student.values():
        print(i,end=" ")
else:
    print("Enter valid choish")










