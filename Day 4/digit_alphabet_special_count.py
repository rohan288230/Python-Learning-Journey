#String me digits, alphabets and special character count karo
string = input("Enter a string : ")
digit = 0
alphabet = 0
special_character = 0
for ch in string:
    if ch.isalpha():
        alphabet += 1
    elif ch.isdigit():
        digit += 1
    elif not ch.isspace():
        special_character += 1
print(f"The count of digit in {string} : {digit}")
print(f"The count of alphabet in {string} : {alphabet}")
print(f"The count of special character in {string} : {special_character}")