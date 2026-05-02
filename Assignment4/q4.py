class Shape:
    def area(self):
        print("my name area\n")

class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius

    def area(self):
        return print(f"Circle area is ={3.14 *self.radius*self.radius}\n")


class Rectangle(Shape):
    def __init__(self,length,width):
        self.length=length
        self.width=width
    def area(self):
        return print(f"Ractangle area is ={self.length*self.width}\n")
    
class Triangle(Shape):
    def __init__(self,base,hight):
        self.base=base
        self.hight=hight
    def area(self):
        return print(f"Triangle area is a ={0.5 * self.base*self.hight}\n")




S1=Shape()
S1.area()

s1=Circle(8)
s1.area()


r1=Rectangle(7,9)
r1.area()

t1=Triangle(5,7)
t1.area()
