from array import array

employees = ["Ali", "Ahmed", "Huzaifa"]

emp_ids = array('i', [101, 102, 103])
departments = ("HR", "IT", "Finance", "Marketing")

salaries = {
    "Ali": 50000,
    "Ahmed": 65000,
    "Huzaifa": 45000
}

def menu():
    print("\n===== Employee Record System =====")
    print("1. Add Employee")
    print("2. Delete Employee")
    print("3. Search Employee")
    print("4. Update Salary")
    print("5. Display All Employees")
    print("6. Highest Salary")
    print("7. Lowest Salary")
    print("8. Show Departments")
    print("9. Exit")


def add_employee():
    name = input("Enter Employee Name: ").title()

    if name in employees:
        print("Employee already exists!")
        return

    emp_id = int(input("Enter Employee ID: "))
    salary = int(input("Enter Salary: "))

    employees.append(name)
    emp_ids.append(emp_id)
    salaries[name] = salary

    print("Employee Added Successfully!")


def delete_employee():
    name = input("Enter Employee Name to Delete: ").title()

    if name in employees:
        index = employees.index(name)

        employees.remove(name)
        emp_ids.pop(index)
        del salaries[name]

        print("Employee Deleted Successfully!")
    else:
        print("Employee Not Found!")


def search_employee():
    name = input("Enter Employee Name: ").title()

    if name in employees:
        index = employees.index(name)

        print("\nEmployee Found")
        print("Name   :", name)
        print("ID     :", emp_ids[index])
        print("Salary :", salaries[name])
    else:
        print("Employee Not Found!")


def update_salary():
    name = input("Enter Employee Name: ").title()

    if name in salaries:
        new_salary = int(input("Enter New Salary: "))
        salaries[name] = new_salary
        print("Salary Updated Successfully!")
    else:
        print("Employee Not Found!")


def display_employees():
    print("\n----- Employee Records -----")

    for i in range(len(employees)):
        print("ID     :", emp_ids[i])
        print("Name   :", employees[i])
        print("Salary :", salaries[employees[i]])
        print("---------------------------")


def highest_salary():
    highest = max(salaries.values())

    print("\nHighest Salary:")
    for name, salary in salaries.items():
        if salary == highest:
            print(name, ":", salary)


def lowest_salary():
    lowest = min(salaries.values())

    print("\nLowest Salary:")
    for name, salary in salaries.items():
        if salary == lowest:
            print(name, ":", salary)


def show_departments():
    print("\nDepartments:")
    for department in departments:
        print(department)


while True:

    menu()

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_employee()

    elif choice == "2":
        delete_employee()

    elif choice == "3":
        search_employee()

    elif choice == "4":
        update_salary()

    elif choice == "5":
        display_employees()

    elif choice == "6":
        highest_salary()

    elif choice == "7":
        lowest_salary()

    elif choice == "8":
        show_departments()

    elif choice == "9":
        print("Thank You! Program Closed.")
        break

    else:
        print("Invalid Choice! Please Try Again.")