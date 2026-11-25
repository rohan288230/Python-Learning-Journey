#Discount calculator based on purchase amount
purchase_amount = int(input("Enter purchase amount = Rs. "))
if purchase_amount > 10_000:
    discount = 10
else:
    discount = 5
final_amount = purchase_amount - ((purchase_amount * discount)/100)
print(f"Final price : Rs. {final_amount}")