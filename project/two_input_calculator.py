#two input calculator

print("This is your calculator")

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