import random
num=[]
for i in range(10):
    a=random.randint(1, 100)
    num.append(a)
    print(num)
h=list(filter(lambda x:x>50, num))
g=list(map(lambda x: x**2, h))
print(h)
print(g)