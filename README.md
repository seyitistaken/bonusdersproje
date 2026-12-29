# Zip Puzzle (EE 103 bonus project)

Draw one path that starts at 1, visits the numbers in order, ends on the last
number and fills every cell exactly once. 10 levels, 4x4 up to 8x8.

## Run

Requires Python 3.9+.

    pip install -r requirements.txt    # or: pip install pygame-ce
    python main.py
    python test_logic.py               # runs the tests

## Controls

| Input | Action |
|---|---|
| Click or drag | Extend the path |
| Move back one cell / Backspace | Undo |
| R | Restart level |
| H | Hint (one correct step) |
| Left / Right arrows | Change level |

## Files

- `logic.py`: game rules in plain Python (no pygame)
- `main.py`: pygame interface
- `levels.py`: generated levels, each checked to have exactly one solution
- `test_logic.py`: assert-based tests

## AI tool used

Claude (Anthropic), in the Claude chat app. It wrote the code, tests and levels.

Example prompts:

1. "Bu benim bonus ders projem pdfi oku ve yapabileceğinin en iyisini yap."
   (with the assignment PDF attached; "Read this bonus course project and do your best.")
2. A screenshot of the `pip install pygame` error on Python 3.15 (this led to using pygame-ce).
3. "Oyunu nasıl deneyeceğim" ("How do I try the game?")
