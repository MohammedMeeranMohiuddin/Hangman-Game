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

## Build the macOS app

On macOS, install the locked build dependencies and create a standalone `Hangman.app`:

```bash
uv sync --locked
bash packaging/macos/build_app.sh
```

The app and PyInstaller intermediates are written outside the source tree to `../Hangman-v1.0.0-macos-build/`. To choose another output directory, pass it as the script's first argument. The app opens the bundled console game in Terminal; Python is bundled, and the launcher starts the game from the directory containing both JSON data files.

The app is built for the architecture of the Python interpreter in `.venv` (Apple Silicon for this build). It is ad-hoc signed, not notarized; a public distribution may require a Developer ID signature and notarization to avoid Gatekeeper warnings.

## Project structure

```text
.
├── data.json                 # Word list used by the game
├── hangman.json              # Hangman drawing stages
├── main.py                   # Command-line game implementation
├── packaging/
│   └── macos/
│       ├── build_app.sh      # Reproducible macOS app build
│       └── TerminalLauncher.applescript
├── pyproject.toml            # Project metadata and Python requirement
├── src/
│   └── hangman_game/
│       └── __init__.py       # Package entry point
└── uv.lock                   # Locked project dependencies
```

## Learning objectives

This project is an opportunity to practice Python fundamentals, including classes, loops, conditionals, input validation, lists and strings, random selection, JSON file handling, and command-line interaction.

## AI assistance

The available project is made without AI.

## License

This project is released under the [Unlicense](LICENSE).
