price=list(map(int,input("please enter the price of your items : ").split()))
after_discount=list(map(lambda x: x*.9,price))
print(f"After the discount the price list is : {after_discount}")
