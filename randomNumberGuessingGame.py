#To create a Random Number Guessing Game

import random
number=random.randint(1,10)

tries=0

while True:
    guess=int(input("Guess a number: "))
    if number==guess:
        print(f"Yes you are right and you guessed it in {tries} tries")
        tries+=1
        break

    elif number<guess:
        print("A little lower")
        tries+=1

    elif number>guess:
        print("A little higher")
        tries+=1

    else:
        print("You are wrong")
        tries+=1