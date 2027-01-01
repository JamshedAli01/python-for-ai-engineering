# # Write a program that will take 2 numbers as input and prints the LCM and HCF of those 2 numbers
import math

# # Take two numbers as input from the user
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

# # Calculate HCF (Greatest Common Divisor) and LCM
hcf = math.gcd(num1, num2)
lcm = math.lcm(num1, num2)

# # Print the results
print(f"HCF of {num1} and {num2} is: {hcf}")
print(f"LCM of {num1} and {num2} is: {lcm}")
