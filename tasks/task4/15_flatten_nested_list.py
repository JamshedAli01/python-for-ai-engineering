# Write a list comprehension that can flatten a nested list
# Input
matrix = [
[1,2,3],
[4,5,6],
[7,8,9]
]
list1 = [element[i] for element in matrix for i in range(len(matrix[0]))]
print(list1)
