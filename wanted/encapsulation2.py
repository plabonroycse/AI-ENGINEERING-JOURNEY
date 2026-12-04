class Smartphone:
    def __init__(self, password):
        self.__password=password
    def unlock_pin(self, pin):
        if self.__password==pin:
            print("the phone is unlocked")
        else:
            print("the password was wrong")
l=Smartphone(int(input("please enter the password : ")))
l.unlock_pin(int(input("please enter your pin : ")))