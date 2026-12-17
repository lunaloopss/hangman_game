# ============================================================
#  HANGMAN - a text-based word guessing game
#  Concepts used: random, while loop, if-else, strings, lists
#  Extras: categories, hints, ASCII art, score, play again
# ============================================================

import random  # lets us pick random words from our lists

# ------------------------------------------------------------
# 1. GAME DATA
# ------------------------------------------------------------

MAX_WRONG = 6  # the player is allowed 6 wrong guesses

# A list of 7 drawings (stage 0 = empty gallows, stage 6 = full man).
# We pick one using the number of wrong guesses as the list index.
HANGMAN_STAGES = [
    """
      +---+
      |   |
          |
          |
          |
          |
    =========""",
    """
      +---+
      |   |
      O   |
          |
          |
          |
    =========""",
    """
      +---+
      |   |
      O   |
      |   |
          |
          |
    =========""",
    """
      +---+
      |   |
      O   |
     /|   |
          |
          |
    =========""",
    """
      +---+
      |   |
      O   |
     /|\\  |
          |
          |
    =========""",
    """
      +---+
      |   |
      O   |
     /|\\  |
     /    |
          |
    =========""",
    """
      +---+
      |   |
      O   |
     /|\\  |
     / \\  |
          |
    =========""",
]

# A dictionary: category name -> list of 5 words.
# The category is shown to the player as a free clue.
WORDS = {
    "Animals": ["elephant", "giraffe", "dolphin", "kangaroo", "penguin"],
    "Fruits": ["mango", "banana", "pineapple", "guava", "papaya"],
    "Programming": ["python", "variable", "function", "loop", "string"],
    "Countries": ["india", "brazil", "japan", "canada", "egypt"],
}


# ------------------------------------------------------------
# 2. HELPER FUNCTIONS
# ------------------------------------------------------------

def choose_word():
    """Pick a random category and a random word from it."""
    category = random.choice(list(WORDS.keys()))  # random category name
    word = random.choice(WORDS[category])         # random word in that category
    return category, word                         # send both back


def show_word(word, guessed_letters):
    """Build the display string, e.g. 'p _ t _ o n'."""
    display = []                         # empty list to collect characters
    for letter in word:                  # go through each letter of the word
        if letter in guessed_letters:    # if the player already guessed it...
            display.append(letter)       # ...show the letter
        else:
            display.append("_")          # ...otherwise show a blank
    return " ".join(display)             # join the list into one string with spaces


def get_guess(guessed_letters):
    """Keep asking until the player types a valid, new input."""
    while True:                                      # loop forever until we return
        guess = input("\nGuess a letter (or type 'hint'): ").lower().strip()

        if guess == "hint":                          # special command
            return "hint"
        if len(guess) != 1:                          # must be exactly one character
            print("Please enter only ONE letter.")
        elif not guess.isalpha():                    # must be a letter, not a digit/symbol
            print("Letters only, please (a-z).")
        elif guess in guessed_letters:               # must not be repeated
            print(f"You already guessed '{guess}'. Try another.")
        else:
            return guess                             # valid! send it back


def give_hint(word, guessed_letters):
    """Reveal one letter that has not been guessed yet."""
    hidden = []                                      # list of letters still unknown
    for letter in word:
        if letter not in guessed_letters and letter not in hidden:
            hidden.append(letter)
    return random.choice(hidden)                     # pick one at random


# ------------------------------------------------------------
# 3. ONE FULL ROUND OF THE GAME
# ------------------------------------------------------------

def play_round():
    """Play a single game. Returns True if the player wins, else False."""
    category, word = choose_word()   # get a secret word and its category
    guessed_letters = []             # every letter tried so far
    wrong_guesses = 0                # counter of mistakes
    hint_used = False                # a hint can be used once per round

    print("\n" + "=" * 40)
    print("        NEW GAME STARTED!")
    print("=" * 40)
    print(f"Category : {category}")
    print(f"The word has {len(word)} letters.")

    # Main loop: runs while the player still has lives AND the word isn't complete
    while wrong_guesses < MAX_WRONG:
        print(HANGMAN_STAGES[wrong_guesses])          # draw the current gallows
        print("\nWord    :", show_word(word, guessed_letters))
        print("Guessed :", " ".join(sorted(guessed_letters)) or "-")
        print(f"Lives   : {MAX_WRONG - wrong_guesses}")

        guess = get_guess(guessed_letters)            # ask the player

        # ----- Hint handling -----
        if guess == "hint":
            if hint_used:
                print("You already used your hint this round!")
                continue                              # skip back to top of loop
            hint_used = True
            guess = give_hint(word, guessed_letters)  # computer picks a letter
            wrong_guesses += 1                        # hint costs one life
            print(f"Hint: the word contains '{guess}'. (-1 life)")
            guessed_letters.append(guess)
        else:
            guessed_letters.append(guess)             # remember this guess
            if guess in word:                         # correct guess
                print(f"Nice! '{guess}' is in the word.")
            else:                                     # wrong guess
                wrong_guesses += 1
                print(f"Sorry, '{guess}' is not in the word.")

        # ----- Win check: are ALL letters of the word guessed? -----
        won = True
        for letter in word:
            if letter not in guessed_letters:
                won = False
                break                                 # no need to check further
        if won:
            print(HANGMAN_STAGES[wrong_guesses])
            print(f"\nCONGRATULATIONS! You guessed '{word}'!")
            return True

    # If the while loop ends, the player ran out of lives
    print(HANGMAN_STAGES[MAX_WRONG])
    print(f"\nGAME OVER! The word was '{word}'.")
    return False


# ------------------------------------------------------------
# 4. MAIN PROGRAM (scoreboard + play again)
# ------------------------------------------------------------

def main():
    wins = 0      # total rounds won
    losses = 0    # total rounds lost

    print("*" * 40)
    print("      WELCOME TO HANGMAN!")
    print("*" * 40)
    print(f"Guess the word before you make {MAX_WRONG} mistakes.")
    print("Type 'hint' once per round to reveal a letter (costs 1 life).")

    while True:                       # keep playing until the user says no
        if play_round():              # play_round returns True/False
            wins += 1
        else:
            losses += 1

        print(f"\nScoreboard -> Wins: {wins} | Losses: {losses}")

        again = input("Play again? (y/n): ").lower().strip()
        if again != "y":              # anything other than 'y' ends the game
            break

    print("\nThanks for playing! Goodbye!")


# This runs main() only when the file is executed directly
# (not when it is imported into another file).
if __name__ == "__main__":
    main()

