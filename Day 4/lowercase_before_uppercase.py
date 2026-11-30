# Given string contains a combination of the lower and upper case letters. 
# Write a program to arrange the characters of a string so that all lowercase letters should come first.
# Given:
# str1 = PyNaTive
# Expected Output: yaivePNT
text = input("Enter text : ")
upper = ""
lower = ""

for ch in text:
    if ch.isupper() :
        upper += ch
    else:
        lower += ch
result = lower + upper
print(result)