# # Convert Character Matrix to single String using string comprehension.
l = [['c', 'a', 'm', 'p', 'u', 'x'], ['i', 's'], ['b', 'e', 's', 't'], ['c', 'h', 'a', 'n', 'n', 'e', 'l']]
s = "".join(char for sublist in l for char in sublist)
print(s)
