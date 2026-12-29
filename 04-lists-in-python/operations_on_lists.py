# Arithmetic operations
L1 = [1, 2, 3, 4]
L2 = [5, 6, 7, 8]

# Concatenate and repeat lists
print(L1 + L2)
print(L1 * 2)

# Membership operations
L1 = [1, 2, 3, 4, 5]
L2 = [1, 2, 3, [4, 5]]
print(5 in L1)
print(5 not in L1)
print(5 in L2)
print([5, 6] in L2)

# Loop through lists
L1 = [1, 2, 3, 4, 5]
L2 = [1, 2, 3, [4, 5]]
for i in L1:
    print(i, end=" ")
print()

for i in L2:
    print(i, end=" ")