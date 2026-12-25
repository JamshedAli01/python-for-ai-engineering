# # Statement: Given two sentences as strings A and B. The task is to return a list of all uncommon words. 
# # A word is uncommon if it appears exactly once in any one of the sentences, 
# # and does not appear in the other sentence. Note: A sentence is a string of space-separated words. 
# # Each word consists only of lowercase letters.
from collections import Counter
A = "apple banana mango"
B = "banana fruits mango"
counts = Counter(A.split() + B.split())
uncommon = [word for word, count in counts.items() if count == 1]
print(uncommon)  # Output: ['apple', 'fruits']
