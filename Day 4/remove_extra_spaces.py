#Extra spaces remove karo aur empty string validate karo
string = input("Enter string : ").strip()
if string == "":
    print("Please enter a string.")
else:
    print(string)