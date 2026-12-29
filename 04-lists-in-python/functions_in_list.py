# Built-in functions for lists
L = [2, 1, 5, 3, 0]
print(len(L))
print(min(L))
print(max(L))
print(sorted(L))
print(sorted(L, reverse=True))

# count() returns the number of occurrences of an element
L = [1, 2, 3, 4, 5, 6, 1, 1]
print(L.count(1))

# index() returns the index of the first matching element
L = [1, 2, 3, 4, 5]
print(L.index(2))

# reverse() permanently reverses the list
L = [1, 2, 3, 4, 5]
L.reverse()
print(L)

# sorted() returns a sorted copy, while sort() modifies the list in place
L = [1, 2, 6, 2, 0, 3]
print(sorted(L))
L.sort()
print(L)

# copy() creates a shallow copy with a different address
L = [1, 2, 3, 4, 5]
print(L)
print(id(L))
L1 = L.copy()
print(L1)
print(id(L1))