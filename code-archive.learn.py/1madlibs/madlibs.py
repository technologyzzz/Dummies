"""
this script runs a simple Mad Libs game.
it prompts the user for different types of words
and inserts them into a predefined sentence template.
"""
import random # this module is not used in this specific version, but is commonly useful

# string concatenation (aka how to put strings together)
# suppose we want to create a string that says "subscribe to ____ "
# youtuber ="Maulana Abdul Aziz" # some string variable

# # a fee ways to do this
# print("subscribe to " + youtuber)
# print("subscribe to {}".format(youtuber))
# print(f"subscribe to {youtuber}")

# get input from the user for different word categories needed for the madlib
adj = input("adjective: ")
verb1 = input("Verb: ")
verb2 = input("Verb: ")
famous_person = input("Famous person: ")

# create the madlib sentence using an f-string
# the \ character allows the string to continue on the next line in the code
madlib = f"Computer programming is so {adj}! It makes me so excited all the time because \
I love to {verb1}. Stay hydrated and {verb2} like you are {famous_person}!"

# print the complete madlib sentence with the user's words inserted
print(madlib)