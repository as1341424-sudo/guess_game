# Number guessing game
from art import logo
# print(logo)
#import art
# import art --> everything in this file gets imported
from random import randint # randint(1,100)
# 2 levels: easy, hard
# global variables
EASY_LEVEL_TURNS=10
HARD_LEVEL_TURNS=5

# computer number= 70
# user guess= 30 


# function check user answer
def check_answer(guess, answer, turns):
    if guess>answer: #90>70 
        print('too high')
        return turns-1 # 4
    elif guess<answer:
        print("too low")
        return turns-1
    else:
        print("Your answer is correct! YOU WIN! ")
    # check_answer(30, 70, 5)
    

## function to set difficulty 
def set_difficulty():
    # int(input("Choose a difficulty level. Type 'easy' or 'hard':")) # 10  
    input_level=input("Choose a difficulty level. Type 'easy' or 'hard':") # easy
    # input from user 
    # input_level=easy 
    if input_level=="easy": #EASY  #eASY # Easy 
        return EASY_LEVEL_TURNS  # 10 
    else: 
        return HARD_LEVEL_TURNS # 5

# function to execute the game 
def game():
    print(logo)
    print("Welcome to the number guessing game")
    print("I'm thinking of a number between 1 and 100.")
    # computer will generate a random number between 1 and 100
    answer=randint(1,100)  # 70 
    no_of_turns=set_difficulty() # 5 
    guess=0
    while guess!=answer: # running the looop until & unless guess is same as answer
        print(f"you have { no_of_turns} attempts remaining to guess the number")
        # guess from user 
        guess= int(input("Make a guess:")) # 70 
        # guess="30" # string 
        # guess=30 # int
        no_of_turns=check_answer(guess, answer, no_of_turns) # 4 
        if no_of_turns==0:
            print("You have run out of guesses, YOU LOST THE GAME!")
            return # exit the game
        elif guess!=answer:
            print("Guess again.")
        # check_answer(30, 70, 5)
        
    
game()