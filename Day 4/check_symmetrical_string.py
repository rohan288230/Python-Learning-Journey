# Check whether the string is Symmetrical.
# Statement: Given a string. the task is to check if the string is symmetrical or not. 
# A string is said to be symmetrical if both the halves of the string are the same.
# Example 1:
# Input
# khokho
# Output
# The entered string is symmetrical
text = input("Enter a string : ")
mid = len(text)//2

if len(text) % 2 == 0:
    first = text[:mid]
    second = text[mid:]
else:
    first = text[:mid]
    second = text[mid+1:]

if first == second :
    print("The entered string is symmetrical.")
else :
    print("The entered string is not symmetrical.")