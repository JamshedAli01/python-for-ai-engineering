# # Check whether the string is Symmetrical.
# # Statement: Given a string. The task is to check if the string is symmetrical or not.
# # A string is said to be symmetrical if both the halves of the string are the same.
str1 = input("Enter a string: ")
if len(str1) % 2 != 0:
    print("The given string is not symmetrical.")
else:
    str2 = ""
    str3 = ""
    for i in range(0, len(str1)):
        if i < len(str1) / 2:
            str2 += str1[i]
        else:
            str3 += str1[i]
    if str2 == str3:
        print("The string is symmetrical.")
    else:
        print("The string is not symmetrical")
