class Product:

    count=0
    def __init__(self,name,price):
        self.name=name
        self.price=price

        Product.count+=1 
    def get_info(self): #instance method
        print(f"product name {self.name} and price will be {self.price}")


    @classmethod
    def get_count(self):
        print(f"Youre totle product is {Product.count}")

    @staticmethod
    def get_Discount(price,Discount):
        print(f"Youer Discount is {price - (price*Discount/100)}")


p1=Product("phone",10_000)
p2=Product("Lepi",45000)
p3=Product("Book",40)

p1.get_info()
p2.get_info()
p3.get_info()


p1.get_count()
p1.get_Discount(10000,10)