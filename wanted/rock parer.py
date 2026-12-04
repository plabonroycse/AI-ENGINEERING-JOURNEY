import random
computer=random.choice([1, -1, 0])
print("Welcome to the new game".center(40,"-"))
you=input("Please enter a symble rock=r paper=p siger=s  : ").lower()
ydic={
      "r":1,
      "p":-1,
      "s":0
}
cdic={
    1:"rock",
    -1:"paper",
    0:"siger"
}
h=ydic[you]
i=cdic[computer]
while True:
    print(f"YOUR choice was {cdic[h]} and the computer's choice was {i}")
    if computer==h:   
        print("the game is draw")
    elif computer==1 and h ==-1:  
        print("you win the game")
    elif computer==1 and h ==0:   
        print("you loss the game")
    elif computer==-1 and h ==1:  
        print("you loss the game")
    elif computer==-1 and h ==0:  
        print("you win the game")
    elif computer==0 and h ==-1:  
        print("you loss the game")
    elif computer==0 and h ==1:
        print("you win the game")
    break
print("you have won the game and you have tried well see you next time")
