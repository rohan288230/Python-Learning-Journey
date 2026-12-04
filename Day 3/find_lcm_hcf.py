# Write a program that will take 2 numbers as input and prints the LCM and HCF of those 2 numbers
num1 = int(input("Enter first number : "))
num2 = int(input("Enter second number : "))

hcf = 1

for i in range(1,min(num1,num2)+1):
    if num1 % i == 0 and num2 % i == 0:
        hcf = i

lcm = (num1*num2)//hcf

print("HCF : ",hcf)
print("LCM : ",lcm)