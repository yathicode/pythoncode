import art
import random
print(art.logo2)

#print(random.randint(1,100))
comp_generated_num = random.randint(1,100)
#print(comp_generated_num)

def validatenumber(comp_generated_num):
         level = "easy"
         username = str(input("please enter your username: "))
         level = str (input ("please enter difficulty level (easy, hard): "))
         if level == "easy" :
            attempts = 10
         elif level == "hard" :
             attempts = 5

         while attempts > 0 :
            user_num = int(input("Hey  "+username+"!! Please guess a number between 1 and 100: "))
            if user_num == comp_generated_num:
                print("WOWW!! Congratulations!! You guessed it correctly!!")

                return
            elif user_num > comp_generated_num:
                print("That's too high!")
                attempts -= 1
            elif user_num < comp_generated_num:
                print("That's too low!")
                attempts -= 1
         if attempts == 0 :
             print("Sorry, you exhausted all the attempts, please refresh and start from beginning.! ")

validatenumber(comp_generated_num)