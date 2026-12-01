# Word location in String.
# Statement: Find a location of a word in a given sentence.
# Example 1:
# Input:
# Sentence: We can learn data science through campusx mentorship program.
# word: campusx
# Output:
# Location of the word is 7.
# Note- Don't use index/find functions
sentence = input("Enter a sentence : ")
word = input("Enter word to find location : ")
words = sentence.split()
found = False
count = 0
for i in words:
    count += 1

    if i == word:
        print("The location of the word : ",count)
        found = True
        break
if not found:
    print("Word not found.")