class Password:
    def __init__(self, username, password):
        self.username=username
        self.__password=password
    def hello(self, p):
        if p==self.__password:
            print("the password has matched so you have to change the password ")
        else:
            print("the password is wrong ")
    def password_change(self,oldpass, changepass):
        if oldpass==self.__password:
            self.__password=changepass
            print("we have change the password")
        else:
            print("the password is wrong")
a=Password(input("please enter your user name : "), int(input("enter your password :")))
a.hello(int(input("enter the current password : ")))
a.password_change(int(input("inter the current password : ")), int(input("enter the new password : ")))