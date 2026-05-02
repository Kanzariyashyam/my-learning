class Person:

    def __init__(self,name,age=17,address="movan"):
        self.name=name
        self.age=age
        self.address=address

    def display(self):
        print(self.name)
        print(self.age)
        print(self.address)



p1=Person("shyam")
p1.display()
