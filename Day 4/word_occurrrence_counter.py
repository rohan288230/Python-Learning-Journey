# Sentence mein kisi word ki occurrences count karo
sentence = input("Enter the sentence : ").lower()
word = input("Enter the word to count : ").lower()

words = sentence.split()
count = words.count(word)

print(f"The {word} occurs {count} times in the sentence.")