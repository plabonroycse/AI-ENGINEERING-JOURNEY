class Bank:
    def __init__(self, name, pin,balance=1000000):
        print('Bank'.center(50, '-'))
        self.name=name
        self.pin=pin
        self.balance=balance
        self.history=[]
        print('BALANCE'.center(50,'-'))
    def check_balance(self, pin1):
        if pin1==self.pin:
            print(f'{self.name} your current balance is {self.balance}')
            self.history.append(f'balance checked {self.balance}')
        else:
            print('your pin is not currect')
        print('DEPOSITE'.center(50,'-'))   
    def deposit(self, amount):
            self.balance+=amount
            print(f'the current balance is {self.balance}')
            self.history.append(f'deposited {amount}')
            print('WITHDRAWAL'.center(50,'-'))
    def withdraw(self,amount,pin3):
        if pin3==self.pin:
            if amount>self.balance:
                print('insufficient fund')
            else:
                self.balance-=amount
                print('the withdrawal is successful')
                print(f"the current balance is {self.balance}")
                self.history.append(f'withdrawed {amount}')
        else:
            print('the pin is invalid we are cancling the withdrawal')
        print('CHANGE PIN'.center(50,'-'))
    def change_pin(self, pin4, pin5):
        if pin4!=self.pin:
            print("the pin is invalid")
        else:
            print('we are gonna change the pin')
            self.pin=pin5
            self.history.append('pin changed')
    def show_history(self):
        for i in self.history:
            print(i)
s=Bank(input('enter your name : '), int(input('enter your pin to protect your account : ')))
while True:
    print('MENU'.center(50, '-'))
    print('menu')
    print('1 for the balance')
    print('2 for the deposite')
    print('3 for the withesraw')
    print('4 for the change the pin')
    print('5 for the exit')
    print('6 for the transection history')
    a=int(input('please enter your choice : '))
    if a==1:
        s.check_balance(int(input('enter the pin to check the balance : ')))
    elif a==2:
        s.deposit(int(input('how much you want to deposite : ')))
    elif a==3:
        s.withdraw(int(input('enter how much you want to withdraw : ')), int(input('enter the pin : ')))
    elif a==4:
        s.change_pin(int(input('enter the current pin to change the pin : ')), int(input('enter the new pin to change the pin : ')))
    elif a==6:
        s.show_history()
    elif a==5:
        print('thanks'.center(50, '-'))
        break
   
