#String ko reverse karo

#shortcut
# string = input("Enter a string : ")
# print(f"Reverse String : {string[::-1]}")

#From loops

string = input("Enter a string : ")
reverse = ""
for ch in string:
    reverse = ch + reverse

print(f"Reverse string = {reverse}")