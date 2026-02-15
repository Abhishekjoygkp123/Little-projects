import random
print('''\n                                                                                                                
            _____     ____   ____      ______            ______          ______         ____  _________________ 
        ___|\    \   |    | |    | ___|\     \       ___|\     \     ___|\     \       |    |/                 |
       /    /\    \  |    | |    ||     \     \     |    |\     \   |    |\     \      |    |\______     ______/
      |    |  |____| |    | |    ||     ,_____/|    |    |/____/|   |    |/____/|      |    |   \( /    /  )/   
      |    |    ____ |    | |    ||     \--'\_|/ ___|    \|   | |___|    \|   | |      |    |    ' |   |   '    
      |    |   |    ||    | |    ||     /___/|  |    \    \___|/|    \    \___|/       |    |      |   |        
      |    |   |_,  ||    | |    ||     \____|\ |    |\     \   |    |\     \          |    |     /   //        
      |\ ___\___/  /||\___\_|____||____ '     /||\ ___\|_____|  |\ ___\|_____|         |____|    /___//         
      | |   /____ / || |    |    ||    /_____/ || |    |     |  | |    |     |         |    |   |`   |          
       \|___|    | /  \|____|____||____|     | / \|____|_____|   \|____|_____|         |____|   |____|          
         \( |____|/      \(   )/    \( |_____|/     \(    )/        \(    )/             \(       \(            
          '   )/          '   '      '    )/         '    '          '    '               '        '            
              '                           '                                                                     ''')
print("Welcome to the number guessing game\nI'm thinking of a number between 1 and 100")


difficulty = input("Choose a difficulty. Type 'easy' or 'hard': ")
list = []
attempts = -1
# Making the list complete
for i in range(101):
    list.append(i)
number = random.choice(list)
#Choosing difficulty
if difficulty == 'easy':
    attempts = 11
elif difficulty == 'hard':
    attempts = 6
else:
    print("Wrong Input")

# Function for finding too high or too low
def guessing(guess):    
    if guess < number:
        print("Too low")
        
    elif guess > number:
        print("Too high")
        
# Function for decreasing the attempt count
def dec_attempt(attempt):
        return attempt - 1

# The main body of the number guessing game
guessed_num = 0        
while number != guessed_num:
    attempts = dec_attempt(attempts)
    print(f"You have {attempts} attempts to guess the number")
    if attempts != 0:
        guessed_num = int(input("Make a guess: "))
    guessing(guessed_num)
    if attempts != 0 and number != guessed_num:
        print("Guess again\n")
    else:
        print("\n")
    if attempts == 0:
        print("No more attempts left. Refresh to try again.")
        exit()
print(f"You got it! The answer is {guessed_num}")      
