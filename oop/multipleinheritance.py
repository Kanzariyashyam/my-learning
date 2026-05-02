class Grandfadhar:
    def __init__(self,rupiya,property):
        self.rupiya=rupiya
        self.property=property

class fadhar:
    def __init__(self,rupiya,property):
        super().__init__(rupiya,property)
        

class sun(Grandfadhar,fadhar):
    def __init__(slef,name,age,rupiya,property):
        slef.name=name
        slef.age=age
        super().__init__(rupiya,property)



S1=sun("ram", 19, 10000, "100 vigha")
print(S1.name,S1.age,S1.property,S1.rupiya)