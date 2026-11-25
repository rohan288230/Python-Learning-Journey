# Write a program that will take user input of cost price and selling price and determines whether its a loss or a profit.
cp = int(input("Enter cost price: "))
sp = int(input("Enter selling price: "))

if cp < sp:
    print("It is Profit.")
elif cp > sp:
    print("It is Loss.")
else:
    print("No Profit, No Loss.")