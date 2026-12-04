class Laptop:
    def __init__(self, name, ram, processor):
        self.name=name
        self.ram=ram
        self.processor=processor
    def lap(self):
        print(f"The name of my laotop is {self.name} the amount of the ram is {self.ram} the procssor is {self.processor}")
class gaming_laptop(Laptop):
        def __init__(self,name, ram, processor,gpu):
            super().__init__(name, ram, processor)
            self.gpu=gpu
        def info(self):
             print(f"the name of my laptop is {self.name} the amount of my ram is {self.ram} the gpu is {self.gpu}")
s=gaming_laptop(input("Name of the laptop : "), input("Amount of the ram : "), input("the name of the processor : "), input("the gpu : "))
s.info()