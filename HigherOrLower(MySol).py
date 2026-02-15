import random
from data import data
import art

# This is the code I wrote

# Printing the first logo
print(art.logo)

# Generating data for comparison 
def generate():
    return random.choice(data)

# Comparing the two data
def comparison(compare_a, compare_b):
    if compare_a["follower_count"] >= compare_b["follower_count"]:
        return 1
    elif compare_a["follower_count"] < compare_b["follower_count"]:
        return 2
    else:
        return 0

# Main code
def game():
    score = 0
    compare_A = generate()
    win = True
    while win == True:
        
        # Printing the data of account A
        print(f"\n\nA: {compare_A["name"]}, a {compare_A["description"]}, from {compare_A["country"]}")
        
        # Printing the second logo
        print(art.vs)
        compare_B = generate()

        # Used while for a rare possibility that the generated data for account B is still the data in account A
        while compare_A == compare_B:
            compare_B = generate()
        
        # Printing the data of account A
        print(f"\nB: {compare_B["name"]}, a {compare_B["description"]}, from {compare_B["country"]}")

        #Getting the input 
        my_answer = input("\nWho has more followers? Type 'A' or 'B': ").lower()

        # In case the user gives an invalid input
        if (my_answer != "a") and (my_answer != "b"):
            print("Invalid Input.\nGame Over.")
            break

        # Getting the answer
        _comparison = comparison(compare_A, compare_B)
        
        # Comparing the answer with the user's answer and printing the result
        if (_comparison == 1 and my_answer == "a") or (_comparison == 2 and my_answer == "b"):
            score += 1
            print(f"You're right.\nYour current score is {score}")
            if my_answer == "b":
                compare_A = compare_B
        else:
            print(f"Sorry, that's wrong.\nFinal score: {score}")
            win = False
game()
    

