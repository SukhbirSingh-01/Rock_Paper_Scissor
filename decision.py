from rock import Rock
from paper import Paper
from scissor import Scissor
from computer import Computer
from storage import player, bot
from yourmove_design import ydesign
from botmove_design import bdesign
def Decision(move):
    cmove=Computer()
    if move==1 and cmove==3:
        ydesign()
        Rock()
        bdesign()
        Scissor()
        print("\n\n")
        player.append(1)
        bot.append(0)
    elif cmove==1 and move==3:
        ydesign()
        Scissor()
        bdesign()
        Rock()
        print("\n\n")
        bot.append(1)
        player.append(0)
    elif move>cmove:
        if move==2:
            ydesign()
            Paper()
            bdesign()
            Rock()
            print("\n\n")
        elif move==3:
            ydesign()
            Scissor()
            bdesign()
            Paper()
            print("\n\n")
        player.append(1)
        bot.append(0)
    elif cmove>move:
        if cmove==2:
            ydesign()
            Rock()
            bdesign()
            Paper()
            print("\n\n")
        elif cmove==3:
            ydesign()
            Paper()
            bdesign()
            Scissor()
            print("\n\n")
        bot.append(1)
        player.append(0)
    elif move==cmove:
        if move==1:
            ydesign()
            Rock()
            bdesign()
            Rock()
            print("\n\n") 
        elif move==2:
            ydesign()  
            Paper()
            bdesign()
            Paper()
            print("\n\n")
        elif move==3:
            ydesign()
            Scissor()
            bdesign()
            Scissor()
            print("\n\n")
        bot.append(0)
        player.append(0)
    