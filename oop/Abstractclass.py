from abc import ABC, abstractmethod

class Animal(ABC):            #  use ABC key word to create Abstract class
    def mack_sound(self):
        pass

class lion(Animal):
    def mack_sound(self):
        print("Rioo")

class cow(Animal):
    def mack_sound(self):
        print("bhaaa")



Lion=lion()
Lion.mack_sound()

Cow=cow()
Cow.mack_sound()

