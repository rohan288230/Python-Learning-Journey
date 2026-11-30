#Har character ki frequency calculate karo
string = input("Enter a string : ")
checked = ""
for ch in string:
    if ch not in checked:
        count = 0
        for char in string:
            if ch == char:
                count += 1
        print(f"{ch}:{count}")
        checked += ch