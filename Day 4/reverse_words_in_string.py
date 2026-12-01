# Reverse words in a given String
# Statement: We are given a string and we need to reverse words of a given string.
# Example 1:
# Input:
# geeks quiz practice code
# Output:
# code practice quiz geeks
# Example 2:
# Input:
# my name is laxmi
# Output:
# laxmi is name my
text = input("Enter string : ")
word = text.split()
reverse = word[::-1]
print(" ".join(reverse))