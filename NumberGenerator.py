import random
print("Number-Generator")
print()
askUserForLengthOfGeneration=int(input("Give Me A Valid Int Number To Generate (From 1-x):"))
print()
askForRepeat=int(input("How Many Numbers Should Be Generated? -->"))
print()
repeat=0
while repeat<askForRepeat:
    number=random.randint(1,askUserForLengthOfGeneration)
    print(number)
    repeat=repeat+1
print()
print("Finish")