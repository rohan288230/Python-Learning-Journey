#Triangle validity checker
a = int(input("Enter a side : "))
b = int(input("Enter a side : "))
c = int(input("Enter a side : "))
if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
    print("It is a triangle.")
else:
    print("Not a triangle.")