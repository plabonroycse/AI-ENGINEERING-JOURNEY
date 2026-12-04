num=list(map(int, input("enter the numbers to make a list : ").split()))
hello= list(map(lambda x:  x**2, num))
print(f"the original numbers list is {num}")
print(f"the hello list is {hello}")