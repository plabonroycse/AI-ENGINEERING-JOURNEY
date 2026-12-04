numbers= list(map(int, input("plese enter the numbers to make a list of a square : ").split()))
a=[int(i*1.1) if i<20000 else int(i*1.05) for i in numbers]
print(a)
print(numbers)