# # Suppose you are given a list of candy and another list of same size representing no of items of respective candy.
candy_list = ['Jelly Belly','Kit Kat','Double Bubble','Milky Way','Three Musketeers']
no_of_items = [10,20,34,74,32]
# # Write a program to show no. of items of each candy type.
for i in range(0, len(candy_list)):
    print(candy_list[i], no_of_items[i], sep =  "-")
