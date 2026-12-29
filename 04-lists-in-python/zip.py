# zip() combines elements from two iterables by index
L1 = [1, 2, 3, 4]
L2 = [-1, -2, -3, -4]
list(zip(L1, L2))

L3 = [i + j for i, j in zip(L1, L2)]
print(L3)