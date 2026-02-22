#Advanced Shopping Cart Simulator 🛒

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