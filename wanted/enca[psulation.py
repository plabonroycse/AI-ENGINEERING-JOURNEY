class Bank:
    def __init__(self, balance):
        self.__balance=balance
    def deposit(self, amount):
        self.__balance = self.__balance+amount
    def show_balance(self):
        print(f"the total balance of your account is {self.__balance}")
s=Bank(int(input("please enter the amount of your bank account : ")))
s.deposit(int(input("please enter the amount you want to deposite : ")))
s.show_balance()