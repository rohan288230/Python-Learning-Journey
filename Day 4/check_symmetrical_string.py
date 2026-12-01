# Check whether the string is Symmetrical.
# Statement: Given a string. the task is to check if the string is symmetrical or not. 
# A string is said to be symmetrical if both the halves of the string are the same.
# Example 1:
# Input
# khokho
# Output
# The entered string is symmetrical
# with loop
text = input("Enter a string : ")
n = len(text)
mid = n//2
flag = True

for i in range(mid):
    if text[i] != text[i + mid + (n%2)]:
        flag = False
        break
if flag: 
    print("The entered string is symmetrical.")
else:
    print("The entered string is not symmetrical.")
# without loop
# text = input("Enter a string : ")
# mid = len(text)//2

# if len(text) % 2 == 0:
#     first = text[:mid]
#     second = text[mid:]
# else:
#     first = text[:mid]
#     second = text[mid+1:]

# if first == second :
#     print("The entered string is symmetrical.")
# else :
#     print("The entered string is not symmetrical.")