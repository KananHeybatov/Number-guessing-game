import random
secret = random.randint(1,100)
attempts = 0
while True:
    try:
        guess = int(input("Guess a number between 1 and 100: "))
        if guess < 1 or guess > 100:
            print("Number must be between 1 and 100")
            continue
        attempts += 1
        if guess == secret:
            print("You guessed the number")
            print(f"It took you {attempts} attempts")
            question = input("Would you like to play again? (y/n): ").strip().lower()
            if question == "y":
                secret = random.randint(1,100)
                attempts = 0
                continue
            else:
                print("Goodbye")
                break
        elif guess > secret:
            print("Too high")
        elif guess < secret:
            print("Too low")
    except ValueError:
        print("Please enter a valid  number")
