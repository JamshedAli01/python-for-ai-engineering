s = "Hello World"
print(s[0:5])  # The stop index is excluded, so "Hello" is printed.

# Omit the start index to begin at index 0.
print(s[:3])  # Prints "Hel".

# Omit both indices to work with the entire string.

# A step size can skip characters.
# The following slice prints every second character from index 0 to index 10.
print(s[0:11:2])

# A negative step reverses a substring.
print(s[7:0:-1])  # Starts at index 7 and moves backward to index 1.

# A negative step of -1 reverses the entire string.
print(s[::-1])

# Negative indices count backward from the end of the string.
print(s[-1:-6:-1])