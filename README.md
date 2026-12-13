# Hangman Game

A small command-line Hangman game and personal Python learning project. The game chooses a word from a JSON word list and gives the player a limited number of incorrect guesses to reveal it.

## Features

- Random word selection from `data.json`
- Text-based hangman drawings stored in `hangman.json`
- Case-insensitive, single-letter guesses
- Feedback for invalid and repeated guesses
- Option to play another round after winning or losing

## Requirements

- Python 3.14 or newer, as specified in `pyproject.toml`
- No third-party runtime dependencies
- [uv](https://docs.astral.sh/uv/) is optional for managing the project environment

## Run the game

From the project directory, run:

```bash
python3 main.py
```

With uv, create/synchronize the project environment and run the same game:

```bash
uv sync
uv run python main.py
```

Run the command from the project directory so the game can read its JSON data files.

## Project structure

```text
.
├── data.json                 # Word list used by the game
├── hangman.json              # Hangman drawing stages
├── main.py                   # Command-line game implementation
├── pyproject.toml            # Project metadata and Python requirement
├── src/
│   └── hangman_game/
│       └── __init__.py       # Package entry point
└── uv.lock                   # Locked project dependencies
```

## Learning objectives

This project is an opportunity to practice Python fundamentals, including classes, loops, conditionals, input validation, lists and strings, random selection, JSON file handling, and command-line interaction.

## AI assistance

The available project history does not establish whether AI assistance was used to develop the game. Accordingly, this README does not claim that the project was developed without AI assistance.

## License

This project is released under the [Unlicense](LICENSE).
