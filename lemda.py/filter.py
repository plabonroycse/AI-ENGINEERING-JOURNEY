friends = ["Plabon", "Sajib", "Tanvir", "Joy", "Anik"]

# নামের মধ্যে 'a' আছে কি না চেক করো
friends_with_a = list(filter(lambda name : 'a' in name.lower(), friends))

print(friends_with_a)