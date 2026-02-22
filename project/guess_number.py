#random guess number

#library import
import random

#call library
num = random.randint(1,10)

#tries countable variable
tries = 0

#while loop
while True:
    try:
        guess = int(input("Guess number between 1 to 10: "))
    except:
        print("Please enter a number")
        continue
    if num == guess:
        tries += 1
        print(f"🎉 Correct! Number was {num}. Attempts: {tries}")
        break
    elif num > guess:
        tries += 1
        print("Guess little higher")
    elif num < guess:
        tries += 1