name = input("Type your name: ")
print(f"Welcome {name} to this adventure!")

answer = input(
    "You are on a junction road, it has come to an end where would you wish to go 'Right or Left': "
).lower()

if answer == "left":
    answer = input(
        "You came to a river,you can swim accross it or walk around it? walk or swim: "
    )

    if answer == "swim":
        print("You lost! You swam across and got eaten by an alligator")

    elif answer == "walk":
        asnwer = input(
            "You walked many kilometres, ran out of water but came across a stranger who can help you! help or no help: "
        )

        if answer == "help":
            print(f"Hurray {name} you got saved and WON!!!")

        else:
            print(f"{name} you got lost and LOST!!!")

    else:
        print("Invalid option you loose.")

elif answer == "right":
    answer = input(
        "You came across a wobbly bridge, do you want to cross it  or go back? cross or back: "
    )
    if answer == "cross":
        print("You crossed the wobbly bridge and WON!!!")

    elif answer == "back":
        print("You staved to death on you way back")

    else:
        print("You choosed an invalid option.")

else:
    print("You choosed an inalid option.")

print("WELCOM AGAIN TO PLAY")
