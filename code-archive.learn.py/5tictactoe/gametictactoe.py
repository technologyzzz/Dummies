import random
# corrected import syntax assuming 'playetictactoe.py' contains HumanPlayer and RandomComputerPlayer
from playertictactoe import HumanPlayer, RandomComputerPlayer
import time # importing time module, useful for pausing the game visually later

class TicTacToe:
    """
    represents the Tic-Tac-Toe game board and handles game logic.
    """
    def __init__ (self):
        # initialize the 3x3 board using a single list, ' ' represents empty square
        self.board = [' ' for _ in range(9)]
        # keep track of the winner (X or O)
        self.current_winner = None

    def print_board(self):
        """
        prints the current state of the Tic-Tac-Toe board.
        """
        # this is just getting the rows from the single list board
        for row in [self.board[i*3:(i+1)*3] for i in range(3)]:
            # print each row with separators
            print('| ' + ' | '.join(row) + ' |')

    @staticmethod
    def print_board_nums():
        """
        prints a numbered guide board showing which number corresponds to which square.
        """
        # 0 | 1 | 2 | etc (tells us what number corresponds to what box)
        number_board = [[str(i) for i in range(j*3, (j+1)*3)] for j in range(3)]
        # print each row of the numbered board with separators
        for row in number_board:
            print('| ' + ' | '.join(row) + ' |')

    def available_moves(self):
        """
        returns a list of indices of the empty squares on the board.
        """
        # using list comprehension to find indices where the spot is ' '
        return [i for i, spot in enumerate(self.board) if spot == ' ']

    def empty_squares(self):
        """
        checks if there are any empty squares left on the board.

        returns:
            bool: true if there is at least one empty square, false otherwise.
        """
        # check if the count of empty squares (' ') is greater than 0
        return self.board.count(' ') > 0

    def num_empty_squares(self):
        """
        returns the number of empty squares remaining on the board.
        """
        # counts how many times ' ' appears in the board list
        return self.board.count(' ')

    def make_move(self, square, letter):
        """
        attempts to make a move on the board at the given square.

        args:
            square (int): the index of the square (0-8).
            letter (str): the player's letter ('X' or 'O').

        returns:
            bool: true if the move was valid and made, false otherwise.
        """
        # if the square is currently empty
        if self.board[square] == ' ':
            # make the move (assign the square to the letter)
            self.board[square] = letter
            # check if this move results in a win
            if self.winner(square, letter):
                # if there's a winner, set the current_winner attribute
                self.current_winner = letter
            # return true because the move was valid and made
            return True
        # if the square was not empty, the move is invalid
        return False

    def winner(self, square, letter):
        """
        checks if the last move made resulted in a win.
        checks the row, column, and diagonals relevant to the last move.

        args:
            square (int): the index of the last move made.
            letter (str): the letter of the player who made the last move.

        returns:
            bool: true if the last move resulted in a win, false otherwise.
        """
        # winner if 3 in a row anywhere.. we have to check all of these relevant to the square!

        # first let's check the row
        row_ind = square // 3 # get the row index (0, 1, or 2)
        row = self.board[row_ind*3 : (row_ind + 1) *3] # slice the board list to get the elements in this row
        # check if all elements in the row are the same as the letter
        if all([spot == letter for spot in row]):
            return True

        # check column
        col_ind = square % 3 # get the column index (0, 1, or 2)
        # create a list of elements in this column
        column = [self.board[col_ind + i*3] for i in range (3)] # correct column index calculation (col_ind + 0, col_ind + 3, col_ind + 6)
        # check if all elements in the column are the same as the letter
        if all([spot == letter for spot in column]):
            return True

        # check diagonals
        # but only if the square is on a diagonal (indices 0, 2, 4, 6, 8)
        # these are the only moves possible to win a diagonal
        if square % 2 == 0:
            # check the main diagonal (top-left to bottom-right)
            diagonal1 = [self.board[i] for i in [ 0, 4, 8]] # indices for the first diagonal
            # check if all elements are the same as the letter
            if all([spot == letter for spot in diagonal1]):
                return True
            # check the anti-diagonal (top-right to bottom-left)
            diagonal2 = [self.board[i] for i in [ 2, 4, 6]] # indices for the second diagonal
            # check if all elements are the same as the letter
            if all([spot == letter for spot in diagonal2]):
                return True

        # if none of the win conditions are met for this last move
        return False


def play(game, x_player, o_player, print_game=True): # Corrected parameter name
    """
    runs a single game of Tic-Tac-Toe between two players.

    args:
        game (TicTacToe): an instance of the TicTacToe game board.
        x_player (Player): the player object for 'X'.
        o_player (Player): the player object for 'O'.
        print_game (bool): whether to print the game board and messages (default is True).

    returns:
        str or None: the letter of the winner ('X' or 'O') if there is one, None for a tie.
    """
    # return the winner of the game (the letter) or None for a tie

    # print the numbered board at the start of the game
    if print_game:
        game.print_board_nums()

    letter = 'X' # starting letter (player)

    # iterate while there are empty squares AND no winner yet
    # (we don't have to worry about winner because we'll just return that)
    while game.empty_squares() and game.current_winner is None: # Corrected loop condition
        # get the move from the appropriate player
        # use the correct player object based on whose turn it is
        if letter == 'O': # Corrected from '0' to 'O'
            square = o_player.get_move(game) # Corrected syntax from o_player,get_move
        else: # means letter is 'X'
            square = x_player.get_move(game)

        # if the move is valid, then make the move and process
        if game.make_move(square, letter):

            # if printing is enabled, display the move and the board
            if print_game:
                # corrected f-string syntax
                print(f'{letter} makes a move to square {square}') # Corrected f-string
                game.print_board()
                print('') # just empty line for spacing
                # add a small pause to make the game more visually paced (optional)
                # time.sleep(0.8) # Uncomment if you import time and want a pause


            # check if the move resulted in a winner
            if game.current_winner:
                # if there's a winner, print the win message if printing is enabled
                if print_game:
                    print(letter + ' wins!')
                # return the winner's letter
                return letter

            # if there's no winner yet, alternate letters for the next turn
            letter = 'O' if letter == 'X' else 'X' # Corrected from '0' to 'O'
            # commented out old alternation logic (ternary operator is more concise)
            # if letter == 'X':
            #     letter = 'O' # Corrected from '0'
            # else:
            #     letter = 'X'

    # --- Code executed when the main loop condition is no longer true ---
    # the loop stops when either there are no empty squares OR there is a winner

    # if the loop finished and there is no winner, it's a tie
    if game.current_winner is None:
        if print_game:
             print("it's a tie!") # Corrected printing of the tie message
        # return None for a tie (already the default if no explicit return before)
        return None # Explicitly return None for clarity

    # if the loop finished because there is a winner (this case is already handled by 'return letter' inside the loop)
    # we don't need an explicit else block here as the return inside the loop already happened


if __name__ == '__main__':
    # Example usage:
    # Create player objects (HumanPlayer and RandomComputerPlayer need to be defined in player.py)
    x_player = HumanPlayer('X')
    # Corrected variable name and letter 'O' instead of '0'
    o_player = RandomComputerPlayer('O')
    # Create a game instance
    t = TicTacToe()
    # Play the game with the created players and game instance
    play(t, x_player, o_player, print_game=True)