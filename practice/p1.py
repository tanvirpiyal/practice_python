#practice leve0 - i basic input

'''#input name
name = str(input("give me your name "))

#input age
age = int(input("give me your age "))

#next year age calcaulation
next_year_age = age + 1
#print
print(f"Hello {name} 👋\nYou are {age} years old\nNext year you will be {next_year_age} 🎉")'''

#practice leve0 - ii two input calculator

'''print("This is your calculator")

#1st input
fst = int(input("Enter first number: "))

#2nd input
snd= int(input("Enter second number: "))

#operation
opt = input("Enter operation (+, -, *, /): ")

#calculation
if opt == "+":
    calc = fst + snd
elif opt == "-":
    calc = fst - snd
elif opt == "*":
    calc = fst * snd
elif opt == "/":
    calc = fst / snd
else:
    calc = ("invalid operation")

#print
print(calc)
'''
#practice leve1 - i random guess number

'''#library import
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
        print("Guess little lower")
'''

#practice leve1 - ii multipication table

'''#input
number = int(input("Choose a number "))

print("The table is:")

#table
for i in range(1,11):
    print(f"{number} * {i} = {number*i}")'''

#practice leve1 challange
'''#q1
q1 = str(input("Who created Python? ")) #guido
ans1 = "guido"

#q2
q2 = str(input("Python is a programming language? ")) #yes
ans2 = "yes"

#q3
q3 = int(input("What is 2+2=? ")) #4
ans3 = 4

score = 0

#loop
if q1.lower() == ans1:
    score += 1
if q2.lower() == ans2:
    score += 1
if q3 == ans3:
    score += 1

print(f"Your score is {score}/3 🎉")'''

#practice leve2 - i dictionary 

'''#dictionary empty list
contacts = {}

#cantact input
while True:
    #input name
    name = str(input("Your name is (press enter to stop): "))
    if name == "": #if user press enter to programe
        break

    #if same name
    if name in contacts:
        print("This contact already exists, updating number...")

    #input number
    number_input = input("Your number is (press enter to stop): ")
    if number_input == "": #if user press enter to programe
        break
    number = int(number_input)

    #dictonay input data
    contacts[name] = number # name = key, number = value

#print contact

print("\nSaved Contacts:")
for name, number in contacts.items():
    print(f"{name},:{number}")
'''

#practice leve2 - ii Shopping Cart Simulator 🛒

'''#dictionary empty list
shopping = {}

#total
total = 0

#while loop
while True:
    #input shopping item
    product = input("Your name is (press enter to stop): ")
    if product == "": #if user press enter to programe
        break

    #input price
    price_input = input("Enter price (press enter to stop): ")
    if price_input == "":
        break
    price = int(price_input)
    
    total += price

    #dictionary input data
    shopping[product] = price #product = key, price = value

#print shopping
print("\nYour shopping cart:")
for product, price in shopping.items():
    print(f"{product}→ {price}")
print(f"Total: {total} 💰"))
'''
#Level 2 — Advanced Shopping Cart Simulator 🛒

cart = {}  # empty dictionary

while True:
    print("\n--- Menu ---")
    print("1. Add product\n2. Remove product\n3. Show cart\n4. Exit")
    
    try:
        choice = int(input("Choose option (1/2/3/4): "))
    except:
        print("Please enter a valid number")
        continue

    if choice == 1:
        name = input("Enter product name: ")
        try:
            price = int(input("Enter price: "))
        except:
            print("Please enter a valid number for price")
            continue
        cart[name] = price
        print(f"{name} added ✅")
        
    elif choice == 2:
        name = input("Enter product name to remove: ")
        if name in cart:
            del cart[name]
            print(f"{name} removed ✅")
        else:
            print("Product not found ❌")
        
    elif choice == 3:
        print("\nYour shopping cart:")
        total = 0
        for name, price in cart.items():
            print(f"{name} → {price}")
            total += price
        print(f"Total: {total} 💰")
        
    elif choice == 4:
        print("Thanks for shopping! 🎉")
        break
    
    else:
        print("Invalid option, try again! ❌")