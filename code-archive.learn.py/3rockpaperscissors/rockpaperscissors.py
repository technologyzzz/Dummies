import random

def is_win(player, opponent):
    """
    determines if the player wins against the opponent.

    args:
        player: the player's choice ('r', 'p', or 's').
        opponent: the opponent's choice ('r', 'p', or 's').

    returns:
        bool: true if the player wins, false otherwise.
    """
    # returns true if the player wins against the opponent
    # rules: rock(r) > scissors(s), scissors(s) > paper(p), paper(p) > rock(r)
    if (player == 'r' and opponent == 's') or \
       (player == 's' and opponent == 'p') or \
       (player == 'p' and opponent == 'r'):
        return True
    else:
        # returns false if the player does not win
        return False

def play_rps(): # Renamed from 'play' for clarity if combined with other game codes
    """
    runs a single round of the rock paper scissors game.
    gets user input, generates computer choice, displays result.
    """
    # map to match choices with visual emojis
    emoji_map = {'r': '🪨', 'p': '📃', 's': '✂️'}

    # loop to get valid input from the user
    while True:
        user = input("what's your choice? 'r' for rock, 'p' for paper, 's' for scrissors\n").lower() # get input and immediately convert it to lowercase
        if user in ['r', 'p', 's']: # check if user input is valid
            break # exit the input loop if valid
        else:
            print("invalid input. please enter 'r', 'p', or 's'.") # error message if input is invalid

    # computer makes a random choice
    computer = random.choice(['r', 'p', 's'])

    # --- displaying the computer's choice with emoji ---
    print(f"{emoji_map[computer]}") # print emoji according to the computer's choice
    # --------------------------------------------------------------

    # check game result and print directly
    if user == computer:
        print('it\'s a tie!')
    elif is_win(user, computer): # calling the is_win function
        print('you won!😁')
    else:
        print('you lost!😰')

# --- main function to run multiple rounds of rock paper scissors ---
def main_rock_paper_scissors():
    """
    runs multiple rounds of the rock paper scissors game until the user chooses to stop.
    """
    # initialization to run the game at least once
    play_again = 'y'

    # main loop to control multiple rounds
    while play_again == 'y':
        # call the play_rps() function to run a single round
        play_rps()

        # after a round is finished, ask the user if they want to play again
        # use an inner loop to validate the 'play again' input
        while True:
            play_again_input = input("\ndo you want to play again? (y/n): ").lower() # get yes/no input and convert to lowercase
            # validate if the input is 'y' or 'n'
            if play_again_input in ['y', 'n']:
                # update the control variable for the main loop
                play_again = play_again_input
                # exit the 'play again' input validation loop
                break
            else:
                # error message if 'play again' input is invalid
                print("invalid input. please enter 'y', 'n'.")

    # message displayed when the main loop ends (user entered 'n')
    print("\nthanks for playing rock paper scissors!")

# --- starting the entire program ---
# this is the only line outside of function definitions that runs initially.
# uncomment the game you want to play:
print("welcome to rock paper scissors!😁") # initial welcome message for this game
main_rock_paper_scissors() # start the main game loop for rock paper scissors

