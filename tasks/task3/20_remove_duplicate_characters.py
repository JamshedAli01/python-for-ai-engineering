# Write a program that can remove all the duplicate characters from a string. User will provide the input.
str1 = input("Enter a string: ")
str3 = ""
for i in str1:
    if i not in str3:
        str3 += i
print(str3)
