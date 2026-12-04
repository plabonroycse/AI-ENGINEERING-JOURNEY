def function(n):
    visited = []
    for i in n:
        if i not in visited:
            print(i, "-", n.count(i))
            visited.append(i)
function(list(map(int, input('enter numbers: ').split())))