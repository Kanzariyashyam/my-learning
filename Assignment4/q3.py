class Student:
    

    


    def __init__(self,name,roll_no,marks):
        self.__name=name
        self.__roll_no=roll_no
        self.__marks=marks

    
    def set_name(self,name):
        if(name==""):
            self.__name=name
        else:
            print("Enter the name")


    def set_roll(self,roll_no):
        if(roll_no>1 & roll_no<100):
            self.__roll_no=roll_no
    def set_marks(self,marks):
        if(marks<0):
            self.__marks=marks
    def get_name(self):
        return self.__name
    def get_roll(self):
        return self.__roll_no
    def get_marks(self):
        return self.__marks
    





s1=Student("shyam",18,919)

print(s1.get_marks())
print(s1.get_name())
print(s1.get_roll())