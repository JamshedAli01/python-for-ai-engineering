# # Reverse words in a given String
# # Statement: We are given a string and we need to reverse words of a given string.
# # Input:
# # geeks quiz practice code
# # Output:
# # code practice quiz geeks
s = input("Enter the string: ")
words = s.split()
reversed_text = " ".join(words[::-1])
print(reversed_text)
