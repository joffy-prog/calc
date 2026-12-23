#Inquires the name of the gamer
name = input("Enter your name: ")

#Welcomes the gamer to the game with a message
print(f"Welcome {name} to this adventure game🙌")


#Starting of the game
print("===========GAME START HERE==========")

#Displays the options
print("""CHOOSE ROUTE
      1.Route 1
      2.Route 2
      3.QUIT""")

#Loop through the GAME
while True:
    choose_route = input('Choose 1, 2, 3: ')
    if choose_route == "1":
        print("You choosed route 1 and you travelled and came upto to a junction which had two ways.East, West.(Choose East or West).")
        choice = input("East or West: ").title()
        
        if choice == "East":
            print(f"{name} you came up to another junction, one way leads to a forest and the other goes to a river.Choose only one!")
            east_choice = input("Forest or River: ").title()
            if east_choice == "Forest":
                print("You went to the Forest and got lost😨😨😨.GAME OVER")
                continue
            elif east_choice == "River":
                print("You have two choices to cross the river.Swim for it or cross the 2km away bridge?")
                east_choice_1 = input("Swim or Cross: ").title()
                if east_choice_1 == "Swim":
                    print("GAME OVER, Got eaten by a crocodile.")
                    continue
                elif east_choice_1 == "Cross":
                    print("You walked have way and died of exhaustion.YOU SHOULD WORK OUT MORE.")
                    continue
                else:
                    print("Invalid choice, TRY AGAIN.")
                    continue
        
        elif choice == "West":
            print(f"{name}, Good choice you actually have a 50% chance of winning easily.Long route or Shortcut!CHOOSE WISELY😁😁😁.")
            west_choice = input("Long or Shortcut: ").title()
            if west_choice == "Long":
                print("You walked and died of exhaustion,GAME OVER!!!")
                continue
            elif west_choice == "Shortcut":
                print("HURRAY!!! You reached you destination.YOU WON😁😁😁.")
                continue
            else:
                print("Invalid Option,Try Again.")
                continue
                    
        else:
            print("Invalid Choice,Try Again.")
            continue
                
    
    elif choose_route == "2":
        
        print("You choosed route 2 and you travelled and came upto to a stranger who had a car.(Choose Trust or Don't ).")
        choice_2 = input("Trust or Donot: ").title()
        
        if choice_2 == "Trust":
            print("The stranger helped you achieve 75% of your travell distance.But came up to a junction but he was going to the opposite  direction.So you had o alight,But you managed to complete. WON!!!")

        elif choice_2 == "Donot":
            print("Good choice you but actually you walked half-way and became critical and neede an ambulance.But if you call an ambulace you will be disqualified")
            choice_1 = input("Call or Donot: ").title()
            if choice_1 == "Call":
                print("Congratulations, You won as you were just needed to finish not how to finish the game!!!")
                continue
            elif choice_1 == "Donot":
                print("Game Over, You had no chance of winning due to your critical condition.")
                continue
            else:
                print("Invalid Option,Try Again.")
                continue
                    
        else:
            print("Invalid Choice,Try Again.")
            continue
      
        
    else:
        print(f"Thank you {name} for playing! COME AGAIN.")
        break
