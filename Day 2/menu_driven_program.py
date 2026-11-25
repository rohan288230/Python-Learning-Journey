# Write a menu-driven program -
# 1. cm to ft
# 2. km to miles
# 3. USD to INR
# 4. exit
while True:
    print("\n----- CONVERTER MENU -----")
    print("1. CM to Feet")
    print("2. KM to Miles")
    print("3. USD to INR")
    print("4. Exit")
# while is used to repeat the menu continuously
    option = int(input("Enter your choice: "))

    if option == 1:
        num = float(input("Enter distance in cm: "))
        print("Distance in feet:", num * 0.0328084)

    elif option == 2:
        num = float(input("Enter distance in km: "))
        print("Distance in miles:", num * 0.621371)

    elif option == 3:
        num = float(input("Enter amount in USD: "))
        print("Amount in INR:", num * 95)

    elif option == 4:
        print("Exiting program. Thank you!")
        break
#break is used to exit the program
    else:
        print("Invalid choice. Please enter 1, 2, 3 or 4.")