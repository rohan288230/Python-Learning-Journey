# The natural logarithm can be approximated by the following series.
# If x is input through the keyboard, write a program to calculate the sum of the first seven terms of this series.
x = float(input("Enter the value of x : "))
total = 0
a = (x-1)/x

for i in range(1,8):
    total += (a**i)/i

print("The sum of first seven terms : ",total)