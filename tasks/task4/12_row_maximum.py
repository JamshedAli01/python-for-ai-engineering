# # Write a program that can find the max number of each row of a matrix
list1 = [[1,2,3],[4,5,6],[7,8,9]]
list2 = []
for i in range(0, len(list1)):
    list2.append(max(list1[i]))
print(list2)
