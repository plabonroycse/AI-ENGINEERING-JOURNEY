def function(n, tar):
    for i in n:
        for j in n:
            if i+j == tar:
                print(f"{i} + {j} = {tar}")
function(list(map(int,input('enter the numbers to make a list : ').split())),int(input('enter the target number :')))