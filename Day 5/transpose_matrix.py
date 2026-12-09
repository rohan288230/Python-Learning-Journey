# Write a list comprehension that can transpose a given matrix
# Input:
# matrix = [
# [1,2,3],
# [4,5,6],
# [7,8,9]
# ]
# Output:
# [1, 4, 7]
# [2, 5, 8]
# [3, 6, 9]
matrix = [
[1,2,3],
[4,5,6],
[7,8,9]
]

result = [[row[i] for row in matrix] for i in range(len(matrix[0]))]
print(result)