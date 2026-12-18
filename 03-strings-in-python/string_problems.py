# Find string length without using len()
# s = "I am the rightful heir to the throne"
# counter = 0
# for i in s:
#     counter += 1
# print("The length of s:", counter)


# Extract a username from an email address
# email = "ali123@gmail.com"
# s = ""
# for i in email:
#     if i == "@":
#         break;
#     s = s + i
# print(s)

# Alternative implementation using index()
# email = "ali123@gmail.com"
# pos = email.index('@')
# print(email[0:pos])

# Count the frequency of a character
# s = input("Enter the string: ")
# l = input("What to search for: ")
# counter = 0
# for i in s:
#     if i == l:
#         counter += 1
# print(counter)

# Remove a particular character
# s = input("Enter the string: ")
# l = input("What to remove: ")
# result = ""
# for i in s:
#     if i == l:
#         continue
#     result += i
# print(result)

# Check whether a string is a palindrome
# s = input("Enter the string: ")
# l = len(s) - 1
# for i in range(0, len(s)//2):
#     if s[i] == s[l - i]:
#         continue
#     if s[i] != s[l - i]:
#         print("Not a palindrome")
#         break
# else:
#     print("A palindrome")

# Count words without using split()
# s = input("Enter the string: ")
# temp = ""
# L = []
# for i in s:
#     if i != " ":
#         temp += i
#     else:
#         L.append(temp)
#         temp = ""
# L.append(temp)
# print(L)  # The list of words
# print(len(L))  # The number of words

# Convert text to title case without using title()
# s = input("Enter the string: ")
# L = []
# for i in s.split():
#     L.append(i[0].upper() + i [1:].lower())
# print(" ".join(L))

# Convert an integer to a string without using str()
a = int(input("Enter the number: "))
digits = "0123456789"
result = ""
while a != 0:
    result = digits[a%10] + result
    a //= 10
print(result)