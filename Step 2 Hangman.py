import random
import Big_data
print('''

██╗░░██╗░█████╗░███╗░░██╗░██████╗░███╗░░░███╗░█████╗░███╗░░██╗
██║░░██║██╔══██╗████╗░██║██╔════╝░████╗░████║██╔══██╗████╗░██║
███████║███████║██╔██╗██║██║░░██╗░██╔████╔██║███████║██╔██╗██║
██╔══██║██╔══██║██║╚████║██║░░╚██╗██║╚██╔╝██║██╔══██║██║╚████║
██║░░██║██║░░██║██║░╚███║╚██████╔╝██║░╚═╝░██║██║░░██║██║░╚███║
╚═╝░░╚═╝╚═╝░░╚═╝╚═╝░░╚══╝░╚═════╝░╚═╝░░░░░╚═╝╚═╝░░╚═╝╚═╝░░╚══╝
''')
stages = ['''
  +---+
  |   |
      |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========''']
 
word_list = Big_data.large_word_list
lives = 6
chosen_word = random.choice(word_list)


# Blanks = len(chosen_word)
# No_of_blanks = str("_" * Blanks)
# print(No_of_blanks)
# #TODO - 1 "Create a placeholder with the same number of blanks as that of"
# guess = input("Guess a character from the word: ")
# guess = guess.lower()
# #TODO - 2 Create a "display" that puts the guess letter in the right 
# for letter in chosen_word:
#     if(guess == letter):
#         flag = 1
#         break
#     else:
#         flag = 0
# if(flag == 1):
#     let = guess + ("_" * (Blanks-1))
# else:
#     print("Wrong")    

placeholder = ""
word_length = len(chosen_word)
for position in range(word_length):
    placeholder += "_"
print (placeholder)
i = 0
game_over = False
correct_letters = []
all_letters = []
while not game_over:
    guess = input("Guess a letter:").lower()
    if (guess in correct_letters):
        print("You have already guessed that letter correctly")
    if (guess in all_letters):
        print("You have already guessed that letter wrongly")
    display = ""
    
    for letter in chosen_word:
        if (guess == letter):
            display += letter
            correct_letters.append(guess)
        elif letter in correct_letters:
            display += letter
        else:
            display += "_"
            
   
        
    flag = 0
    for letter in chosen_word:
        if (guess == letter):
            flag += 1
        else:
            flag = flag
            
    
    if flag == 0:
        lives = lives - 1
        i += 1
        all_letters.append(guess)
        print(f"You guessed {guess}. You lose a life")
    
    print(display)
    print(stages[i])
    print(f"******************** Total lives left is {lives}/6 ********************")
    if (display == chosen_word):
        print ("******************** YOU WIN ********************")
        break
    elif (lives == 0):
        print("******************** YOU LOSE ********************")
        print(f"The word was {chosen_word}")
        break
