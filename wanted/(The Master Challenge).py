class Laptop:
    def __init__(self, battery):
        self.__battery=battery
    def use_laptop_hours(self, hours):
        self.__battery=self.__battery-(hours*10)
    def charge(self):
        self.__battery=100
        print("the battery status is 100")
    def status(self):
        if self.__battery <= 20:
            print(f"Battery is low your current level is {self.__battery} Please charge")
s=Laptop(100)
s.use_laptop_hours(int(input("please enter how many hours do you want to use your laptop : ")))
s.charge()
s.status()