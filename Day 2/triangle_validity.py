# Write a program that take a user input of three angles and will find out whether it can form a triangle or not.
a = int(input("Enter first angle : "))
b = int(input("Enter second angle : "))
c = int(input("Enter third angle : "))

if a > 0 and b > 0 and c > 0 and a + b + c == 180 :
    print("It is a triangle.")
else :
    print("It is not a triangle.")