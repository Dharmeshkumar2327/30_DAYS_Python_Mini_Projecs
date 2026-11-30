"""
Dice Rolling Race - a 2-player terminal game in Python.

Rules:
- Players take turns rolling a six-sided die.
- The rolled number is added to the player's score.
- Rolling a 6 gives the player a bonus roll.
- The first player to reach the target score wins.
"""

import random
import time

TARGET_SCORE = 50

# Index 0 is unused so that the dice value matches its list index.
DICE_ART = [
    None,
    ["+-------+", "|       |", "|   o   |", "|       |", "+-------+"],
    ["+-------+", "| o     |", "|       |", "|     o |", "+-------+"],
    ["+-------+", "| o     |", "|   o   |", "|     o |", "+-------+"],
    ["+-------+", "| o   o |", "|       |", "| o   o |", "+-------+"],
    ["+-------+", "| o   o |", "|   o   |", "| o   o |", "+-------+"],
    ["+-------+", "| o   o |", "| o   o |", "| o   o |", "+-------+"],
]


def show_banner():
    print("=" * 44)
    print("        🎲  DICE ROLLING RACE  🎲")
    print("=" * 44)
    print(f" First to reach {TARGET_SCORE} points wins!")
    print(" Roll a 6 and you get a BONUS turn.")
    print("=" * 44)


def get_player_name(number):
    """Ask for a player's name; use a default if left blank."""
    name = input(f"Enter name for Player {number}: ").strip()
    return name or f"Player {number}"


def roll_dice():
    """Return a random number from 1 to 6."""
    return random.randint(1, 6)


def show_dice(value):
    """Print ASCII art for a dice value."""
    for line in DICE_ART[value]:
        print("   " + line)


def progress_bar(score):
    """Return a text bar showing progress toward the target score."""
    width = 20
    filled = min(score, TARGET_SCORE) * width // TARGET_SCORE
    return "[" + "#" * filled + "-" * (width - filled) + "]"


def show_scoreboard(names, scores):
    """Print the current scores for both players."""
    print("\\n------------- SCOREBOARD -------------")
    for i in range(len(names)):
        print(f" {names[i]:<12} {scores[i]:>3}  {progress_bar(scores[i])}")
    print("--------------------------------------\\n")


def play_turn(name, score):
    """Play one full turn, including bonus rolls; return the new score."""
    while True:
        input(f"{name}, press Enter to roll the dice...")
        value = roll_dice()
        time.sleep(0.3)
        show_dice(value)
        score += value
        print(f"   {name} rolled a {value}!  Total: {score}")

        if score >= TARGET_SCORE:
            return score

        if value == 6:
            print("   ⭐ Rolled a 6 - BONUS turn! ⭐")
        else:
            return score


def play_game():
    """Run one complete game."""
    show_banner()
    names = [get_player_name(1), get_player_name(2)]
    scores = [0, 0]
    turns_count = 0
    current = 0

    print(f"\\n{names[0]} vs {names[1]} - let the race begin!\\n")

    while True:
        print(f">>> {names[current]}'s turn")
        scores[current] = play_turn(names[current], scores[current])
        turns_count += 1
        show_scoreboard(names, scores)

        if scores[current] >= TARGET_SCORE:
            print("*" * 44)
            print(f"  🏆  {names[current]} WINS with {scores[current]} points!  🏆")
            print(f"  Game finished in {turns_count} turns.")
            print("*" * 44)
            break

        current = 1 - current


def main():
    """Offer replay after each completed game."""
    while True:
        play_game()
        again = input("\\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing! 👋")
            break
        print()


if __name__ == "__main__":
    main()
