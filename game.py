import random
import os

Grid_Size = 20

#Starting positions
player =[0, 0]
demo = [19, 19]

def Facts():
    print("Stranger Things: Should I Stay or Should I Go ")
    print("CHARACTERS: ")
    print("\n Eleven 🤷‍♀️:") 
    print(">Known as: El, 011 \n>Has psychokinetic abilities (move things with her mind😎) \n>Can locate people using her “void” ability \n>Raised and experimented on at Hawkins Lab ")
    print("\n Will 🧙:")  
    print(">known as: Will the Wise \n>Can feel exact locations and movements of Upside Down creatures, almost like radar \n>Can control Demogorgans ")
    print("\n Hopper 👮: ")
    print(">known as: Hops \n>Expert in hand-to-hand fighting, firearms, and quick tactical thinking. \n>Heightened awareness of portals and creatures, able to predict movement and trap enemies effectively. ")




def clear():
    os.system("cls" if os.name == "nt" else "clear")

def print_Grid(MC):
    emoji = ["🤷‍♀️" , "👮", "🧙", "👾"]
    if MC == "eleven":
        MC = emoji[0]
    elif MC == "will":
        MC = emoji[2]
    elif MC == "hopper":
        MC = emoji[1]
    else:
        MC = "intruder"

    if MC != "intruder":
        for i in range(Grid_Size):
            row = ""
            for j in range(Grid_Size):
                if [i, j] == player:
                    row += MC
                elif [i, j] == demo:
                    row += emoji[3]
                else:
                    row += "."
            print(row)
    else:
        print("intruder alert! intruder alert! no chance of survival")

def move_player(move):
    if move == "u" and player[0] > 0:
        player[0] -= 1
    elif move == "d" and player[0] < Grid_Size - 1:
        player[0] += 1
    elif move == "l" and player[1] > 0:
        player[1] -= 1
    elif move == "r" and player[1] < Grid_Size - 1:
        player[1] += 1

def move_demo():
    # Distance between player and demogorgon
    dist = abs(player[0] - demo[0]) + abs(player[1] - demo[1])

    #Chase if close
    if dist < 4:
        if player[0] > demo[0]:
            demo[0] += 1
        elif player[0] < demo[0]:
            demo[0] -= 1
            
        if player[1] > demo[1]:
            demo[1] += 1
        elif player[1] < demo[1]:
            demo[1] -= 1
    else:
        # Wander
        direction = random.choice(["u", "d", "l", "r"])
        if direction == "u" and demo[0] > 0:
            demo[0] -= 1
        elif direction == "d" and demo[0] < Grid_Size- 1:
            demo[0] += 1
        elif direction == "l" and demo[1] > 0:
            demo[1] -= 1
        elif direction == "r" and demo[1] < Grid_Size - 1:
            demo[1] += 1



Facts()
response = input("\nReady to play? (Y/N)").lower()
if response == "y":
    character = input("Choose character(Eleven/Will/Hopper)").lower()
    while True:
        clear()
        print_Grid(character)

        # Check loss
        if player == demo:
            print("\n👾 The Demogorgon got you! Game over.")
            break

        #Check if you managed to run away
        if player == [Grid_Size-1, Grid_Size-1]:
            print("\n🎉 You escaped! You win!")
            break

        move = input("\nMove (U/L/R/D): ").lower()
        move_player(move)
        move_demo()


else:
    print("It's cool Stranger😎")