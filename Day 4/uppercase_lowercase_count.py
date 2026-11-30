#String me uppercase and lowercase letter count karo
string = input("Enter a string : ")
lowercase = 0
uppercase = 0
for ch in string:
    if ch.isalpha():
        if ch.isupper():
            uppercase += 1
        else:
            lowercase += 1
print(f"The count of uppercase letter in {string} : {uppercase}")
print(f"The count of lowercase letter in {string} : {lowercase}")