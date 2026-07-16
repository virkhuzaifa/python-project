from array import array
students = ["Ali", "Ahmed", "Huzaifa"]
ages = array('i', [20, 21, 19])
subjects = ("English", "Math", "Science")
marks = {
    "Ali": 85,
    "Ahmed": 92,
    "Huzaifa": 78
}
def menu():
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Delete Student")
    print("3. Search Student")
    print("4. Update Marks")
    print("5. Display All Students")
    print("6. Count Total Students")
    print("7. Highest Marks")
    print("8. Lowest Marks")
    print("9. Remove Duplicate Names")
    print("10. Show Subjects")
    print("11. Exit")


def add_student():
    name = input("Enter Student Name: ").title()

    if name in students:
        print("Student already exists!")
        return

    age = int(input("Enter Age: "))
    mark = int(input("Enter Marks: "))

    students.append(name)
    ages.append(age)
    marks[name] = mark

    print("Student Added Successfully!")


def delete_student():
    name = input("Enter Student Name to Delete: ").title()

    if name in students:
        index = students.index(name)

        students.remove(name)
        ages.pop(index)
        del marks[name]

        print("Student Deleted Successfully!")
    else:
        print("Student Not Found!")


def search_student():
    name = input("Enter Student Name: ").title()

    if name in students:
        index = students.index(name)

        print("\nStudent Found")
        print("Name :", name)
        print("Age  :", ages[index])
        print("Marks:", marks[name])
    else:
        print("Student Not Found!")


def update_marks():
    name = input("Enter Student Name: ").title()

    if name in marks:
        new_marks = int(input("Enter New Marks: "))
        marks[name] = new_marks
        print("Marks Updated Successfully!")
    else:
        print("Student Not Found!")


def display_students():
    print("\n----- Student Records -----")

    for i in range(len(students)):
        print("Name :", students[i])
        print("Age  :", ages[i])
        print("Marks:", marks[students[i]])
        print("--------------------------")


def count_students():
    print("Total Students =", len(students))


def highest_marks():
    highest = max(marks.values())

    print("\nHighest Marks:")
    for name, mark in marks.items():
        if mark == highest:
            print(name, ":", mark)


def lowest_marks():
    lowest = min(marks.values())

    print("\nLowest Marks:")
    for name, mark in marks.items():
        if mark == lowest:
            print(name, ":", mark)


def remove_duplicates():
    unique_students = list(set(students))

    print("\nStudents After Removing Duplicates:")
    for student in unique_students:
        print(student)


def show_subjects():
    print("\nSubjects:")
    for subject in subjects:
        print(subject)

while True:

    menu()

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        delete_student()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_marks()

    elif choice == "5":
        display_students()

    elif choice == "6":
        count_students()

    elif choice == "7":
        highest_marks()

    elif choice == "8":
        lowest_marks()

    elif choice == "9":
        remove_duplicates()

    elif choice == "10":
        show_subjects()

    elif choice == "11":
        print("Thank You! Program Closed.")
        break

    else:
        print("Invalid Choice! Please Try Again.")