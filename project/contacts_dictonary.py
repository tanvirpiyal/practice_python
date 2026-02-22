#contacts_dictionary

#dictionary empty list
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