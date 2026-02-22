#multipication table

#input
number = int(input("Choose a number "))

print("The table is:")

#table
for i in range(1,11):
    print(f"{number} * {i} = {number*i}")