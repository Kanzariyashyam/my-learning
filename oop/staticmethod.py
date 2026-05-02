class bhavesh:

    @staticmethod
    def clc_discount(price,discount):
        final_price=price-(discount*price/100)

        print(final_price)


b1=bhavesh()
b1.clc_discount(1233,3)