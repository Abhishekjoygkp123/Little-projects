#5
#Ceasar Cipher
alphabets = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', "k", 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
direction = 0
def encrypt(original_text, shift_amount):
           cipher_text = ""
       #Inside this encrypt function, shift each letter of the original_text forwards in the
       # alphabet by the shift_amount and print the encrypted text
           for letter in original_text:
               if letter in alphabets:
                shifted_position = alphabets.index(letter) + shift_amount
                shifted_position = shifted_position % len(alphabets)
                cipher_text += alphabets[shifted_position]
               else:
                    cipher_text+=letter
           print(f"Here is the encoded result: {cipher_text}")
def decrypt(cipher_text, shift_amount):
           original_text = ""
       #Inside this encrypt function, shift each letter of the original_text forwards in the
       # alphabet by the shift_amount and print the encrypted text
           for letter in cipher_text:
               if letter in alphabets:
                shifted_position = alphabets.index(letter) - shift_amount
                shifted_position = shifted_position % len(alphabets)
                original_text += alphabets[shifted_position]
               else:
                    original_text += letter
           print(f"Here is the decoded result: {original_text}")
 #TODO1: Create a function called encrypt that takes original_text and shift_amount as two 
 #inputs
while (direction != "3"):
    direction = input("\nCAESAR CIPHER\n1.ENCRYPT \n2.DECRYPT\n3.EXIT\n ENTER '1' TO ENCRYPT, '2' TO DECRYPT AND '3' TO EXIT\n")
    if direction == "1":    
        text = input("Type your plain text: ")
        shift = int(input("Type the shift number: "))
        encrypt(text, shift)

    elif direction == "2":
        text = input("Type your cipher text: ")
        shift = int(input("Type the shift number: "))
        decrypt(text, shift)
    elif direction == "3":
        print("Bye Bye")
        break
    else:
        print("\nDON'T TRY TO BE OVERSMART. CHECK THE INSTRUCTIONS AGAIN IF YOU HAVE ANY DOUBTS\n")

# direction =  input("Type 'encode' to Encrypt and type 'decode' to Decrypt:\n").lower()
# text = input("Enter your message:\n").lower()
# shift = int(input("Type the shift number:\n"))
# def caesar(original_text, shift_number, encode_or_decode):
#     output_text = ""
#     if encode_or_decode == "decode":
#         shift_number *= -1
#     for letter in original_text:
#         shifted_position = alphabets.index(letter) + shift_number
#         shifted_position %= len(alphabets)
#         output_text += alphabets[shifted_position]
    
#     if encode_or_decode == "decode":
#         print(f"Here is the decoded result: {output_text}")
#     elif encode_or_decode == "encode":
#         print(f"Here is the encoded result: {output_text}")
#     else:
#         print("You would've got the result if you had written encode or decode correctly.")
# caesar(text, shift, direction)