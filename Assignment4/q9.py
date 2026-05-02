class Herbivore:
    food_type="plants"

    def eat_plants(self):
        print("They eat plants")

    def digest_plant(self):
        print("They digest only plant")

class Carnivore:
    food_type="meat"

    def eat_meat(self):
        print("They eat meat")

    def hunt(self):
        print("They hunt Animle for meat")

class Omnivore:
    food_type="plants+meat"

    def eat_anything(self):
        print("They eat both Plants+meat")

    def adapt_food(self):
        print("They adeptable")


class Bear(Herbivore,Carnivore,Omnivore):
    def __init__(self,name,weight,habit):
        self.name=name
        self.weight=weight
        self.habit=habit


    def show_details(self):
        print("Name of Bear: ",self.name)
        print("Weight of Bear: ",self.weight)
        print("Habit of Bear: ",self.habit)


    def demonstrate_diet(self):
        super().eat_plants()
        super().digest_plant()

        
    


b1=Bear("sundar",45,"run")
b1.show_details()
b1.demonstrate_diet()

b2=Bear("balu",55,"wlak")
b2.show_details()
b2.demonstrate_diet()