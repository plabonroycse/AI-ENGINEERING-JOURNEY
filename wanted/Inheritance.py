class delivery:
    def __init__(self, customer_name,distance):
        self.customer_name=customer_name
        self.distance=distance
    def calculate_cost(self):
        c=self.distance*60
        print(f"the total cost is {c} ")
    def show_details(self):
        print(f"the name of the customer is {self.customer_name} and the total cost is {self.distance*60}")
class ExpressDelivery(delivery):
    def calculate_cost(self):
        d=(self.distance*100)+250
        print("--- Express Service ---")
        print(f"the total cost of the product is about {d}")
o=ExpressDelivery(input("enter the name of the customer : "), int(input("please enter the amount of the distance : ")))
o.calculate_cost()
o.show_details()