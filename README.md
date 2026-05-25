# Number Guessing Game

A simple command-line game where the player tries to guess a random number between 1 and 100.

## Features

- Generates a random secret number between 1 and 100
- Provides hints such as ‘too high’ or ‘too low’ after each guess
- Counts the number of attempts made to find the correct guess
- Validates inputs — rejects guesses that are not numbers or fall outside the range
- Option to play again without restarting the program

## How to Run

1. Make sure you have Python 3 installed
2. Clone this repository:
```bash
git clone https://github.com/KananHeybatov/number-guessing-game.git
```
3. Navigate into the folder and run the file:
```bash
python guessing_game.py
```

## How It Works

The program selects a random number between 1 and 100. The player continues to make guesses until they find the correct number; the program provides feedback after each guess. When the correct number is guessed, the program displays the number of attempts made and asks the player if they would like to play again.

## What I Learned

- Generating random numbers using the `random` module
- Working with `while True` loops and `continue` / `break`
- Handling invalid input using `try` / `except`
- Cleaning user input using the `strip()` and `lower()` functions
- The difference between separate `if` statements and `if/elif` chains

## Possible Improvements

- Add difficulty levels (easy: 1–50, hard: 1–500)
- Limit the number of attempts per game
- Save the highest scores to a file
- Add a hint system (e.g. “you’re very close”, “you’re way off”)

## Author

Kanan — 2026
