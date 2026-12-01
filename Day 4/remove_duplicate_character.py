#Write a program that can remove all the duplicate characters from a string. User will provide the input.
string = input("Enter a string : ")
result = ""
for ch in string:
    if ch not in result:
        result += ch
print(f"String after removing duplicates : {result}")