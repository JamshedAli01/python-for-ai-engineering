# # Write a program to print all the unique combinations of 1,2,3 and 4
nums = [1, 2, 3, 4]
for a in nums:
    for b in nums:
        for c in nums:
            for d in nums:
                if len({a, b, c, d}) == 4:
                    print(a, b, c, d)
