class delivery:
    def __init__(self, customer_name,distance):
        self.customer_name=customer_name
        self.distance=distance
    def calculate_cost(self):
        c=self.distance*60
        print(f"the total cost is {c} ")
    def show_details(self):
        print(f"the name of the customer is {self.customer_name} and the total cost is {self.distance*60}")
o=delivery(input("enter the name of the customer : "), int(input("please enter the amount of the distance : ")))
o.calculate_cost()
o.show_details()