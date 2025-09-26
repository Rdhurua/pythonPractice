import random


def number_guessing_game():
    print("welcome to the number guessing game")
    print("I'm thnking of a number between 1 and 100")
    secret_number = random.randint(1, 100)
    attempts = 0
    while True:
         try:
             guess = int(input("enter your guess:"))
             attempts += 1
             if guess < secret_number:
                 print("Too low! Try again or write lose")
             elif guess > secret_number:
                  print("Too high ! Try again.or write lose")
             else:
                 print(f"congratulations! you guessed the number in {attempts} attmepts")
                 break
    
         except ValueError:
           if guess=="lose":
            print(f"ok fine! well tried! answer is {guess}")
           else:   
             print("Please enter a valid number")



number_guessing_game()