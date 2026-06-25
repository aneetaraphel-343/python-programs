
# #------------Math Module---------------

# import math
# print(math.sqrt(25))
# print(math.factorial(5))
# print(math.ceil(2.25))
# print(math.floor(2.25))


#------------------Random Modules-------------

# import random

# print(random.randint(1,10))

# fruits=["Apple","Orange","Grapes","WaterMelon","Banana"]
# print(random.choice(fruits))


# #-----------------Coin Toss--------------------

# Coin_Value=["Head","Tail"]
# print(random.choice(Coin_Value))

# #----------------OR-------------------------

# z=random.randint(1,2)
# if z==1:
#     print("Heads")
# else:
#     print("Tail")


# #------------------------OR-----------------

# print("Head") if z==1 else print ("Tail")
    
#-------------------------STONE PAPER SCISCOR--------------

import random  # --always import at the top of the program

ch=["rock","paper","scissor"]

computer=random.choice(ch)

player=""
while player not in ch:  #---Repeat the request until the user gives a valid input
    player=input("Enter you choice  rock / paper / scissor : ").lower() # ----change the input into Lower case

print(f"Player Choose : {player} ")  # f"  "  -->format to a string
print(f"Computer Choose : {computer}")

if player==computer:
    print("Its a tie------------")

elif computer=="rock":
    if player=="paper":
        print("---Player Wins-----")
    else:
        print("-----Computer Wins-----")

elif computer=="paper":
    if player=="rock":
        print("------COMPUTER WINS------------")
    else :
        print("-----------PLAYER WINS-----------")

elif computer=="scissor":
    if player=="rock":
        print("-------PLAYER WINS---------")
    else:
        print("---------Computer WINS-----------")
