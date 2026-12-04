# Find the sum of the series upto n terms.
# Write a program to calculate the sum of series up to n term. 
# For example, if n =5 the series will become 2 + 22 + 222 + 2222 + 22222 = 24690. Take the user input and then calculate. 
# And the output style should match which is given in the example.
# Example 1:
# Input:
# 5
# Output:
# 2+22+222+2222+22222
# Sum of above series is: 24690
n = int(input("Enter nth term : "))

num = "2"
total = 0
series = ""

for i in range(n):
    series += num + "+"
    digit = int(num)
    total += digit
    num += "2"

series = series.rstrip("+")

print("Series : ",series)
print("The sum of series : ",total)