#String se duplicate characters remove karo order preserve karte hue
string = input("Enter a string : ")
result = ""
for ch in string:
    if ch not in result:
        result += ch
print(f"String after removing duplicates : {result}")