#question challange
#q1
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

print(f"Your score is {score}/3 🎉")