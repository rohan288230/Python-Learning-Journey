# Write a program to print whether a given number is a prime number or not
num = int(input("Enter a number : "))
if num <= 1:
    print("It is not a prime number.")
else:
    for i in range(2,num):
        if num % i == 0:
            print("It is not a prime number.")
            break
    else:
        print("It is prime number.")