print('WELCOME TO OUR BANK'.center(50,'-'))
class Bank:
    def __init__(self, pin,balance):
        self.pin=pin
        self.balance=balance
    def deposite(self, amount1):
        self.balance=self.balance+amount1
        print(f'the current balance is {self.balance}')
    def withdraw(self,amount):
        pin1=int(input('enter the pin if you want to withdraw : '))
        if pin1!=self.pin:
            print('the pin is incorrect we are cancilling the withdral')
            return
        if amount<=0:
            print('invalid withdrawal amount')
            return
        if amount> self.balance:
            print('you dont have enough fund')
            return
        self.balance=self.balance-amount
    def info(self):
        pin2=int(input('enter the current pin to see the balance : '))
        if pin2==self.pin:
            print(f'the current balance is {self.balance}')
        else:
            print('the entered pin in not valid')
s=Bank(int(input('enter the pin to secure yoyr bank account : ')), int(input('enter yoyr bank balance : ')))
s.deposite(int(input('enter how much you want to deposite : ')))
s.withdraw(int(input('enter how much you want ot withdraw :')))
s.info()
print('HAVE A NICE DAY SIR'.center(50,'-'))