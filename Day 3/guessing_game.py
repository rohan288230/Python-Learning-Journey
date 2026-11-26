#Guessing Game

# generate a reandom integer between 1 and 100
import random
jackpot = random.randint(1,100)

guess = int(input("Guess number : "))
counter = 1
while guess != jackpot:
    if guess < jackpot:
        print("Incorrect guess, guess higher")
    else:
        print("Incorrect guess, guess lower")
    guess = int(input("Guess number : "))
    counter += 1

print(f"Correct guess : {guess}")
print(f"No of attempts : {counter}")