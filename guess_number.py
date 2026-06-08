import random

print("🎯 WELCOME TO GUESS THE NUMBER GAME")
print("I'm thinking of a number from 1 to 100")
print("You have unlimited tries. Let's go!\n")

# The computer picks a random number
secret_number = random.randint(1, 100)
attempts = 0

while True:
    try:
        guess = int(input("Enter your guess: "))
        attempts += 1
        
        if guess < secret_number:
            print("Too low! Try a higher number.\n")
        elif guess > secret_number:
            print("Too high! Try a lower number.\n")
        else:
            print(f"\n🎉 CONGRATULATIONS! You got it!")
            print(f"The number was {secret_number}")
            print(f"You guessed it in {attempts} attempts")
            break
            
    except ValueError:
        print("Invalid input! Please enter a number.\n")

print("\nThanks for playing! Made by KamiloDev, 13 years old 🇨🇴")