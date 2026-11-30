# Take a alphanumeric string input and print the sum and average of the digits that appear in the string, 
# ignoring all other characters.
# Input: hel123O4every093
# Output:
# Sum: 22
# Avg: 2.75
text = input("Enter text : ")
total = 0
count = 0

for ch in text:
    if ch.isdigit():
        total += int(ch)
        count += 1

average = total/count

print(f"Sum : {total} and Average : {average}")