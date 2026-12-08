import art
print(art.logo)

def taking_input():
    direction= input("Please enter 'encode' if you want to encrypt or 'decode' if you want to decrypt: ").lower()
    original_text = input("Type your message:\n").lower()
    shift_amount = int(input("Type the shift number between 1 and 27:\n"))
    if shift_amount <0 :
        print("Please enter a valid input")
    shift_amount = shift_amount % 26
    return direction, original_text, shift_amount

direction, original_text, shift_amount = taking_input()

continue_pg = True
# TODO-1: Create a function called 'encrypt()' that takes 'original_text' and 'shift_amount' as 2 inputs.
def encode_decode(text, amount,direction):

    def encrypt(original_text, shift_amount):
        # alphabet = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z','a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
        alphabet = list("abcdefghijklmnopqrstuvwxyz")

        cipher_text = ""


        for char in original_text:
            if char not in alphabet:
                cipher_text += char
                continue
            in_position = alphabet.index(char)
            # print("original position of ",char, "is :", in_position)
            new_position = (in_position + shift_amount)%26
            # print("new position of ",char, "is :", new_position)
            new_char = alphabet[new_position]
            # print("new char for ciphertext is :", new_char)
            cipher_text = cipher_text + new_char
        print("encrypted text is: ",cipher_text)
    #
# encrypt(original_text,shift_amount)

    def decrypt(encoded_text, shift_amount):
        # alphabet = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','a','y','z','a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
        alphabet = list("abcdefghijklmnopqrstuvwxyz")
        initial_message = ""

        for char in encoded_text:
            if char not in alphabet:
                initial_message+=char
                continue
            in_position = alphabet.index(char)
            # print("original position of ",char, "is :", in_position)
            new_position = (in_position - shift_amount)%26
            # print("new position of ",char, "is :", new_position)
            new_char = alphabet[new_position]
            # print("new char for ciphertext is :", new_char)
            initial_message = initial_message + new_char
        print("decrypted text is: ",initial_message)

    if direction == "encode":
        encrypt(text,amount)
    elif direction == "decode":
        decrypt(text,amount)

continue_yesno = "yes"

encode_decode(original_text, shift_amount, direction)
while continue_yesno == "yes":

    continue_yesno = input("Type 'yes' if you want to continue or 'no' if you want to exit: ").lower()
    if continue_yesno == "yes":
        direction, original_text, shift_amount = taking_input()
        encode_decode(original_text, shift_amount, direction)
    elif continue_yesno == "no":
        continue_yesno = "no"
        print("Thank you for using Ciphers! Goodbye ! Have a nice day!")
    else :
        print("Please enter a valid input")