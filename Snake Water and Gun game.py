import random 
 
def check(comp, user): 
    if comp == user: 
        return 0 
     
    # Conditions where computer wins 
    if (comp == 0 and user == 1):  # Snake drinks Water 
        return -1 
    if (comp == 1 and user == 2):  # Water douses Gun 
        return -1 
    if (comp == 2 and user == 0):  # Gun kills Snake 
        return -1 
 
    # Otherwise user wins 
    return 1 
 
names = ["Snake", "Water", "Gun"] 
 
while True: 
    # Input loop 
    while True: 
        try: 
            user = int(input("Enter: 0 for Snake, 1 for Water, 2 for Gun:\n")) 
            if user not in [0, 1, 2]: 
                print("❌ Invalid choice! Please enter 0, 1, or 2.\n") 
                continue 
            break 
        except ValueError: 
            print("❌ Please enter a number (0, 1, or 2).\n") 
 
    comp = random.randint(0, 2) 
    score = check(comp, user) 
 
    print("\nYou choose:", names[user]) 
    print("Computer choose:", names[comp]) 
 
    if score == 0: 
        print("It's a Draw!\n") 
    elif score == -1: 
        print("You Lose!\n") 
    else: 
        print("You Won!\n") 
 
    # Ask if player wants to play again 
    play_again = input("Do you want to play again? (y/n): ").lower() 
    if play_again != "y": 
        print("Thanks for playing!") 
        break