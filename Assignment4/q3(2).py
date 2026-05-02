class Student:

    def __init__(self,name,roll_no,marks):
        self.__name=name
        self.__roll_no=roll_no
        self.__marks=marks

    def set_name(self,name):
        if(name !=""):
            self.__name=name
        else:
            print("Plize enter the name")


    def set_rool_no(self,roll_no):
        if(0>roll_no & 100<roll_no):
            self.__roll_no=roll_no
        else:
            print("Enter valid roll_no")


    def set_marks(self,marks):
        if(0>marks):
            self.__marks=marks
        else:
            print("Enter valid marks")

    
    def get_name(self):
        return self.__name
    
    def get_roll_no(self):
        return self.__roll_no
    
    def get_marks(self):
        return self.__marks
    

s1=Student("",78,99)


print(s1.get_name())

print(s1.get_roll_no())
print(s1.get_marks())
print(s1.set_name(""))