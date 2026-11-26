#Number of reverse karo
num = int(input("Enter a number : "))
num = abs(num)
digit = 0
if num == 0:
    print("0")
else:
    while num > 0:
        digit = num % 10
        num = num // 10
        print(digit,end="")