from storage import bot, player
def Scorecard(rounds):
    print(""" _____________________________________________________
|    Round   |      Player      |       Computer      |
|____________|__________________|_____________________|""")
    for i in range(1, rounds+1):
        print("|     ",i,"    |        ",player[i-1],"       |          ",bot[i-1],"        |")
        print("|____________|__________________|_____________________|")