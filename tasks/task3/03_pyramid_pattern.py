# # Write a program to pring the following pattern
# #     *
# #   * * *
# # * * * * *

for i in range(1, 4):
    for j in range(3 - i):
        print(" ", end=" ")
    for k in range(2 * i - 1):
        print("*", end=" ")
    print()
