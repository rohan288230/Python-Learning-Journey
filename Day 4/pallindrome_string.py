#Chcek karo ki string pallindrome hai ki nahi
string = input("Enter a string : ")
word =  string.strip().lower()
reverse_string = word[::-1]
if reverse_string == word:
    print(f"Yes {string} is a pallindrome.")
else:
    print(f"{string} is not a pallindrome.")