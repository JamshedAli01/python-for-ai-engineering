# A list can be traversed item by item or through its index positions.
L = [1, 2, 3, 4, 5]

# Item-wise traversal
for i in L:
    print(i, end=" ")
print()

# Index-wise traversal
for i in range(0, len(L)):
    print(L[i], end=" ")