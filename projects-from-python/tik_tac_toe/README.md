# Tik Tak Toe Game

A simple command-line Tic-Tac-Toe game written in Python.

## Features
- Two-player mode on the same console
- Input validation
- Win/draw detection
- Play again option

## Project Structure
```
tik_tac_toe/
├── board.py      # Board logic (grid, moves, win/draw check)
├── game.py       # Game loop and player management
├── main.py       # Entry point
├── README.md     # Project documentation
└── .gitignore    # Git ignore rules
```

## How to Run
1. Make sure you have Python installed (Python 3.x).
2. Open a terminal in this folder.
3. Run:

```bash
python main.py
```

## Controls
- Enter a number from **1–9** to place your mark in the corresponding cell:

```
 1 | 2 | 3 
---+---+---
 4 | 5 | 6 
---+---+---
 7 | 8 | 9 
```

## Initialize Git and Push
```bash
cd tik_tac_toe
git init
git add .
git commit -m "Initial commit: Tic-Tac-Toe game"
git branch -M main
git remote add origin <YOUR_REPOSITORY_URL>
git push -u origin main
```

Replace `<YOUR_REPOSITORY_URL>` with the URL of your GitHub/GitLab/Bitbucket repository.