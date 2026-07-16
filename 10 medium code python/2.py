
books = ["Python", "Java", "C++", "HTML"]
borrowed = set()
categories = ("Programming", "Database", "Web", "AI")
prices = {
    "Python": 1000,
    "Java": 1200,
    "C++": 1100,
    "HTML": 800
}

while True:

    print("\n===== Library Management System =====")
    print("1. Add Book")
    print("2. Remove Book")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Search Book")
    print("6. Display All Books")
    print("7. Count Total Books")
    print("8. Remove Duplicate Books")
    print("9. Show Categories")
    print("10. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        book = input("Enter Book Name: ").title()
        price = int(input("Enter Book Price: "))

        books.append(book)
        prices[book] = price

        print("Book Added Successfully!")

    elif choice == "2":
        book = input("Enter Book Name: ").title()

        if book in books:
            books.remove(book)

            if book in prices:
                del prices[book]

            borrowed.discard(book)

            print("Book Removed Successfully!")
        else:
            print("Book Not Found!")

    elif choice == "3":
        book = input("Enter Book Name: ").title()

        if book in books:
            if book not in borrowed:
                borrowed.add(book)
                print("Book Borrowed Successfully!")
            else:
                print("Book Already Borrowed!")
        else:
            print("Book Not Found!")

    elif choice == "4":
        book = input("Enter Book Name: ").title()

        if book in borrowed:
            borrowed.remove(book)
            print("Book Returned Successfully!")
        else:
            print("Book Was Not Borrowed!")
    elif choice == "5":
        book = input("Enter Book Name: ").title()

        if book in books:
            print("Book Found")
            print("Price:", prices[book])

            if book in borrowed:
                print("Status: Borrowed")
            else:
                print("Status: Available")
        else:
            print("Book Not Found!")

    elif choice == "6":
        print("\nBooks in Library:")

        for book in books:
            print(book, "- Rs.", prices[book])

    elif choice == "7":
        print("Total Books =", len(books))
    elif choice == "8":
        books = list(set(books))
        print("Duplicate Books Removed Successfully!")
    elif choice == "9":
        print("\nBook Categories:")

        for category in categories:
            print(category)

    elif choice == "10":
        print("Thank You!")
        print("Program Closed Successfully.")
        break
    else:
        print("Invalid Choice! Please Try Again.")