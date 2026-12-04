class Player:
    def __init__(self, name):
        self.name=name
        self.level=1
    def levelup(self):
        self.level+=1
        print(f"you have level uped your current level is {self.level}")
    def show_info(self):
        print(f"your name is {self.name}")
p1=Player("plabon_CSE")
p1.levelip()
p1.show_info()