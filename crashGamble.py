import time
import random
from colorama import Fore #colorful text
print('Crash 🚀')
time.sleep(2)
askUserAmount=float(input("Bet: "))
sampleList = [11,11,11,11,11,12,12,12,12,12,12,12,12,12,12,12,12,12,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,15,15,15,15,15,15,15,15,15,15,15,15,16,16,16,17,17,17,18,18,18,19,19,19,20,21,22,23,24,25,26,27,28,29,30,31]
x = random.choice(sampleList)
time.sleep(1)
print("crash is starting")
#print(x)
time.sleep(1)
number=10.0
input("Press ENTER to get it up.Until it Crashes.To Claim The Chosen Multiplier,write anything")
number=round(number/10)
#print(number)
time.sleep(0.5)
while True:
    while number !=x:
        number=round(number+(10/100),1)
        print(number,"x")
        time.sleep(0.5)
        if input() != "":
            print()
            number=round(number * askUserAmount)
            print(Fore.GREEN+"you win",number)
            profitRounder=round(number)
            profit=profitRounder-askUserAmount
            print("profit:",round(profit))
            x=round(x/10,1)
            print(x,"x was the chosen crash")
            input()
            quit()
        if number*10 == x:
            print(Fore.RED+"You Lost",number,"was the Crash")
            input()
        break



