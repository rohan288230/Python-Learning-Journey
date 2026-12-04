# Write a program that will take a decimal number as input and prints out the binary equivalent of the number
num = int(input("Enter a number : "))
binary = ""

while num > 0:
    remainder = num % 2
    binary = str(remainder) + binary
    num = num // 2

print("Binary equivalent : ",binary)