# Write a program to find the sum of squares of first n natural numbers where n will be provided by the user.
num = int(input("Enter a number : "))
total = 0

for i in range(1,num+1):
    total = total + i**2
print("The sum of squares of first n natural numbers : ",total)