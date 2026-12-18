# Common string functions
print(len("Hello World"))  # Returns the number of characters.
print(max("Hello"))  # Returns the character with the highest ASCII value.
print(min("Hello"))  # Returns the character with the lowest ASCII value.
print(sorted("Hello World"))  # Returns characters in ascending ASCII order.
print(sorted("Hello World", reverse=True))  # Returns characters in descending ASCII order.

# Case conversion methods
s = "hello world"
print(s.capitalize())  # Capitalizes the first character only.
print(s.title())       # Capitalizes the first character of each word.
print(s.upper())       # Converts all characters to uppercase.
print(s.lower())       # Converts all characters to lowercase.
print(s.swapcase())    # Swaps the case of every character.

# Count, find, and index methods
print("My name is Jamshed".count("m"))  # Returns the number of occurrences.
print("My name is Jamshed".find("is"))  # Returns the starting index, or -1 if not found.
print("My name is Jamshed".index("is"))  # Returns the starting index or raises ValueError if not found.

# Prefix and suffix checks
print("My name is Jamshed".endswith("ed"))     # True
print("My name is Jamshed".startswith("My"))   # True
# These checks are case-sensitive.

# String formatting
name = "nitish"
gender = "male"
print("My name is {}, and I am a {}".format(name, gender))  # Inserts values in positional order.
print("Hi! my name is {1}, and I am a {0}.".format(gender, name))  # Uses explicit positional indexes.


# Character and identifier checks
print("Ahemd1234".isalnum())  # True: contains only letters and numbers.

print("Ahmed".isalpha())  # True: contains only letters.

print("1234".isdigit())  # True: contains only digits.

print("1name".isidentifier())  # False: identifiers cannot begin with a digit.
print("name1".isidentifier())  # True: the string follows identifier rules.


# Splitting and joining strings
print("hi my name is jamshed".split())  # Splits on whitespace and returns a list of words.

print("This is the pubg mobile".split("i"))  # Splits at every occurrence of "i".

print(" ".join(['hi', 'my', 'name', 'is', 'jamshed']))  # Joins list items with spaces.
print("-".join(['hi', 'my', 'name', 'is', 'jamshed']))  # Joins list items with hyphens.


# Replace a substring
print("hi my name is jamshed".replace("jamshed", "Ali"))  # Returns a new string with replacements.

# Remove whitespace from both ends
print("hello           ".strip())  # Returns "hello".