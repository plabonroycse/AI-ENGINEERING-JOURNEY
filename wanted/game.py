import random
computer=random.randint(1, 50)
count=0
print("You are most welcome to the game ".ljust(40, "*"))

while True :
    you=int(input("please enter a number : "))
    if you>computer:
        print("plaese take a lower number")
    elif you<computer:
        print("plaese take a lager number")
    else:
        print(f"you gause is right the number is {you}")
        break
    count+=1
print(f"the number of gauses are {count} ")



import random
computer=random.randint(1, 20)
count=5
print("you will get only 5 chances")
while count>0:
    print(f"the counts felt {count}")
    you=int(input("please enter a number : "))
   
    if you==computer:
        print("your guess is right")
        break
    if you>computer:
        print("try a lower number")
    else:
        print("try a higher number")
    count-=1
if count==0:
    print(f"the game is over you have got {count} chances the correct answer is {computer} ")