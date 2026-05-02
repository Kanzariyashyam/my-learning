from abc import ABC,abstractmethod

class Vehicle(ABC):
    def __init__(self,brand,model):
        self.__brand=brand
        self.__model=model

    def get_brand(self):
        return self.__brand
        
    def get_model(self):
        return self.__model

class Car(Vehicle):
    def __init__(self,brand,model,seats):
        self.seats=seats
        super().__init__(brand,model)

    def display(self):
        print("Car Brand is :",self.get_brand())
        print("Car model is :",self.get_model())
        print("Car Seats",self.seats)




class Bike(Vehicle):
    def __init__(self,brand,model,engine_cc):
        super().__init__(brand,model)
        self.engine_cc=engine_cc


    def display(self):

        print("Bike Brand is : ",self.get_brand())
        print("Bike Model is : ",self.get_model())
        print("Bike Engine_cc is :",self.engine_cc)







c1=Car("bmw","m5",5)
c1.display()

b1=Bike("Honda","suv",125)
b1.display()