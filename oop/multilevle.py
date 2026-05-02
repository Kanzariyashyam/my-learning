class light():
    color1 = "red"
    color2 = "Yellow"
    color3 = "Blue"
    color4 = "Green"


class led(light):
    def __init__(self, name, price):
        self.name = name
        self.price = price


class skv(led):
    def __init__(self, s1, price):
        self.s1 = s1
        super().__init__(s1, price)   # name = s1


l1 = skv("red", 300)

print(l1.name, l1.color1, l1.color2, l1.color3, l1.price, l1.s1)