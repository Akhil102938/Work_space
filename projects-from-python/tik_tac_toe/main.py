"""Entry point for the Tik Tak Toe game."""

from board import Board
from game import Game


def main():
    while True:
        board = Board()
        game = Game(board)
        game.play()

        if not game.play_again():
            print("Thanks for playing! Goodbye.")
            break


if __name__ == "__main__":
    main()