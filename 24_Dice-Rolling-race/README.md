# 🎲 Dice Rolling Race

A simple two-player dice game that runs in the terminal. Players take turns rolling a six-sided die and try to reach **50 points** before the other player.

## Game rules

1. Two players enter their names.
2. Players take turns rolling a six-sided die.
3. The number rolled is added to the active player's score.
4. Rolling a **6** gives that player a bonus roll.
5. The first player to reach or exceed **50 points** wins.
6. Players can start another game after a match finishes.

## Features

- Two-player turn-based gameplay
- Random dice rolls
- ASCII dice illustrations
- Bonus turn when a player rolls a 6
- Scoreboard with progress bars
- Replay option

## Requirements

- Python 3.8 or later
- No third-party Python packages are required. The game uses only Python's standard library.

## Run locally

1. Clone the repository:

   ```bash
   git clone https://github.com/YOUR-USERNAME/dice-rolling-race.git
   ```

2. Open the project directory:

   ```bash
   cd dice-rolling-race
   ```

3. Run the game:

   ```bash
   python dice_race.py
   ```

   On some systems, use:

   ```bash
   python3 dice_race.py
   ```

## Project structure

```text
dice-rolling-race/
├── dice_race.py
├── tests/
│   └── test_dice_race.py
├── README.md
├── requirements.txt
├── .gitignore
└── LICENSE
```

## Concepts demonstrated

- Variables and constants
- User input and output
- Conditional statements (`if` / `else`)
- `while` loops and `for` loops
- Lists
- Functions
- Python's `random` and `time` modules

## Run tests

The project includes basic unit tests using Python's built-in `unittest` framework:

```bash
python -m unittest discover -s tests -v
```

## Possible improvements

- Let players choose the target score.
- Add a one-player mode against the computer.
- Save match results to a file.
- Add a graphical interface using Tkinter or Pygame.

## License

This project is provided under the MIT License. See [LICENSE](LICENSE).
