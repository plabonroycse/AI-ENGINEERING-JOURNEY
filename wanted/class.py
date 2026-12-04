class Laptop:
    def __init__(self, brand, processor,ram):
        self.brand=brand
        self.processor=processor
        self.ram=ram
    def show_spece(self):
        print(f"the brand of the laptop is {self.brand} and the processor is {self.processor} and the amount of the ram is {self.ram}")
    def power_on(self):
        print(f"{self.brand} is powered on welcome plabon roy")
        if self.ram>8:
            print("your laptop is fast")
        else:
            print("your laptop is slow")
l1= Laptop(input("name of the laptop : "), input("name of the processor :"), int(input("amount of the ram : ")))
l2 = Laptop("HP", "Intel i3", 4)

print("\n--- দ্বিতীয় ল্যাপটপের তথ্য ---")
l2.show_spece()
l2.power_on()
l1.show_spece()
l1.power_on()