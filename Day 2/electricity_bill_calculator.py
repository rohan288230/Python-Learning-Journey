#Electricity bill calculator using slabs
units = int(input("Enter electricity units consumed : "))
if units < 0:
    print("Enter valid units.")
elif units <= 100:
    bill = units * 2
    print(f"Electricity bill : Rs.{bill}")
elif units <= 200:
    bill = (100 * 2) + ((units - 100) * 3)
    print(f"Electricity bill : Rs.{bill}")
elif units <= 400 :
    bill = (100 * 2) + (100 * 3) + ((units - 200) * 5)
    print(f"Electricity bill : Rs.{bill}")
else:
    bill = (100 * 2) + (100 * 3) + (200 * 5) + ((units - 400) * 7)
    print(f"Electricity bill : Rs.{bill}")