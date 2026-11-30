# Create Short Form from initial character
# Given a string create short form ofthe string from Initial character. Short form should be capitalised.
# Example:
# Input: Data science mentorship program
# Output: DSMP
text = input("Enter the string : ")
words = text.split()
short_form = ""

for word in words:
    short_form += word[0].upper()
print("Short form : ",short_form)