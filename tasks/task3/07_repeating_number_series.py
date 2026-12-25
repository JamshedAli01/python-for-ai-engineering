# # Find the sum of the series upto n terms.
# # Write a program to calculate the sum of series up to n term.
# # For example, if n =5 the series will become 2 + 22 + 222 + 2222 + 22222 = 24690.
# # Take the user input and then calculate. And the output style should match which is given in the example.

x = int(input("Enter a number: "))
n = 2
sum_result = 0
for i in range(1, x + 1):
    sum_result += n
    n = (n * 10) + 2
print("Sum of the series is:", sum_result)
