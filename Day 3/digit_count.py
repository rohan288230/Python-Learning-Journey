#Number ke digits count karo
num = int(input("Enter number : "))

num = abs(num)
#abs convert negative numbers into positive
count = 0
if num == 0:
    print("The number of digits : 1")
else :
    while num > 0:
        num = num // 10
        count += 1
    print(f"The number of digits : {count}")