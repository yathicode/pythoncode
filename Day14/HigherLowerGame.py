from art import logo
from game_data import data
from random import randint
print(logo)

random1 = randint(0, len(data) - 1)
random2 = randint(0, len(data) - 1)
while (random1 == random2) :
    random2 = randint(0, len(data) - 1)
choice_a = (data[random1])
choice_b = (data[random2])


def printchoice(choice_a, choice_b):
    print("Choice A is  ", choice_a["name"], "who is a  ", choice_a["description"], "and is from ",
          choice_a["country"])
    print("Choice B is  ", choice_b["name"], "which/who is a  ", choice_b["description"], "and is from ",
          choice_b["country"])


score =0
continue_game='y'

while continue_game=='y':


    printchoice(choice_a, choice_b)
    choice_user = input("Choose A/B- who has higher followers...\n").strip().lower()
    if choice_user == "a"   :
        if choice_a["follower_count"] > choice_b["follower_count"]:
            score += 1
            print("You are right and your current score is ", score)
            continue_game = input ("Do you want to continue the game?").strip().lower()
            if continue_game == "y" :
                choice_a = data[randint(0, len(data) - 1)]
                choice_b = data[randint(0, len(data) - 1)]


            else:
                     print ("Thanks for playing!! Good Bye!")
                     continue_game = 'n'

        elif choice_b["follower_count"] > choice_a["follower_count"]:
            print("Sorry!! Your choice is incorrect and game ends here, thanks for playing - Your final score is:", score)
            break


        elif choice_b["follower_count"] == choice_a["follower_count"]:
                continue_game = input("Do you want to continue the game?").strip().lower()
                if continue_game == "y":
                    choice_a = data[randint(0, len(data) - 1)]
                    while True:
                        random1 = randint(0, len(data) - 1)
                        choice_b = data[random1]

                        if choice_b != choice_a:
                            break


                else:
                    print("Thanks for playing!! Good Bye!")

    if choice_user == "b" :
        if choice_b["follower_count"] > choice_a["follower_count"]:
            score += 1
            print("You are right and your current score is ", score)
            continue_game = input ("Do you want to continue the game?").strip().lower()
            if continue_game == "y" :
                choice_a = data[randint(0, len(data) - 1)]
                while True:
                    random1 = randint(0, len(data) - 1)
                    choice_b = data[random1]

                    if choice_b != choice_a:
                        break



            else:
                print ("Thanks for playing!! Good Bye!")

        elif choice_a["follower_count"] > choice_b["follower_count"]:
            print("Sorry!! Your choice is incorrect and game ends here, thanks for playing, Your final score is:", score)
            break
