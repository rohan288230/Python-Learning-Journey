# Write a program that can find the max number of each row of a matrix
# Example:
# Input:
# [[1,2,3],[4,5,6],[7,8,9]]
# Output:
# [3,6,9]
list1 = [[1,2,3],[4,5,6],[7,8,9]]
result = []
for i in list1:
    maximum = i[0]
    for j in i:
        if j > maximum:
            maximum = j
    result.append(j)
print(result)