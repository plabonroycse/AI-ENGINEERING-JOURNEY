import random
list = ["Ankan", "Rahim", "Karim", "Sakib", "Nabil"]
a = ["Gold", "Diamond", "Sword", "Shield", "Potion"]
print("====== Game Start ======")
print("")
print("Player Order : ")
random.shuffle(list)
print(list)
print("")
print("Learder: ")
print(random.choice(list))
print("")
print("Dice Result :")
print(random.randint(1,6))
print("")
print("Reward :")
print(random.choice(a))
print("====== GAME END ======")