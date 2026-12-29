# append() adds one item to the end of a list
L = [1, 2, 3, 4, 5]
L.append(6)
print(L)

# extend() adds every item from another iterable
L = [1, 2, 3, 4, 5]
L.extend([6, 7, 8])
print(L)

L = [1, 2, 3, 4, 5]
L.extend('Hyd')
print(L)

# insert() adds an item at a specific index
L = [1, 2, 3, 4, 5]
L.insert(1, 100)
print(L)