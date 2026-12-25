# # Write a Python Program to Find the Sum of the Series till the nth term:
# # 1 + x^2/2 + x^3/3 + ? x^n/n
# # n will be provided by the user

n = int(input("Enter the number of terms: "))
x = int(input("Enter the number: "))
sum_result = 1
for i in range(2, n + 1):
    sum_result += (x ** i) / i
print(sum_result)
