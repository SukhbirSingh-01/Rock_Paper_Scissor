from decision import Decision
from scorecard import Scorecard
from finaldecision import FinalDecision
move=0
print(""" _____________________________________________________
|       Welcome to Rock, Paper, Scissors Game!        |
|_____________________________________________________|
| 1-----> Rock                                        |
|_____________________________________________________|
| 2-----> Paper                                       |
|_____________________________________________________|
| 3-----> Scissors                                    |
|_____________________________________________________|
\n\n""")
rounds=int(input("Enter the number of rounds you want to play:"))
print (""" _____________________________________________________
|                Let's start the game!                |
|_____________________________________________________|""")
i=0
while i<rounds:

    print (f""" _____________________________________________________
|                  R O U N D  {i+1}                       |
|_____________________________________________________|\n""")
    move=int(input("Enter your move:"))
    if move==1:
        Decision(1)
        i+=1
    elif move==2:
        Decision(2)
        i+=1
    elif move==3:
        Decision(3)
        i+=1
    else:
        print("Invalid move, please try again.")
print(""" _____________________________________________________
|                  G A M E__O V E R!                  |
|_____________________________________________________|""")
print(""" _____________________________________________________
|                F I N A L__S C O R E                 |
|_____________________________________________________|""")
Scorecard(rounds)
print(""" _____________________________________________________
|            F I N A L__D S C I S I O N               |
|_____________________________________________________|""")
FinalDecision()


