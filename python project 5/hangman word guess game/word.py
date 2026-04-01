import random
import time

words = {
    "easy": ["cat", "dog", "sun", "pen"],
    "medium": ["apple", "chair", "tiger", "plant"],
    "hard": ["python", "hangman", "developer", "algorithm"]
}

hints = {
    "cat": "Pet animal",
    "dog": "Faithful animal",
    "sun": "Gives light",
    "pen": "Used to write",
    "apple": "A fruit",
    "chair": "Used to sit",
    "tiger": "Wild animal",
    "plant": "Needs water",
    "python": "Programming language",
    "hangman": "This game",
    "developer": "Writes code",
    "algorithm": "Step-by-step solution"
}


def get_word(level):
    """Return random word based on level"""
    return random.choice(words[level])


def show_word(word, guessed):
    """Display word with blanks"""
    display = ""
    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "
    return display


def play_game():
    print("🎮 Welcome to Hangman Game")
    print("--------------------------")

    score = 0

    while True:
        # Select level
        print("\nChoose Level: easy / medium / hard")
        level = input("Enter level: ").lower()

        if level not in words:
            print("Invalid level! Try again.")
            continue

        word = get_word(level)
        guessed = []
        attempts = 6

        print("\nGame Started!")
        time.sleep(1)

        while attempts > 0:
            print("\nWord:", show_word(word, guessed))
            print("Attempts left:", attempts)

            guess = input("Enter letter (or type 'hint'): ").lower()

            if guess == "hint":
                print("💡 Hint:", hints[word])
                continue

            if len(guess) != 1 or not guess.isalpha():
                print("⚠ Enter a valid letter!")
                continue

            if guess in guessed:
                print("⚠ Already guessed!")
                continue

            guessed.append(guess)

            if guess in word:
                print("✅ Correct guess!")
            else:
                print("❌ Wrong guess!")
                attempts -= 1

            if all(letter in guessed for letter in word):
                print("\n🎉 You Won! Word:", word)
                score += attempts * 5
                print("⭐ Score:", score)
                break

        else:
            print("\n💀 You Lost! Word was:", word)

        choice = input("\nPlay again? (yes/no): ").lower()
        if choice != "yes":
            print("\n🙏 Thanks for playing!")
            break


# Start game
play_game()