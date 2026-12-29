# List comprehension creates a list in one expression:
# [expression for item in iterable if condition]

# Add the numbers 1 through 10 to a list
L = [i for i in range(1, 11)]
print(L)

# Multiply every element of a vector by a scalar
v = [2, 3, 4]
s = -3
x = [s * i for i in v]
print(x)

# Add squares to a list
L = [1, 2, 3, 4, 5]
S = [i ** 2 for i in L]
print(S)

# Find numbers divisible by 5 from 1 through 50
L1 = [i for i in range(1, 51) if i % 5 == 0]
print(L1)

# Find languages that start with "p"
languages = ["java", "python", "php", "c", "javascript"]
p = [i for i in languages if i.startswith("p")]
print(p)

# Use multiple conditions with list comprehension
basket = ["apple", "guava", "cherry", "banana"]
my_fruits = ["apple", "kiwi", "grapes", "banana"]
fruits = [fruit for fruit in my_fruits if fruit in basket if fruit.startswith("a")]
print(fruits)

# Create a 3 x 3 matrix using nested list comprehension
L = [[i * j for i in range(1, 4)] for j in range(1, 4)]
print(L)

# Cartesian product of two lists
L1 = [1, 2, 3, 4]
L2 = [5, 6, 7, 8]

L3 = [i * j for i in L1 for j in L2]
print(L3)