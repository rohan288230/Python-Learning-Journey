#Numbers ke digit ka sum calculate karo
num = int(input("Enter a number : "))
num = abs(num)
total = 0
if num == 0:
    print("Sum : 0")
else:
    while num > 0:
        digit = num % 10
        num = num // 10
        total += digit
    print(f"Sum : {total}")