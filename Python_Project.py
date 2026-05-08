#Python project Year 2025-2026
# Made by : Marie-belle Bassam Zgheib & Christelle Zgheib
# main menu & code Guessing game :
      # made by : Marie-belle Zgheib
      # file number : 61 204 
      # section english 


import random
import time

TIME_COMMENTS = {
    "excellent": "🚀 Amazing! Lightning fast!",
    "good": "👏 Great job! Very quick!",
    "average": "🙂 Not bad! You did well.",
    "slow": "🐢 You got it… but try faster next time!"
}

player_name = " "


def get_time_comment(seconds):
    if seconds <= 20:
        return TIME_COMMENTS["excellent"]
    elif seconds <= 40:
        return TIME_COMMENTS["good"]
    elif seconds <= 60:
        return TIME_COMMENTS["average"]
    else:
        return TIME_COMMENTS["slow"]


def main() :
    global player_name
    player_name = input("Enter your name: ")
    print(f"\n🎮 Welcome, {player_name}! Good luck!\n")
    
    while True:
        print("====================================")
        print("       🎮 GAME MENU 🎮")
        print("====================================")
        print("1. Code Guessing Game")
        print("2. Word Guessing Game (Hangman)")
        print("3. Quit")

        choice = input("Enter 1, 2, or 3: ")

        if choice == "1":
            code_menu()
        elif choice == "2":
            hangmanMenu()
        elif choice == "3":
            print("👋 Thanks for playing! Goodbye!")
            break
        else:
            print("⚠️ Invalid choice! Enter 1, 2, or 3.")
    

def evaluate_guess(secret, guess):
    correct_position = sum(secret[i] == guess[i] for i in range(len(secret)))
    wrong_position = sum(num in secret for num in guess) - correct_position
    return correct_position, wrong_position


def regular_mode():
    start_time = time.time()
    print("🔐 WELCOME TO THE REGULAR MODE ")
    print("Guess the 4-digit code!")
    secret_code = random.sample(range(10), 4)
    hint_used = False

    while True:
        if not hint_used:
            ask = input("Need a hint? (y/n): ").lower()
            if ask == "y":
                print(f"💡 HINT: The first digit is {secret_code[0]}")
                hint_used = True
        try:
            user_input = input("Enter a 4-digit code: ")
            if len(user_input) != 4 or not user_input.isdigit():
                raise ValueError("Input must be exactly 4 digits.")
            guess = [int(d) for d in user_input]

        except ValueError as error:
            print("⚠️ Error:", error)
            continue
        correct, wrong = evaluate_guess(secret_code, guess)
        print(f"✔ Correct & in correct place: {correct}")
        print(f"➖ Correct but wrong place: {wrong}\n")

        if correct == 4:
            end_time = time.time()
            total_time = int(end_time - start_time)
            print("🎉 You cracked the code!")
            print("Secret:", secret_code)
            print(f"⏱ Time taken: {total_time} seconds")
            print(get_time_comment(total_time))
            break


def hard_mode():
    start_time = time.time()
    print("🔥 WELCOME TO THE HARD MODE ")
    print("Guess the 5-digit code (15 attempts, 180s timer)")
    secret_code = random.sample(range(10), 5)
    attempts = 15
    hint_used = False
    time_limit = 120

    while attempts > 0:
        remaining = time_limit - (time.time() - start_time)
        if remaining <= 0:
            print("\n⏳ TIME'S UP! You lost!")
            print("The secret code was:", secret_code)
            return

        print(f"⏰ Time left: {int(remaining)} seconds")
        print(f"Attempts left: {attempts}")

        if not hint_used:
            ask = input("Need a hint? (y/n): ").lower()
            if ask == "y":
                print(f"💡 HINT: One digit in the code is {random.choice(secret_code)}")
                hint_used = True

        try:
            user_input = input("Enter a 5-digit code: ")
            if len(user_input) != 5 or not user_input.isdigit():
                raise ValueError("Input must be exactly 5 digits.")
            guess = [int(d) for d in user_input]
        except ValueError as error:
            print("⚠️ Error:", error)
            continue

        correct, wrong = evaluate_guess(secret_code, guess)

        print(f"✔ Correct & in correct place: {correct}")
        print(f"➖ Correct but wrong place: {wrong}\n")

        if correct == 5 :
            end_time = time.time()
            total_time = int(end_time - start_time)
            print("🎉 You cracked the HARD code!")
            print("Secret:", secret_code)
            print(f"⏱ Time taken: {total_time} seconds")
            print(get_time_comment(total_time))
            return

        attempts -= 1

    print("❌ Out of attempts!")
    print("The secret code was:", secret_code)


def extreme_mode():
    start_time = time.time()
    print("💀 WELCOME TO THE EXTREME MODE Guess the 6-digits code (15 attempts, 180s timer, NO HINTS)")
    print("Guess the 6-digits code (8 attempts, 45s timer, NO HINTS)")
    secret_code = random.sample(range(10), 6)
    attempts = 15
    time_limit = 180

    while attempts > 0:
        remaining = time_limit - (time.time() - start_time)

        if remaining <= 0:
            print("\n⏳ TIME'S UP! You lost!")
            print("The secret code was:", secret_code)
            return

        print(f"⏰ Time left: {int(remaining)} seconds")
        print(f"Attempts left: {attempts}")

        try:
            user_input = input("Enter a 6-digit code: ")
            if len(user_input) != 6 or not user_input.isdigit():
                raise ValueError("Input must be exactly 6 digits.")
            guess = [int(d) for d in user_input]
        except ValueError as error:
            print("⚠️ Error:", error)
            continue

        correct, wrong = evaluate_guess(secret_code, guess)

        print(f"✔ Correct & in correct place: {correct}")
        print(f"➖ Correct but wrong place: {wrong}\n")

        if correct == 6:
            end_time = time.time()
            total_time = int(end_time - start_time)
            print("🏆 You CRUSHED the SUPER HARD mode!")
            print("Secret:", secret_code)
            print(f"⏱ Time taken: {total_time} seconds")
            print(get_time_comment(total_time))
            return


        attempts -= 1

    print("❌ Out of attempts!")
    print("The super hard code was:", secret_code)


def code_menu():
    print("====================================")
    print("      🔐 CODE GUESSING GAME 🔐")
    print("====================================")
    print(" Welcome to the CODE GUESSING GAME ")
    print("Choose a mode:")
    print("1. REGULAR (4 digits)")
    print("2. HARD (5 digits, timer + hint)")
    print("3. EXTREME (6 digits, timer, NO hints)")

    while True:
        try:
            choice = input("Enter 1, 2 or 3: ")
            if choice not in ["1", "2", "3"]:
                raise ValueError("Choice must be 1, 2, or 3.")
        except ValueError as error:
            print("⚠️ Error:", error)
            continue

        if choice == "1":
            regular_mode()
        elif choice == "2":
            hard_mode()
        elif choice == "3":
            extreme_mode()

        break



# Hangman ( Word ) Game :
    #Made by : Christelle Akiki 
    #file number : 61 219
    #section : english 


WORDS = {
    "easy": {
        "sunflower": "A tall, bright yellow flower",
        "cupcake": "A small sweet dessert",
        "banana": "A yellow fruit with a peel",
        "chicken": "A funny farm animal",
        "butterfly": "A colorful flying insect",
    },
    "medium": {
        "rainbow": "A colorful arc in the sky",
        "puzzle": "Something you must solve",
        "magic": "Something mysterious happens",
        "castle": "A big stone building",
        "forest": "A place full of trees",
    },
    "hard": {
        "galaxy": "A huge collection of stars",
        "nebula": "A colorful space cloud",
        "ocean": "A huge body of water",
    }
}


HANGMAN_STAGES = [
    """
     -----
     |   |
         |
         |
         |
         |
    =========""",
    """
     -----
     |   |
     O   |
         |
         |
         |
    =========""",
    """
     -----
     |   |
     O   |
     |   |
         |
         |
    =========""",
    """
     -----
     |   |
     O   |
    /|   |
         |
         |
    =========""",
    """
     -----
     |   |
     O   |
    /|\\  |
         |
         |
    =========""",
    """
     -----
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========""",
    """
     -----
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    ========="""
]


def choose_word():
    while True:
        difficulty = input("Choose difficulty (easy/medium/hard): ").lower()
        if difficulty in WORDS:
            break
        else:
            print("Invalid difficulty. Please choose easy, medium, or hard.")
    
    word, hint = random.choice(list(WORDS[difficulty].items()))
    return word, hint


def display_progress(word, guessed):
    display = [letter if letter in guessed else "_" for letter in word]
    print("Word:", " ".join(display))
    return display


def guess_letter(guessed_letters):
    while True:
        try:
            guess = input("Guess a letter: ").lower()
            if len(guess) != 1 or not guess.isalpha():
                raise ValueError("Please enter a single letter from A-Z.")
            if guess in guessed_letters:
                print("You already guessed that letter!\n Try another one!")
                continue
            return guess
        except ValueError as Error:
            print(f"{Error}")


def play_round():
    word, hint = choose_word()
    guessed = []     
    attempts_left = 6 
    print("\n--- New Round Started! ---")
    print(f"Hint: {hint}")   

    while attempts_left > 0:
        current_state = display_progress(word, guessed)
        if "_" not in current_state:
            print(f"🎉You guessed the word!🎉 {word}")
            return True
        
        stage_index = 6 - attempts_left
        print(HANGMAN_STAGES[stage_index])
        print(f"Attempts left: {attempts_left}")
        letter = guess_letter(guessed)
        guessed.append(letter)

        if letter in word:
            print("✔️Correct!✔️")
        else:
            print("⚠️Wrong guess!⚠️")
            attempts_left -= 1

    if attempts_left == 0:
        print(HANGMAN_STAGES[6])
        print(f"💀Game Over!💀 The word was: {word}")
        return False


def hangmanMenu():
    print("Welcome to Hangman!")
    score = 0
    while True:
        if play_round():
            score += 1
        print(f"Current score: {score}")
        replay = input("Do you want to play again? (y/n): ").lower()
        if replay != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()