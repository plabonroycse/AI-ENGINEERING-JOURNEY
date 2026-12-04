def anime_rating(name):
    dic={
        "naruto":8.5,
        "one piece": 9
    }
    if name in dic:
        return dic[name]
    else:
        return "the anime is not found"
name=input("please enter the name of your anime : ").lower()
h=anime_rating()

print(h)

   
