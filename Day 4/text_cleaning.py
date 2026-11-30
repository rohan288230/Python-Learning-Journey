#Ek name input lo, uske starting aur ending ke extra spaces remove karo aur capitalization 
# consistent karo. Har word ka first letter capital hona chahiye
name = input("Enter your name : ").strip()
name = name.title()
print(name)