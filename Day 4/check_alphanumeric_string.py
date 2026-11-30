#Check karo ki string sirf alphabets ya digits contain karti hai 
string = input("Enter string : ")
if string.isalnum():
    print(f"{string} contain alphabets and digits.")
else:
    print(f"{string} does not contain alphabets and digits.")