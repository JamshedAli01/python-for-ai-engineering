# # The natural logarithm can be approximated
# # If x is input through the keyboard, write a program to calculate the sum of the first seven terms of this series.

x = int(input("Enter a number: "))
sum_result = 0
for i in range(1, 8):
    sum_result += (1 / i) * ((x - 1) / x) ** i
print(sum_result)
