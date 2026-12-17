# 🎮 Hangman Game (Python)

A text-based Hangman game that runs in the console. Guess the secret word one letter at a time before the hangman is fully drawn!

## ✨ Features

- 4 categories (Animals, Fruits, Programming, Countries) with 5 words each
- ASCII-art hangman that updates after every wrong guess
- 6 lives per round
- Hint system: type `hint` once per round to reveal a letter (costs 1 life)
- Input validation: rejects numbers, symbols, multiple letters and repeated guesses
- Win/loss scoreboard across multiple rounds
- Play-again option

## 🧠 Concepts Used

`random` module · `while` loops · `if-else` statements · strings · lists · dictionaries · functions

## 🚀 How to Run

1. Make sure Python 3 is installed:
   ```bash
   python --version
   ```
2. Clone this repository:
   ```bash
   git clone https://github.com/<your-username>/hangman-game.git
   cd hangman-game
   ```
3. Run the game:
   ```bash
   python hangman.py
   ```

## 🕹️ How to Play

1. A random category and word are chosen, and the word is shown as blanks (`_ _ _ _`).
2. Type one letter per turn.
3. A correct letter is revealed in the word. A wrong letter costs one life.
4. Type `hint` to reveal a random letter (only once per round, costs 1 life).
5. Guess the whole word before you run out of 6 lives to win!

## 📸 Sample Output

```
Category : Fruits
The word has 6 letters.

      +---+
      |   |
          |
          |
          |
          |
    =========

Word    : _ _ _ _ _ _
Guessed : -
Lives   : 6

Guess a letter (or type 'hint'):
```

## 📁 Project Structure

```
hangman-game/
├── hangman.py
└── README.md
```

## 🔮 Future Improvements

- Difficulty levels (easy / medium / hard)
- Load words from a text file
- Timer for each round
- Graphical version using Tkinter or Pygame

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
