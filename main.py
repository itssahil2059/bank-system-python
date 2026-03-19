class Person:
    def __init__(self, name):
        self.name = name
    def greet(self):
        print(f"Hello, my name is {self.name}")

class BankAccount(Person):
    def __init__(self, name, balance):
        super().__init__(name)
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount
        print(f"Deposited: {amount}")

    def Withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f"withdrew: {amount}")
        else:
            print("Insufficient funds")

    def show_balance(self):
        print(f"Current balance: {self.__balance}")

class SavingsAccount(BankAccount):
    def Withdraw(self, amount):
        if amount > 1000:
            print("Withdrawal limit Exceeded !! Cannot Withdraw more than 1000")
        else:
            super().Withdraw(amount)


acc1 = SavingsAccount("Sahil", 5000)

acc1.greet()
acc1.deposit(2000)
acc1.Withdraw(1500)
acc1.Withdraw(800)
acc1.show_balance()

            

        
            



    
