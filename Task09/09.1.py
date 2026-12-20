from random import randint

secret_number = randint(1, 100)
attempts = 10
guessed = False

print("I'm thinking of a number between 1 and 100. You have 10 tries.")

for attempt in range(1, attempts + 1):
    guess = int(input("Enter your guess: "))

    if guess < secret_number:
        print("Greater")
    elif guess > secret_number:
        print("Less")
    else:
        print("Congratulations! You guessed the number!")
        guessed = True
        break

if not guessed:
    print("You lost! The number was:", secret_number)
