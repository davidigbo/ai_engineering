
import random

secret_number = random.randint(1, 100)

print("Welcome to the Guess the Number game!")
print("I'm thinking of a number between 1 and 100. Can you guess what it is?")

while True:
    guess = int(input("Enter your guess: "))

    if guess > secret_number:
        print("Your guess is too high. Guess again.")

    elif guess < secret_number:
        print("Your guess is too low. Guess again.")

    else:
        print("Congratulations! You guessed the number correctly!")
        break



import random

# Generate a random number between 1 and 100
secret_number = random.randint(1, 100)

print("Welcome to the Guess the Number game!")
print("I'm thinking of a number between 1 and 100. Can you guess what it is?")

# Allow the player to guess up to 10 times
for attempt in range(10):
    guess = int(input("Enter your guess: "))

    if guess > secret_number:
        print("Your guess is too high. Guess again.")

    elif guess < secret_number:
        print("Your guess is too low. Guess again.")

    else:
        print("Congratulations! You guessed the number correctly!")
        break

else:
    print("Sorry! You've used all 10 attempts.")
    print("The correct number was:", secret_number)




