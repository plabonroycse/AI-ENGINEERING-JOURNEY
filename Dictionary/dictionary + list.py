details={
    'movie':input("Enter the name of the movie : "),
    'rating':list(map(int,input("enter the numbers to make a list : ").split()))
}
for i in details['rating']:    # to access the list
    print(i)
average=sum(details['rating'])/len(details['rating'])
print(f'the average of the rating is {average:.3f}')     # to take only 3 points