# # Add Space between Potential Words.
list1 = ['campusxIs', 'bestFor', 'dataScientist']
list2 = []
for i in range(0, len(list1)):
    for j in range(0, len(list1[i])):
        if list1[i][j].istitle():
            list2.append(list1[i][0:j])
            list2.append(list1[i][j:])
            break
print(list2)
