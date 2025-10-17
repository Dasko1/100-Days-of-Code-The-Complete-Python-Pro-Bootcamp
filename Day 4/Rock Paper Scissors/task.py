import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

# My code is below!
my_choice = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors!\n"))
if my_choice == 0:
    print("Rock", rock)
elif my_choice == 1:
    print("Paper", paper)
elif my_choice == 2:
    print("Scissors", scissors)

print("\nThe computer's choice is: ")
comp_choice = random.randint(0, 2)
if comp_choice == 0:
    print("Rock", rock)
elif comp_choice == 1:
    print("Paper", paper)
elif comp_choice == 2:
    print("Scissors", scissors)

if my_choice == 0 and comp_choice == 1:
    print("Paper beats Rock: You Lose!")
if my_choice == 0 and comp_choice == 2:
    print("Rock beats scissors: YOU WIN!")
if my_choice == 0 and comp_choice == 0:
    print("2 Rocks: it's a tie!")

if my_choice == 1 and comp_choice == 0:
    print("Paper beats Rock: You WIN!")
if my_choice == 1 and comp_choice == 2:
    print("Scissors beats Paper: YOU Lose!")
if my_choice == 1 and comp_choice == 1:
    print("2 Papers: it's a tie!")

if my_choice == 2 and comp_choice == 0:
    print("Rock beats Scissors: You Lose!")
if my_choice == 2 and comp_choice == 2:
    print("2 Scissors: It's a tie!")
if my_choice == 2 and comp_choice == 1:
    print("Scissors beats Paper: YOU WIN!")