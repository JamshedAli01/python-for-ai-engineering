# # Find a location of a word in a given sentence.
sentence = "We can learn data science through campusx mentorship program."
s = "campusx"
words = sentence.split()
for i in range(0, len(words)):
    if s == words[i]:
        print("Location of the word is:", i + 1)
