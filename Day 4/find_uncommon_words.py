# Find uncommon words from two Strings.
# Statement: Given two sentences as strings A and B. 
# The task is to return a list of all uncommon words. 
# A word is uncommon if it appears exactly once in any one of the sentences, and does not appear in the other sentence. 
# Note: A sentence is a string of space-separated words. Each word consists only of lowercase letters.
# Example 1:
# Input:
# A = "apple banana mango" 
# B = "banana fruits mango"
# Output:
# ['apple', 'fruits']

str1 = input("Enter first text : ")
str2 = input("Enter second text : ")

word1 = str1.split()
word2 = str2.split()

repeat = []

for i in word1:
    if i not in repeat:
        repeat.append(i)

for j in word2:
    if j not in repeat:
        repeat.append(j)

uncommon = []

for i in repeat:
    if (word1.count(i) == 1 and i not in word2) or (word2.count(i) == 1 and i not in word1):
        uncommon.append(i)

print(uncommon)