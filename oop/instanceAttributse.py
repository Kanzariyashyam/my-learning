class person:
    person_name="Bhavesh"


    def __init__(self,name,age):
        self.name=name
        self.age=age


    def get_data(self):   #instance  method   they call access and  instantce attributse
        print(f"name {self.name} and age {self.age} and another person_name {self.person_name}")



P1=person("JAY",19)
P1.get_data()