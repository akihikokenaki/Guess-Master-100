import os
import random

# make sure score.txt exists
if not os.path.exists("score.txt"):
    with open("score.txt", "w") as f:
        f.write("")

# Boys
boy_congrats_lines = [
    "Boom! You cracked it in record time—are you secretly a mind reader?",
    "That brain of yours should be illegal—it’s too powerful!",
    "Bullseye! You guessed it faster than my Wi-Fi connects!",
    "Winner winner, chicken dinner! And you didn’t even need 5 tries!",
    "Bro, NASA just called—they want their supercomputer back!",
    "Detective mode activated… and case closed!",
    "Wizard vibes! You must’ve rolled a natural 20 in real life.",
    "Flex alert! Only legends guess this quick.",
    "Careful, if you keep this up, Google might hire you as their new search engine.",
    "All hail the Guessing King—ruler of random numbers!"
]
boy_error_lines = [
    "Bro… the number is between 1 and 100, not infinity!",
    "That guess just escaped Earth’s atmosphere—try something smaller.",
    "You’re aiming way too high, NASA rocket scientist.",
    "That number is bigger than my hopes and dreams.",
    "Easy there, cowboy! The limit is 100, not the population of ants on Earth.",
    "Whoa, that guess just broke my calculator.",
    "Over 100? What are you trying to do, impress Google’s servers?",
    "That number is so big, it has its own postal code.",
    "Relax, you’re not bidding on eBay. Keep it under 100.",
    "That’s not a guess, that’s a whole new universe."
]

# Girls
girl_error_lines = [
    "Sweetie, the number is between 1 and 100—not on Mars!",
    "Whoa there, that guess is bigger than my online shopping cart.",
    "Careful girl, you’re aiming way too high!",
    "Oops! That number is too tiny—even smaller than my patience.",
    "That’s not a guess, that’s a whole fairy tale.",
    "Girl, keep it between 1 and 100—you got this!",
    "That guess just broke my imaginary calculator.",
    "Relax, this isn’t the lottery—pick something under 100.",
    "Way off! Even my cat could’ve guessed better.",
    "Oopsie! That number is so wild it should be in a fantasy novel."
]
girl_congrats_lines = [
    "Yasss queen! You nailed it!",
    "Periodt! Guessed like a true legend.",
    "Big brain energy—you cracked the code!",
    "Slayyy! That was faster than my Wi-Fi.",
    "Okay genius, calm down, you’re making it look easy!",
    "Crowned Guessing Queen—long may you reign!",
    "Girlie, you’ve got psychic powers, admit it.",
    "That was flawless—teach me your ways!",
    "You guessed it, and you still look fabulous doing it.",
    "Mic drop moment. You win!"
]

def show_leaderboard():
    scores = []
    if not os.path.exists("score.txt"):
        print("\n🏆 Leaderboard 🏆")
        print("No scores yet — be the first to play!\n")
        return

    with open("score.txt", "r") as f:
        for line in f:
            if ":" in line:
                parts = line.strip().split(":")
                pname = parts[0].strip()
                try:
                    ptries = int(parts[1].replace("tries", "").strip())
                    scores.append((pname, ptries))
                except ValueError:
                    continue  # skip bad lines

    scores.sort(key=lambda x: x[1])  # sort by tries
    print("\n🏆 Leaderboard 🏆")
    for rank, (pname, ptries) in enumerate(scores, start=1):
        print(f"{rank}. {pname} — {ptries} tries")

def safe_input_number(prompt, low=None, high=None):
    """Get a valid integer input from user, with optional bounds"""
    while True:
        val = input(prompt)
        if not val.isdigit():
            print("❌ Please enter a valid number.")
            continue
        val = int(val)
        if low is not None and val < low:
            print(f"❌ Number must be at least {low}.")
            continue
        if high is not None and val > high:
            print(f"❌ Number must be at most {high}.")
            continue
        return val

# Main loop
start = True
while start:
    name = input("Hey there! Can I get your name?: ")
    gender = input("Quick question: guy or girl? ")

    if gender.upper() == "GUY":
        boy_playing = True
        lower = safe_input_number("Yo bro, what’s the *lowest* number you want me to guess from? ", 1)
        upper = safe_input_number("And what’s the *highest* number you’re daring me with? ", lower + 1)

        x = random.randint(lower, upper)
        tries = 0  # reset at start

        while boy_playing:
            guess = safe_input_number("Think you’re smart? Guess the number: ", lower, upper)
            tries += 1

            if guess > x:
                num = guess - x
                print("Bro Your Too High!" if num > 20 else "Bro Your close!")
            elif guess < x:
                num = x - guess
                print("Bro Your Too Low!" if num > 20 else "Bro Your close!")
            else:
                # Correct guess
                with open("score.txt", "a") as f:
                    f.write(f"{name}: {tries} tries\n")

                if tries < 5:
                    print(random.choice(boy_congrats_lines))
                else:
                    print(f"🎉 Congratulations Bro! You guessed the number in {tries} attempts")

                again = input("Want to play again bro? (Y/N) ")
                if again.upper() == "Y":
                    tries = 0
                    x = random.randint(lower, upper)
                    continue
                elif again.upper() == "N":
                    show_leaderboard()
                    boy_playing = False
                    start = False
                    break

    elif gender.upper() == "GIRL":
        girl_playing = True
        lower = safe_input_number("Alright girlie, set the vibe—what’s the *smallest* number I should use? ", 1)
        upper = safe_input_number("Now spill it, what’s the *biggest* number for the challenge? ", lower + 1)

        x = random.randint(lower, upper)
        tries = 0  # reset at start

        while girl_playing:
            guess = safe_input_number("Okay girlie, take your shot! Guess the magic number: ", lower, upper)
            tries += 1

            if guess > x:
                num = guess - x
                print("Girlie Your Too High!" if num > 20 else "Girlie Your close!")
            elif guess < x:
                num = x - guess
                print("Girlie Your Too Low!" if num > 20 else "Girlie Your close!")
            else:
                # Correct guess
                with open("score.txt", "a") as f:
                    f.write(f"{name}: {tries} tries\n")

                if tries < 5:
                    print(random.choice(girl_congrats_lines))
                else:
                    print(f"🎉 Congratulations girlie! You guessed the number in {tries} attempts")

                again = input("Want to play again girlie? (Y/N) ")
                if again.upper() == "Y":
                    tries = 0
                    x = random.randint(lower, upper)
                    continue
                elif again.upper() == "N":
                    show_leaderboard()
                    girl_playing = False
                    start = False
                    break
