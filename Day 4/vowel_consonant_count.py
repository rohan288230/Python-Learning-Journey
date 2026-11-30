#String me vowels and consonants count karo

string = input("Enter a string : ")
vowel = 0
consonant = 0
for ch in string:
    if ch.isalpha():
        if ch in "aeiou":
            vowel += 1
        else:
            consonant += 1

print(f"Vowels in the {string} : {vowel}")
print(f"Consonant in the {string} : {consonant}")