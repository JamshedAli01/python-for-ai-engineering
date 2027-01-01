# #  Split String of list on K character.
list1 = ['CampusX is a channel', 'for data-science', 'aspirants.']
list2 = []
list3 = []
for i in range(0, len(list1)):
    list2.append(list1[i].split())
    for j in range(0, len(list2[i])):
        list3.append(list2[i][j])
print(list3)
