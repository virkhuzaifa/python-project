
books = ["Python", "Java", "C++", "HTML", "Data Science"]

borrowed_books = set()
book_prices = {
    "bio": 1200,
    "physics": 1500,
    "Chemistry": 1300,
    "math": 800,
    "urdu ": 2000
}

categories = ("Programming", "Web Development", "Database", "AI")

def menu():
    print("\n====== Library Management System ======")
    print("1. View Books")
    print("2. Borrow Book")
    print("3. Return Book")
    print("4. Search Book")
    print("5. View Categories")
    print("6. Exit")

while True:

    menu()

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\nAvailable Books:")
        for book in books:
            if book not in borrowed_books:
                print(book, "- Rs.", book_prices[book])

    elif choice == "2":
        book = input("Enter book name to borrow: ")

        if book in books:
            if book not in borrowed_books:
                borrowed_books.add(book)
                print(book, "borrowed successfully.")
            else:
                print(book, "is already borrowed.")
        else:
            print("Book not found.")

    elif choice == "3":
        book = input("Enter book name to return: ")

        if book in borrowed_books:
            borrowed_books.remove(book)
            print(book, "returned successfully.")
        else:
            print("This book was not borrowed.")
    elif choice == "4":
        book = input("Enter book name to search: ")

        if book in books:
            print("Book Found!")
            print("Book Name :", book)
            print("Price     : Rs.", book_prices[book])

            if book in borrowed_books:
                print("Status    : Borrowed")
            else:
                print("Status    : Available")
        else:
            print("Book not found.")

    elif choice == "5":
        print("\nBook Categories:")
        for category in categories:
            print(category)

    elif choice == "6":
        print("Thank you for using the Library Management System.")
        break
    else:
        print("Invalid choice! Please try again.")