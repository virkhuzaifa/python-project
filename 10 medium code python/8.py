from array import array
products = ["Laptop", "Mouse", "Keyboard"]
quantities = {
    "Laptop": 15,
    "Mouse": 40,
    "Keyboard": 25
}

suppliers = ("Dell", "HP", "Lenovo", "Asus")


product_codes = array('i', [101, 102, 103])


def menu():
    print("\n===== Inventory Management System =====")
    print("1. Add Product")
    print("2. Delete Product")
    print("3. Search Product")
    print("4. Update Quantity")
    print("5. Display All Products")
    print("6. Highest Quantity")
    print("7. Lowest Quantity")
    print("8. Remove Duplicate Products")
    print("9. Show Suppliers")
    print("10. Show Product Codes")
    print("11. Exit")


# -----------------------------
# Main Program
# -----------------------------
while True:

    menu()

    choice = input("Enter Your Choice: ")

    if choice == "1":
        product = input("Enter Product Name: ").title()
        quantity = int(input("Enter Quantity: "))
        code = int(input("Enter Product Code: "))

        products.append(product)
        quantities[product] = quantity
        product_codes.append(code)

        print("Product Added Successfully!")

    elif choice == "2":
        product = input("Enter Product Name: ").title()

        if product in products:
            index = products.index(product)

            products.remove(product)
            del quantities[product]
            product_codes.pop(index)

            print("Product Deleted Successfully!")
        else:
            print("Product Not Found!")

    elif choice == "3":
        product = input("Enter Product Name: ").title()

        if product in products:
            index = products.index(product)

            print("\nProduct Found")
            print("Name     :", product)
            print("Code     :", product_codes[index])
            print("Quantity :", quantities[product])
        else:
            print("Product Not Found!")

 
    elif choice == "4":
        product = input("Enter Product Name: ").title()

        if product in quantities:
            new_quantity = int(input("Enter New Quantity: "))
            quantities[product] = new_quantity
            print("Quantity Updated Successfully!")
        else:
            print("Product Not Found!")

    elif choice == "5":
        print("\n----- Product List -----")

        for i in range(len(products)):
            print("Code     :", product_codes[i])
            print("Product  :", products[i])
            print("Quantity :", quantities[products[i]])
            print("------------------------")

    elif choice == "6":
        highest = max(quantities.values())

        print("\nProduct with Highest Quantity:")
        for product, quantity in quantities.items():
            if quantity == highest:
                print(product, ":", quantity)

    elif choice == "7":
        lowest = min(quantities.values())

        print("\nProduct with Lowest Quantity:")
        for product, quantity in quantities.items():
            if quantity == lowest:
                print(product, ":", quantity)
    elif choice == "8":
        products = list(set(products))
        print("Duplicate Products Removed Successfully!")
    elif choice == "9":
        print("\nSuppliers:")
        for supplier in suppliers:
            print(supplier)

    elif choice == "10":
        print("\nProduct Codes:")
        for code in product_codes:
            print(code)
    elif choice == "11":
        print("Thank You!")
        print("Program Closed Successfully.")
        break
    else:
        print("Invalid Choice! Please Try Again.")