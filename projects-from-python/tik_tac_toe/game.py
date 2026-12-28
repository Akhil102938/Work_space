"""Game module that manages Tic-Tac-Toe gameplay."""


class Game:
    """Controls turns, input validation, and win/draw detection."""

    WINNING_LINES = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
        (0, 4, 8), (2, 4, 6),             # diagonals
    ]

    def __init__(self, board, player1_name="Player 1", player2_name="Player 2"):
        self.board = board
        self.players = [
            {"name": player1_name, "mark": "X"},
            {"name": player2_name, "mark": "O"},
        ]
        self.current_player_index = 0

    def current_player(self):
        return self.players[self.current_player_index]

    def switch_player(self):
        self.current_player_index = 1 - self.current_player_index

    def position_to_coords(self, position):
        """Convert a 1–9 position to (row, col)."""
        position -= 1
        return divmod(position, 3)

    def play_turn(self):
        """Handle a single turn: prompt, validate, place mark."""
        player = self.current_player()
        mark = player["mark"]

        while True:
            try:
                choice = int(input(f"{player['name']} ({mark}), enter position (1-9): "))
                if choice < 1 or choice > 9:
                    print("Please enter a number between 1 and 9.")
                    continue
            except ValueError:
                print("Invalid input. Please enter a number between 1 and 9.")
                continue

            row, col = self.position_to_coords(choice)
            if not self.board.is_cell_empty(row, col):
                print("That cell is already taken. Choose another.")
                continue

            self.board.place_mark(row, col, mark)
            break

    def check_win(self, mark):
        """Return True if mark has won using predefined winning lines."""
        flat = [cell for row in self.board.grid for cell in row]
        return any(all(flat[i] == mark for i in line) for line in self.WINNING_LINES)

    def play(self):
        """Main game loop."""
        print("Welcome to Tik Tak Toe!")
        self.board.display()

        while True:
            self.play_turn()
            self.board.display()
            player = self.current_player()

            if self.check_win(player["mark"]):
                print(f"Congratulations {player['name']}! You win!")
                break

            if self.board.is_full():
                print("It's a draw!")
                break

            self.switch_player()

    def play_again(self):
        """Ask players if they want another round."""
        answer = input("Play again? (y/n): ").strip().lower()
        return answer.startswith("y")