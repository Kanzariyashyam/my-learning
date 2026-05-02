class shyam:

    def __init__(self,name,belence):
        self.name=name
        self.__belence=belence

    def get_balance(self):
        return self.__belence
    
ac=shyam("SHYAM",999)
print(ac.name)
print(ac.get_balance())
print(shyam.ac._shyam__belence)
    