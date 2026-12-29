# Editing with indexing
L = [1, 2, 3, 4, 5]
L[-1] = 500
print(L)

# Editing with slicing
L[1:4] = [200, 300, 400]
print(L)

# Deleting with del
L = [1, 2, 3, 4]
print(L)
del L[3]
print(L)

# remove() deletes the first matching value
L = [1, 2, 3, 4, 5]
L.remove(5)
print(L)

# pop() deletes an item by index and defaults to the final item
L = [1, 2, 3, 4, 5]
L.pop(0)
print(L)
L.pop()
print(L)

# clear() removes all items from a list
L = [1, 2, 3, 4, 5]
L.clear()
print(L)