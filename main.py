'''
1 for snake
-1 for water
0 for gun
'''
import random

computer=random.choice([-1,1,0])
youst=input("enter your choice: ")
youdict={"s":1, "w":-1, "g":0}
rdict={1:"snake", -1:"woter", 0:"gun"}

you=youdict[youst]
if(computer==you):
    print("it's a drow")
else:
    if(computer-you==1 or computer-you==0):
        print("you win")
    else:
        print("you lose")

print(f"computer chos:{rdict[computer]},\n \tyou chos:{rdict[you]}")