# # Take a alphanumeric string input and print the sum and average of the digits that
# # appear in the string, ignoring all other characters.
s = input("Enter an alphanumeric string: ")
sum_result = 0
count = 0
for i in s:
    if i.isnumeric():
        sum_result += int(i)
        count += 1
print(sum_result)
print(sum_result / count if count else 0)
