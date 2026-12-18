# 1. Arithmetic operators
# The + operator joins strings (concatenation).
print("Hello" + " " + "World")

# The * operator repeats a string.
print("Ali" * 3)  # Output: AliAliAli

# 2. Relational operators
print("karachi" == "karachi")  # True
print("lahore" < "karachi")  # False: strings are compared lexicographically.
print("Karchi" > "karachi")  # False: uppercase letters have lower ASCII values than lowercase letters.

# 3. Logical operators
# and and or return one of their operands, rather than always returning a Boolean.
print("hello" and "world")  # "world"
print("hello" or "world")   # "hello"

# An empty string is false; a non-empty string is true.
print("" and "world")  # "" is returned because it is false.
print("" or "world")   # "world" is returned because "" is false.

print(not "")      # True
print(not "hello") # False

# 4. Iterating over strings
# Strings are iterable, so they can be processed one character at a time.
for i in "Hello":
    print(i, end = "")  # Prints: Hello
print()

for i in "Ali":
    print("World")  # Prints "World" three times.

# 5. Membership operator
print("K" in "Karachi")  # True