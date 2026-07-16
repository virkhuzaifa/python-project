employees = {
    101: "Fayzan",
    102: "Kashif",
    103: "Huzaifa"
}

while True:
    print("\n===== Employee Management System =====")
    print("1. Show Employees")
    print("2. Search Employee")
    print("3. Add Employee")
    print("4. Delete Employee")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("\nEmployee List:")
        for emp_id, name in employees.items():
            print(emp_id, ":", name)

    elif choice == 2:
        emp_id = int(input("Enter Employee ID to search: "))

        if emp_id in employees:
            print("Employee Found:", employees[emp_id])
        else:
            print("Employee Not Found!")

    elif choice == 3:
        emp_id = int(input("Enter New Employee ID: "))
        name = input("Enter Employee Name: ")

        employees[emp_id] = name
        print("Employee Added Successfully!")

    elif choice == 4:
        emp_id = int(input("Enter Employee ID to delete: "))

        if emp_id in employees:
            del employees[emp_id]
            print("Employee Deleted Successfully!")
        else:
            print("Employee Not Found!")

    elif choice == 5:
        print("Program Ended.")
        break

    else:
        print("Invalid Choice! Please try again.")