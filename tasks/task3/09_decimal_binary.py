# # Write a program that will take a decimal number as input and prints out the binary equivalent of the number
n = int(input("Enter the number: "))
binary = ""
if n == 0:
    print("0")
else:
    while n != 0:
        if n % 2 == 0:
            binary += "0 "
        else:
            binary += "1 "
        n = n // 2
    print(binary[len(binary) - 2::-1])
