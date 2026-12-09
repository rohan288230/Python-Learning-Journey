# Write a list comprehension to print the following matrix
# [[0, 1, 2], [3, 4, 5], [6, 7, 8]]
result = [[j for j in range(i,i+3)]for i in range(0,9,3)]
print(result)