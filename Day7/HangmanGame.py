import random
word_list = ["Apple", "Banana", "Grapes","Orange","Strawberry","BlueBerry","Pineapple","Papaya","Guava","Cherry"]

# TODO-1 - Randomly choose a word from the word_list and assign it to a variable called chosen_word. Then print it.
chosen_word = random.choice(word_list)
print(chosen_word)
placeholder = []
for character in chosen_word:
    placeholder.append("_")
print("Guessed word with blanks is",placeholder)

chosen_word = chosen_word.lower()

# TODO-2 - Ask the user to guess a letter and assign their answer to a variable called guess. Make guess lowercase.


lives = len(chosen_word)
game_over= False

while (not game_over and lives > 0):

    guess = input("Please enter a character from the word\n").lower()
    print(guess)

    if guess in chosen_word:
        if guess in placeholder:
            print("you already typed this character, please enter another character")
        else:
            for index,character in enumerate(chosen_word):
                if guess == character:
                    print("right!")
                    placeholder[index] = guess
                    print(placeholder)
    else:
            lives-=1
            print(f"Wrong lives left is: {lives}")

            print(placeholder)
            if lives == 0:
                    print("You exceeded all the lives, exiting now")


    if "_" not in placeholder:
        print(placeholder)
        game_over = True
        print("You guessed it right!! congratulations !! game over!")







