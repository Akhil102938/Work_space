"""Board module for the Tic-Tac-Toe game."""


class Board:
    """Represents the 3x3 Tic-Tac-Toe board."""

    def __init__(self):
        self.grid = [[" " for _ in range(3)] for _ in range(3)]

    def display(self):
        """Print the current board to the console."""
        print()
        for i, row in enumerate(self.grid):
            print(" " + " | ".join(row) + " ")
            if i < 2:
                print("---+---+---")
        print()

    def is_cell_empty(self, row, col):
        """Return True if the cell at (row, col) is empty."""
        return self.grid[row][col] == " "

    def place_mark(self, row, col, mark):
        """Place a mark at (row, col) if the cell is empty."""
        if not self.is_cell_empty(row, col):
            return False
        self.grid[row][col] = mark
        return True

    def check_winner(self, mark):
        """Return True if the given mark has won."""
        # Check rows
        for row in self.grid:
            if all(cell == mark for cell in row):
                return True

        # Check columns
        for col in range(3):
            if all(self.grid[row][col] == mark for row in range(3)):
                return True

        # Check diagonals
        if all(self.grid[i][i] == mark for i in range(3)):
            return True
        if all(self.grid[i][2 - i] == mark for i in range(3)):
            return True

        return False

    def is_full(self):
        """Return True if every cell on the board is occupied."""
        return all(cell != " " for row in self.grid for cell in row)

    def reset(self):
        """Reset the board to an empty state."""
        self.grid = [[" " for _ in range(3)] for _ in range(3)]