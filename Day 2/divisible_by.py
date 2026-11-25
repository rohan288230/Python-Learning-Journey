#Number divisible by multiple values
num = int(input("Enter a number : "))
if num % 2 == 0 and num % 3 == 0 and num % 5 == 0 :
    print("Number is divisible by 2,3 and 5.")
else:
    print("Number is not divisible by 2,3 and 5.")