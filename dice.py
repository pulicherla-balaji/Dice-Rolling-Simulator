print("Welcome to the dice rolling simulator!!")  
choice = input("Do you want to roll the dice? (y/n): ")
if choice == 'y':
    print("Rolling the dice...")
elif choice == 'n':
    print("play again!")
else:
    print("Invalid input. Please enter 'y' or 'n'.")

import random
dice=random.randint(1,6)
print("You rolled a ",dice)
choice=input("Again roll?(y/n)")
while choice == 'y':
    print("Rolling the dice...")
    dice=random.randint(1,6)
    print("You rolled a ",dice)
    choice = input("Again roll? (y/n): ")
print("Thank you for playing!")
    
