# # Write a program that can perform union operation on 2 lists
list1 = [1,2,3,4,5,1]
list2 = [2,3,5,7,8]
list3 = list1 + list2
list4 = []
for item in list3:
    if item not in list4:
        list4.append(item)
print(list4)
