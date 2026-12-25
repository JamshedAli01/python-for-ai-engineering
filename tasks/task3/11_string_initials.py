# # Given a string create short form of the string from Initial character. Short form should be capitalised.
text = "software Engineering mentorship program"
text = text.title()
capitalized = text[0]
for i in range(0, len(text)):
    if text[i] == " ":
        capitalized += text[i + 1]
print(capitalized)
