# # Given string contains a combination of the lower and upper case letters.
# # Write a program to arrange the characters of a string so that all lowercase letters should come first.
str1 = input("Enter the string: ")
str2 = ""
str3 = ""
for i in str1:
    if i.islower():
        str2 += i
    else:
        str3 += i
print(str2, str3, sep="")
