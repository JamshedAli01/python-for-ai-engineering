# # Sort a list of alphanumeric strings based on product value of numeric character in it. 
# # If in any string there is no numeric character take it's product value as 1.
list1 = ['1ac21', '23fg', '456', '098d','1','kls']
pairs = []
# # Calculate product for each string
for i in range(0, len(list1)):
    product = 1
    for j in range(0, len(list1[i])):
        if list1[i][j].isdigit():
            product *= int(list1[i][j])
    pairs.append((product, list1[i]))
# # Sort by product (the first item in each pair)
pairs.sort(reverse=True)
# # Put sorted strings back into a list
sorted_list = []
for pair in pairs:
    sorted_list.append(pair[1])
print(sorted_list)
