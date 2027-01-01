# # Append second string in the middle of first string
s1 = "Data"
s2 = "Science"
s3 = ""
for i in range(0, len(s1)):
    if i == len(s1) // 2:
        s3 += s2
    s3 += s1[i]
print(s3)
