# # Running Sum on list
# # Write a program to print a list after performing running sum on it.
list1 = [1,2,3,4,5,6]
list2 = []
sum = 0
for i in range(0, len(list1)):
    sum += list1[i]
    list2.append(sum)
print(list2)
