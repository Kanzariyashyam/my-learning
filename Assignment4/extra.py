'''

#Abstract class example    #prent class me method bana te he but impliment nahi karte  shidha pass kardete he

from abc import ABC,abstractmethod

class Car(ABC):


    @abstractmethod
    def show_details(self):
        pass


class bmw(Car):

    def __init__(self,price,color):
        self.price=price
        self.color=color

    def show_details(self):
        
        print("Price",self.price)
        print("Brand",self.color)


b1=bmw(7,"blue")
b1.show_details()

'''



# polymorphism



'''
class Animal:
    def sound(self):
        print("Animal mack sound")

class Dog(Animal):
    def sound(self):
        print("dog mack sound")

class Lione(Animal):
    def sound(self):
        print("lione mack sound")



l1=Lione()
l1.sound()

d1=Dog()
d1.sound()


'''
#polymorphism example   same method but different bihevior

'''


class Operation:
    
    def __init__(self,value1,value2):
        self.value1=value1
        self.value2=value2   


class Adition(Operation):
    def sum_value(self):
        return self.value1+self.value2
    
class concatination(Operation):
    def sum_value(self):
        return self.value1+self.value2
    

a1=Adition(5,7)
print(a1.sum_value())

c1=concatination("shyam","kanzariya")
print(c1.sum_value())



'''

class Student:
    def __init__(self,id,roll,name,):
        self.__id=id
        self.__roll=roll
        self.__name=name

    def display(self):
        print(self.__id)
        print(self.__roll)
        print(self.__name)

s1=Student(7,47,"shyam")
s1.display()
print(s1._Student__id)