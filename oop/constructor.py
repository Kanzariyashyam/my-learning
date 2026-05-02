'''class shyam:

    def __init__(self):   # the create constructor
        print("hy shyam")



s1=shyam()'''



class shyam:
    def __init__(self,name,age):   #passing perameter
        self.name=name
        self.age=age



    def display(self):    #method
        print("name",self.name)
        print("age",self.age)


s1=shyam("jay",18)
s1.display()