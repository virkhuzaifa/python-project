cart = []

while True:
    print("\nShopping Cart")
    print("1. Add Item")
    print("2. Remove Item")
    print("3. View Items")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        item = input("Enter item to add: ")
        cart.append(item)
        print(item, "added to cart.")

    elif choice == "2":
        item = input("Enter item to remove: ")
        if item in cart:
            cart.remove(item)
            print(item, "removed from cart.")
        else:
            print("Item not found.")

    elif choice == "3":
        print("Items in Cart:")
        if len(cart) == 0:
            print("Cart is empty.")
        else:
            for item in cart:
                print(item)

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice. Try again.")