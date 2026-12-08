# Add Space between Potential Words.
# Example:
# Input:
# ['campusxIs', 'bestFor', 'dataScientist']
# Output:
# ['campusx Is', 'best For', 'data Scientist']
list1 = ['campusxIs', 'bestFor', 'dataScientist']
result = []
for word in list1:
    new_word = ""
    for ch in word:
        if ch.isupper():
            new_word += " " + ch
        else:
            new_word += ch
    result.append(new_word)
print(result)