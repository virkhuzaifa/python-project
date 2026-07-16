from array import array


contacts = ["Ali", "Ahmed", "Huzaifa"]

phone_numbers = {
    "Ali": "03001234567",
    "Ahmed": "03111234567",
    "Huzaifa": "03221234567"
}


groups = ("Family", "Friends", "Office", "College")


favorite_ids = array('i', [101, 102, 103])
def menu():
    print("\n===== Contact Book =====")
    print("1. Add Contact")
    print("2. Delete Contact")
    print("3. Search Contact")
    print("4. Update Phone Number")
    print("5. Display All Contacts")
    print("6. Count Contacts")
    print("7. Remove Duplicate Contacts")
    print("8. Show Contact Groups")
    print("9. Show Favorite Contact IDs")
    print("10. Exit")

while True:

    menu()

    choice = input("Enter Your Choice: ")

   
    if choice == "1":
        name = input("Enter Contact Name: ").title()
        phone = input("Enter Phone Number: ")

        contacts.append(name)
        phone_numbers[name] = phone

        print("Contact Added Successfully!")

    # Delete Contact
    elif choice == "2":
        name = input("Enter Contact Name: ").title()

        if name in contacts:
            contacts.remove(name)
            del phone_numbers[name]
            print("Contact Deleted Successfully!")
        else:
            print("Contact Not Found!")

   
    elif choice == "3":
        search = input("Enter Contact Name: ").title()

        found = False

        for contact in contacts:
            if contact.startswith(search):
                print("\nContact Found")
                print("Name :", contact)
                print("Phone:", phone_numbers[contact])
                found = True

        if found == False:
            print("Contact Not Found!")

    elif choice == "4":
        name = input("Enter Contact Name: ").title()

        if name in phone_numbers:
            new_phone = input("Enter New Phone Number: ")
            phone_numbers[name] = new_phone
            print("Phone Number Updated Successfully!")
        else:
            print("Contact Not Found!")

  
    elif choice == "5":
        print("\n----- Contact List -----")

        for contact in contacts:
            print(contact, "-", phone_numbers[contact])

    elif choice == "6":
        print("Total Contacts =", len(contacts))
    elif choice == "7":
        contacts = list(set(contacts))
        print("Duplicate Contacts Removed Successfully!")

    elif choice == "8":
        print("\nContact Groups:")
        for group in groups:
            print(group)


    elif choice == "9":
        print("\nFavorite Contact IDs:")
        for contact_id in favorite_ids:
            print(contact_id)

  
    elif choice == "10":
        print("Thank You!")
        print("Program Closed Successfully.")
        break

    else:
        print("Invalid Choice! Please Try Again.")