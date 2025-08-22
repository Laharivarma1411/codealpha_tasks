import random

# Predefined word list
words = ["apple", "banana", "grape", "orange", "peach"]

# Pick a random word
word = random.choice(words)
guessed_letters = []
attempts = 6

print("🎮 Welcome to Hangman!")
print("Guess the word, one letter at a time.")
print("_ " * len(word))  # show blanks

while attempts > 0:
    guess = input("\nEnter a letter: ").lower()

    # check for single alphabet input
    if len(guess) != 1 or not guess.isalpha():
        print("❌ Please enter a single letter.")
        continue

    # if already guessed
    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("✅ Correct guess!")
    else:
        attempts -= 1
        print(f"❌ Wrong guess! Attempts left: {attempts}")

    # display current progress
    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    print(display_word.strip())

    # check win
    if "_" not in display_word:
        print("\n🎉 Congratulations! You guessed the word:", word)
        break
else:
    print("\n💀 Game Over! The word was:", word)

