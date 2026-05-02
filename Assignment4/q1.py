class BankAccount:


    
    def __init__(self,acount_number,owener_name,balance):
                self.acount_number=acount_number
                self.owener_name=owener_name
                self.balance=balance
    

    def deposit(self,amount):
            self.balance+=amount
            print("Deposite success fully")
            print(self.balance)
           
    def withdraw(self,withdraw_amount):
            self.balance-=withdraw_amount
            print("withdraw success fully")
            print(self.balance)
            
    def chak_balance(self):
            print("Your balance is : ",self.balance)
            
    




d1=BankAccount(786,"shyam",999)
d1.deposit(500)
d1.withdraw(500)
d1.chak_balance()