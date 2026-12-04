n = input('enter a number: ')

h = list(map(int, n))

for i in set(h):
    print(f'{i} occurs {h.count(i)} times')