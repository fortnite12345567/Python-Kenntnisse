import time
import random
from colorama import Fore

# Define lists for different categories of roulette numbers

import os
import colorama
from colorama import Back

types = {
    "red": {
        "payout": 2,
        "numbers": [1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36]
    },
    "black": {
        "payout": 2,
        "numbers": [2, 4, 6, 8, 10, 11, 13, 15, 17, 20, 22, 24, 26, 28, 29, 31, 33, 35]
    },
    "odd": {
        "payout": 2,
        "numbers": [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35]
    },
    "even": {
        "payout": 2,
        "numbers": [2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36]
    },
    "single": {
        "payout": 35,
        "numbers": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36]
    }
}

blacks = [2, 4, 6, 8, 10, 11, 13, 15, 17, 20, 22, 24, 26, 28, 29, 31, 33, 35]
reds = [1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36]
zero = [0]

roulette_wheel = [0, 32, 15, 19, 4, 21, 2, 25, 17, 34, 6, 27, 13, 36, 11, 30, 8, 23, 10, 5, 24, 16, 33, 1, 20, 14, 31, 9, 22, 18, 29, 7, 28, 12, 35, 3, 26]

money = 1000

bets = []

def clear():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")

def print_numbers():
    top_column = [3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 36]
                                         
    print("┌───────────────────────────  Terminal Roulette v1.0  ───────────────────────────┐")
    print("│ ", end="")

    print(Back.GREEN + "      ", end="")

    for number in top_column:
        number_formatted = f'  {number}  '
        if number < 10:
            number_formatted = f'  0{number}  '

        if number in reds:
            print(Back.RED + number_formatted, end="")
        elif number in blacks:
            print(Back.BLACK + number_formatted, end="")
        elif number in zero:
            print(Back.GREEN + number_formatted, end="")

    print(colorama.Back.RESET + " │")

    middle_column = [2, 5, 8, 11, 14, 17, 20, 23, 26, 29, 32, 35]
    print("│ ", end="")
    print(Back.GREEN + "  00  ", end="")

    for number in middle_column:
        number_formatted = f'  {number}  '
        if number < 10:
            number_formatted = f'  0{number}  '

        if number in reds:
            print(Back.RED + number_formatted, end="")
        elif number in blacks:
            print(Back.BLACK + number_formatted, end="")
        elif number in zero:
            print(Back.GREEN + number_formatted, end="")

    print(colorama.Back.RESET + " │")

    bottom_column = [1, 4, 7, 10, 13, 16, 19, 22, 25, 28, 31, 34]

    print("│ ", end="")

    print(Back.GREEN + "      ", end="")

    for number in bottom_column:
        number_formatted = f'  {number}  '
        if number < 10:
            number_formatted = f'  0{number}  '

        if number in reds:
            print(Back.RED + number_formatted, end="")
        elif number in blacks:
            print(Back.BLACK + number_formatted, end="")
        elif number in zero:
            print(Back.GREEN + number_formatted, end="")

    print(colorama.Back.RESET + " │")
    print("└────────────────────────────────────────────────────────────────────────────────┘")

def print_wheel(amount, margin_left = 3):
    print("    " * margin_left, "┌────────────────────────────────────────────┐")
    print("    " * margin_left, "│ ", end="")
    current_numbers = []
    #print("│", end="")
    for number in range(0, amount):
        roulette_number = roulette_wheel[number - 3]
        number_formatted = f'  {roulette_number}  '
        if roulette_number < 10:
            number_formatted = f'  0{roulette_number}  '

        if roulette_number in reds:
            print(Back.RED + number_formatted, end="")
        elif roulette_number in blacks:
            print(Back.BLACK + number_formatted, end="")
        elif roulette_number in zero:
            print(Back.GREEN + number_formatted, end="")
        current_numbers.append(roulette_number)

    print(colorama.Back.RESET, "│")
    print("    " * margin_left, "└────────────────────────────────────────────┘")
    global roulette_item
    roulette_item = current_numbers[4]
print_numbers()
print_wheel(7)






#NUMBER GENERATOR 0-36

rolledNumber=random.randint(0,36)
    #print(rolledNumber)
#ASK USER FOR INPUT

askUserForBet=input(Fore.BLUE+"Give Bet(Black,Red,Odd,Even,Number: 0-36) -->")
time.sleep(1)
askUserForAmount=int(input("How Much Would You Like To Bet? -->"))
time.sleep(1)

#IF BLACK IS PICKED

if askUserForBet == "Black":
    print("You Picked Black, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
        askUserForAmount=askUserForAmount*2
        profit=round(askUserForAmount/2)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#IF RED IS PICKED

if askUserForBet == "Red":
    print("You Picked Red, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 1 or rolledNumber == 3 or rolledNumber == 5 or rolledNumber == 7 or rolledNumber == 9 or rolledNumber == 12 or rolledNumber == 14 or rolledNumber == 16 or rolledNumber == 18 or rolledNumber == 19 or rolledNumber == 21 or rolledNumber == 23 or rolledNumber == 25 or rolledNumber == 27 or rolledNumber == 30 or rolledNumber == 32 or rolledNumber == 34 or rolledNumber == 36:
        askUserForAmount=askUserForAmount*2
        profit=round(askUserForAmount/2)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
        
#IF EVEN IS PICKED
        
if askUserForBet == "Even":
    print("You Picked Even, with a betting of",askUserForAmount,"chips")
    if (rolledNumber % 2) == 0:
        askUserForAmount=askUserForAmount*2
        profit=round(askUserForAmount/2)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
#IF ODD IS PICKED
        
if askUserForBet == "Odd":
    print("You Picked Odd, with a betting of",askUserForAmount,"chips")
    if (rolledNumber % 2) != 0:
        askUserForAmount=askUserForAmount*2
        profit=round(askUserForAmount/2)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
        
#IF 0 IS PICKED    

if askUserForBet == "0":
    print("You Picked 0, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 0:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        print("The Rolled Number was  ",Fore.GREEN+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#1

if askUserForBet == "1":
    print("You Picked 1, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 1:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#2

if askUserForBet == "2":
    print("You Picked 2, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 2:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#3

if askUserForBet == "3":
    print("You Picked 3, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 3:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
  
#4

if askUserForBet == "4":
    print("You Picked 4, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 4:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#5

if askUserForBet == "5":
    print("You Picked 5, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 5:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#6

if askUserForBet == "6":
    print("You Picked 6, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 6:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#7

if askUserForBet == "7":
    print("You Picked 7, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 7:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#8

if askUserForBet == "8":
    print("You Picked 8, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 8:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#9

if askUserForBet == "9":
    print("You Picked 9, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 9:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    
#10

if askUserForBet == "10":
    print("You Picked 10, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 10:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#11

if askUserForBet == "11":
    print("You Picked 11, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 11:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#12

if askUserForBet == "12":
    print("You Picked 12, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 12:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#13

if askUserForBet == "13":
    print("You Picked 13, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 13:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#14

if askUserForBet == "14":
    print("You Picked 14, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 14:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#15

if askUserForBet == "15":
    print("You Picked 15, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 15:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#16

if askUserForBet == "16":
    print("You Picked 16, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 16:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#17

if askUserForBet == "17":
    print("You Picked 17, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 17:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#18

if askUserForBet == "18":
    print("You Picked 18, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 18:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#19

if askUserForBet == "19":
    print("You Picked 19, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 19:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#20

if askUserForBet == "20":
    print("You Picked 20, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 20:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#21

if askUserForBet == "21":
    print("You Picked 21, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 21:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#22

if askUserForBet == "22":
    print("You Picked 22, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 22:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#23

if askUserForBet == "23":
    print("You Picked 23, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 23:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#24

if askUserForBet == "24":
    print("You Picked 24, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 24:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#25

if askUserForBet == "25":
    print("You Picked 25, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 25:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#26

if askUserForBet == "27":
    print("You Picked 27, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 27:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#28

if askUserForBet == "28":
    print("You Picked 28, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 28:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#29

if askUserForBet == "29":
    print("You Picked 29, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 29:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#30

if askUserForBet == "30":
    print("You Picked 30, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 30:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#31

if askUserForBet == "31":
    print("You Picked 31, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 31:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#32

if askUserForBet == "32":
    print("You Picked 32, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 32:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#33

if askUserForBet == "33":
    print("You Picked 33, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 33:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#34

if askUserForBet == "34":
    print("You Picked 34, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 34:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#35

if askUserForBet == "35":
    print("You Picked 35, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 35:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")

#36

if askUserForBet == "36":
    print("You Picked 36, with a betting of",askUserForAmount,"chips")
    if rolledNumber == 36:
        askUserForAmount=askUserForAmount*36
        profit=askUserForAmount-round(askUserForAmount/36)
        time.sleep(1)
        print("You Won",askUserForAmount,"Chips, with a Profit of",profit,"Chips")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
    else:
        time.sleep(1)
        print("You Lost, Better Luck Next Time!")
        time.sleep(1)
        if rolledNumber == 2 or rolledNumber == 4 or rolledNumber == 6 or rolledNumber == 8 or rolledNumber == 10 or rolledNumber == 11 or rolledNumber == 13 or rolledNumber == 15 or rolledNumber == 17 or rolledNumber == 20 or rolledNumber == 22 or rolledNumber == 24 or rolledNumber == 26 or rolledNumber == 28 or rolledNumber == 29 or rolledNumber == 31 or rolledNumber == 33 or rolledNumber == 35:
            print("The Rolled Number was  ",Fore.BLACK+"",rolledNumber,"⚫")
        else:
            print("The Rolled Number was  ",Fore.RED+"",rolledNumber,"⚫")
ask=input()

