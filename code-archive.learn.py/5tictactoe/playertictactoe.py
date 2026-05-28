# removed unused import math
import random
# assuming gametictactoe.py is in the same directory and defines the TicTacToe class

class Player:
    """
    base class for Tic-Tac-Toe players.
    defines the basic structure that all player types should follow.
    """
    def __init__(self, letter):
        # letter is the player's symbol (e.g., 'X' or 'O')
        self.letter = letter

    # we want all players to have a method to get their next move given a game state
    def get_move(self, game):
        """
        gets the next move from the player based on the current game state.
        this method should be implemented by subclasses.

        args:
            game (TicTacToe): the current game instance.
        """
        pass # this is a placeholder, concrete implementation is in subclasses

class RandomComputerPlayer(Player):
    """
    represents a computer player that chooses moves randomly from available squares.
    inherits from the Player base class.
    """
    def __init__(self, letter):
        # call the parent class constructor
        super().__init__(letter)

    # corrected method name from get__move to get_move
    def get_move(self, game):
        """
        gets a random valid move from the available squares on the board.

        args:
            game (TicTacToe): the current game instance.

        returns:
            int: the index of the randomly chosen available square.
        """
        # get a random valid spot for our next move
        # game.available_moves() returns a list of valid indices
        square = random.choice(game.available_moves())
        return square

class HumanPlayer(Player):
    """
    represents a human player who inputs their moves via the console.
    inherits from the Player base class.
    """
    def __init__(self, letter):
        # call the parent class constructor
        super().__init__(letter)

    def get_move(self, game):
        """
        gets the user's move input via the console and validates it.
        ensures the input is a number, within the board range (0-8),
        and corresponds to an available square.

        args:
            game (TicTacToe): the current game instance.

        returns:
            int: the validated index of the square the user wants to move to.
        """
        valid_square = False # flag to control the input validation loop
        val = None # variable to store the validated integer input

        # loop to keep asking for input until a valid and available square is entered
        while not valid_square:
            # prompt the user for their move
            square = input(f"{self.letter}'s turn. Input move (0-8): ") # improved prompt using f-string

            try:
                # try to convert the input string to an integer
                val = int(square)

                # check if the integer is within the valid board index range (0-8)
                if 0 <= val <= 8:
                    # check if the chosen square index is available (empty) on the board
                    if val in game.available_moves():
                        # if all checks pass, the input is valid
                        valid_square = True # set the flag to exit the loop
                    else:
                        # input is an integer in range, but the square is not available
                        print('square is not available. try again.') # specific message
                else:
                     # input is an integer but outside the 0-8 range
                     print('invalid square index (0-8). try again.') # specific message
            except ValueError:
                # catch the error if the input string cannot be converted to an integer
                print('invalid input (must be a number). try again.') # specific message

        # after the loop, val contains the validated index of the chosen square
        return val

# Note: this file typically only contains class definitions.
# The code to create players and start the game is usually in the main game file (gametictactoe.py)
# Example of how you might create players if running this file directly for testing:
# from gametictactoe import TicTacToe # You would need to import the game class
# game_instance = TicTacToe() # Create a dummy game instance for testing get_move
# human_player = HumanPlayer('X')
# random_player = RandomComputerPlayer('O')
# move = human_player.get_move(game_instance) # Example of getting a move
# print(f"Human player chose square: {move}")