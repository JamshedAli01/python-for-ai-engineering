# Positive indexes start at 0; negative indexes start from the end.
L = [1, 2, 3, 4, 5, 6]
print(L[0])
print(L[-1])

# Access an item in a nested list
L = [1, 2, 3, 4, [5, 6]]
print(L[4][0])

# Access an item in a 3D nested list
L = [[[1, 2], [3, 4]], [[5, 6], [7, 8]]]
print(L[0][1][0])

# Slicing returns a smaller part of a list
L = [1, 2, 3, 4, 5, 6]
print(L[0:3])
print(L[-3:])
print(L[::-1])