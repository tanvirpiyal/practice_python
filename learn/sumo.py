'''print ("i love sumo")'''

'''#print ("Comments")
# #---> single line'''
"""multiple
line"""
###special symbol 
'''
\" --> double Quote
\' --> single Quote'
\\ --> Escape Backspace
\n --> New line
\t --> tab
\b --> Backspace
'''
####
'''print ("variavales")'''
"""#pascel case
TanvirPiyal = "i am"

#cammel case
tanvirPiyal = "i am"

#sbake case
Tanvir_Piyal = "i am"

print ("variaveles types")

#string
st = "i am tanvir islalm piyal. i am 32 years old"
print(type(st))

#number
#integer
a = 30
print (type(a))

#float
b = .34
c = 11/2
print(type(b))
print(type(c))

#complex
d=3j
print(type(d))

#bolean
l = true
p = false #falseeee ---> 0 0.0 False "" [] {} ()
print(type(l))
print(type(p))
"""

'''#string

#string to unicode or uni code to string
h="H"
print(ord(h)) #this in unicode showing mathod ord

i=72
print(chr(72)) #this is characte showing mathod chr

#specific character print in string
y="Sumo"
print(y[3])

#string slicing
yy="SUMO CODER"
print(yy[0:5:1]) #the mathod print(variable[start number:end:1])

#type conversation
str() int() float() bool()
ii="hi i am hexa and now i am learning python"
print(bool(ii))
 iiii="233323"
print(int(iiii))
'''

'''#input output
name = "Tanvir"
age = "22"
print("Hello my name is",name,"and my age is",age) #multiple strings
print(f"Hello my name is {name} and my age is {age}")#single strimgs with format string and curl (f"{}")'''

'''#input
ag = int(input("hello what is your age"))
print(ag)'''

'''nu = int(input("type a number"))
print(nu)

y_age = int(input("type your age"))
print(y_age)

y_name = str(input("what is your name"))
print(y_name)'''


'''#operator --> airthmatic/assignment/comprison/logical and more
#airthmatic oparetors'''
'''
addition -- +
substraction -- -
multiplication -- *
division -- /
floor division -- //
modulas -- %
exponentiation -- **
'''
'''u = 20
o = 20
print(o+u)
print(o-u)
print(o*u)
print(o/u)
print(o//u)
print(o**u)
print(o%u)'''

#assignment operator
'''uu = 22'''
#copound assignment operator
'''
+=  add and assign
-=  subtract and assign
*=  mulitly and assign
/=  divide and assign
//= floor divide and assign
%=  modulas and assign
**= expenention and assign
'''
'''uuu = 50
uuu += 50
uuu -= 50
uuu *= 50
uuu /= 50
uuu //= 50
uuu %= 50
uuu **= 50
print(uuu)'''

#comparision
'''== equal to
!= not equal to
> grather than
< less than
>= grather than or equal to
<= less than or equal to'''

#logical operators
'''amd --> output true if all things is true or false
or --> outpu  true of at least one thing is true or False
not --> output true to false or false to True'''

#conditional statements
'''
if-- Execututes if the condition is True
if-else-- Executes if True, another if False
if-elif-else-- checks multiple condition in sequence
    
'''
#########
'''tt = 10
if tt > 8:
    print("i got it")

if tt == 20:
    print("it's false")
else:
    print("it's true")'''
#########
'''money = int(input("give me the money"))

if money == 20:
    print("i will buy a benchon")
else:
    print("i iwll buy a lucky")'''

########
'''money = int(input("give me the money"))

if money == 20:
    print("i will buy a benchon")
elif money == 10:
    print ("i will buy a camel")
else:
    print("i iwll buy a lucky")'''

###############################       Q1
'''
i1 = int(input("give me a greatest number1"))
i2 = int(input("give me a greatest number2"))

if i1>i2:
    print("{i1} is grather than {i2}")
elif i2>i1:
    print("{i2} is grather than {i1}")
else:
    print("The both number is same")
'''

##############################        Q2
'''gender = (input("Please give me your gender as character of (m or f)"))

if gender == "male":
    print("Welcome Sir")
else:
    print("Welcome Mam")'''

############################        Q3
'''number = int(input("give me a number"))
if number % 2 == 0:
    print("The number is EVEN")
else:
    print("The number is ODD")'''

###########################        Q4
'''name0 = str(input("Give me your name"))
age0 = int(input("Give me your age"))

if age0 >= 18:
    print(f"Hello {name0} you are a voter!")
else:
    print(f"Hello {name0} you aren't voter!")'''

##########################         Q5
'''
year = int(input("give me a year"))

if year %100 == 0 and year %400 == 0:
    print (f"The {year} is a leap year")
elif year %4 ==0:
    print(f"The {year} is a leap year")
else:
    print(f"The {year} isn't leap year")
    '''
#########################          Q6 celcious calculator
'''
T = int(input("The temperature is "))

if T < 0:
    print("Freezing cold")
elif T >= 0 and T <= 10:
    print("Very Cold")
elif T >= 10 and T <= 20:
    print("Cold")
elif T >= 30 and T <= 30:
    print("Pleasent")
elif T >= 30 and T <= 40:
    print("Hot")
elif T >= 40:
    print("Very Hot")
else:
    print("It isn't valid")'''

#########################     Loops
'''for-- limited range
while-- untill condition'''
#Loops for range
'''for i in range(10,1000,10):
               print(i)

for i in range(12,-12,-1):
       print(i)
'''
# n table
'''n = int(input("Which table you want? Just type "))
for i in range(n,(n*10)+1,n):
    print(i)'''

# Loops for string
'''
na = " pythone is my favourite programming language"
for i in range(len(na)):
    print(na[i])
    '''

'''
na = " pytjone is my favourite programming language"

for i in na:
    print(i)
'''
'''s = 100
for i in range(s):
    print("SUMO")'''


###################
#Q1
'''int = int(input("How many times, you need to print"))
for i in range(int):
    print("Hello World")
'''
#Q2
'''n = int(input("how many time you need to qount "))
for i in range(1,n+1,1):
    print(i)'''

#Q3 reverse qount
'''
n = int(input("how many time you need to qount "))
for i in range(n,0,-1):
    print(i)
'''

#Q4 table

p = int(input("which table you want :- "))

for i in range(1,11):
    print(f"{p}*{i} = {p*i}")


####################      while loop-----> with condition
'''a = int(input("Enter your number"))
copy = a
rev = 0
while a>0:
    rev = (rev*10) + (a%10)
    a =a//10
print(rev)'''
#########
'''a = int(input("Enter your number"))
copy = a
rev = 0
while a>0:
    rev = (rev*10) + (a%10)
    a =a//10

if copy == rev:
    print("is a palidroic number")
else:
    print(" is not a palidroic number")'''


################ game
'''import random
num = random.randint(1,5)
tries = 0

while True:
    guess = int(input("please guess your number between 1 and 5"))
    if num == guess:
        tries += 1
        print(f"you are right and you tried {tries} time ")
        break
    elif num > guess:
        tries += 1
        print("go little higher")
    elif num < guess:
        tries += 1
        print("go little lower")'''

############### Function
'''def pallindrome(a):
    rev = ""
    for i in range(len(a)-1, -1, -1):
        rev +=a[i]

    if rev == a:
        print(f"{a} is a pallindrome")
    else:
        print(f"{a} is not a pallindrome")

word = input("Enter a word")
pallindrome(word)
'''
#####create function
'''def sumo():
    print("Hi! once upon a time i loved you sumo! but now!!!!!!!!!!!!")

sumo()'''

###sum with function
'''def sum(a,b):
    print(f"This is the sum of your two numbers {a+b}")

s = int(input("Enter your number"))
d = int(input("Enter your number"))

sum(s,d)
'''
################# data structure --> list/tuple/dictionory/set
####list---> mutable/duplicates/orderd/heterogenous
'''aa = [1,2,3,4,5,6,6,6,6,True,False,print()]
#print(aa[6:12])
for i in aa:
    print(i)
'''
#l = [1,2,3,4,6,6,5,6]
###append---->add any int in list
'''
l.append(7)
l.append(8)
l.append(9)
l.append(int(input("give")))
print(l)'''
###insert--->insert anything in specific place
'''l.insert(6,7)
l.insert(7,int(input("give")))
print(l)'''
###extend--->add multipple elements in list []
'''l.extend([7,8,9])
l.extend([7,8,9,int(input("give"))])
print(l)'''
###--->remove anything
'''l.remove(6)
print(l)'''
###pop--->remove and stores the element at index 
'''popped_item = l.pop(5)
print(f"removed {popped_item}")
print(l)'''
###index---> find the index
'''index = l.index(5)
print(index)'''

###count--->counts how many specific elements has
'''ount = l.count(6)
print(ount)'''

###sort ---> sorts the list in ascending order
'''l.sort()
print(l)'''
# Greatest element
'''max_value = max(numbers)'''
###reverse ---> reverse  the list
'''l.reverse()
print(l)'''
###copy ---> creates a copy of the list
'''l_n = l.copy()
print(l_n)'''
###clear ---> remove all elements of list 
'''l_n = l.copy() #for learn
l_n.clear()
print("Original list:", l)
print("Cleared Copy list:", l_n)
'''
##############List question
#q1 positive and negative number find
'''l = [10, -5, 23, -12, 0, 7, -3, 15, -8]
print("The positive number is")
for i in l:
    if i>=0:
        print(i)
print("The negative number is")
for i in l:
    if i<0:
     print(i)'''
#q2 mean of list or gor 
'''l = [12, 15, 20, 10, 18, 25, 30]
sum = 0

for i in l:
    sum += i

print(sum/len(l))'''
#q3 Find the greatest element and print its index too?
'''l = [12, 45, 7, 30, 89, 23, 89]

largest = l[0]
index = 0

for i in range(len(l)):
    if l[i]>largest:
        largest = l[i]
        index = i
print(f"Your largest number is {largest} and your index is {index}")'''
#q4  Find the second greatest element?
'''l = [12, 45, 7, 30, 89, 23, 119]
largest = l[0]
sec_largest = l[0]

for i in l:
    if i>largest:
        sec_largest = largest
        largest = i
    elif i > sec_largest:
        sec_largest = i

print(f"Second largest is {sec_largest} and largest is {largest}")'''
#q5 Check if List is sorted or not.
'''a = [12, 45, 7, 30, 89, 23, 119]

for i in range(len(a)-1):
    if a[i] < a[i+1]:
        continue
    else:
        print("your list is not sorted")
        break
else:
    print("your list is sorted")
'''
#####################TUPLE--> types- Immutable/Duplicates/Ordered/Heterogenous
'''t = (5,2,8,9,6,7,1,4,3)

index = t.index(3)#index number find
print(index)

count_5 = t.count(5)#how many specific element has
print(count_5)'''



