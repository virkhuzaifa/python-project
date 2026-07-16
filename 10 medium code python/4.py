
cart = []

categories = ("Electronics", "Clothing", "Food", "Books")

prices = {
    "Laptop": 80000,
    "Mobile": 50000,
    "Shirt": 2000,
    "Book": 1000,
    "Shoes": 3500
}


def menu():
    print("\n===== Shopping Cart System =====")
    print("1. Add Product")
    print("2. Remove Product")
    print("3. Search Product")
    print("4. View Cart")
    print("5. Calculate Total Bill")
    print("6. Remove Duplicate Products")
    print("7. Show Categories")
    print("8. Exit")


while True:

    menu()

    choice = input("Enter Your Choice: ")

    if choice == "1":
        product = input("Enter Product Name: ").title()

        if product in prices:
            cart.append(product)
            print(product, "added to cart.")
        else:
            print("Product Not Available!")

    elif choice == "2":
        product = input("Enter Product Name: ").title()

        if product in cart:
            cart.remove(product)
            print(product, "removed from cart.")
        else:
            print("Product Not Found in Cart!")

    elif choice == "3":
        product = input("Enter Product Name: ").title()

        if product in cart:
            print(product, "is in your cart.")
        else:
            print(product, "is not in your cart.")

    elif choice == "4":
        if len(cart) == 0:
            print("Your cart is empty.")
        else:
            print("\nProducts in Cart:")
            for product in cart:
                print(product, "- Rs.", prices[product])

    elif choice == "5":
        total = 0

        for product in cart:
            total += prices[product]

        print("Total Bill = Rs.", total)

    elif choice == "6":
        cart = list(set(cart))
        print("Duplicate Products Removed Successfully!")

    elif choice == "7":
        print("\nProduct Categories:")
        for category in categories:
            print(category)

    
    elif choice == "8":
        print("Thank You for Shopping!")
        break

   
    else:
        print("Invalid Choice! Please Try Again.")