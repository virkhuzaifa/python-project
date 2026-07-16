students = []
for i in range(5):
    name = input(f"Enter name of student {i + 1}: ")
    marks = int(input(f"Enter marks of {name}: "))

    student = {
        "name": name,
        "marks": marks
    }
students.append(student)
print("\nStudent Records")
for student in students:
    print("Name:", student["name"], "| Marks:", student["marks"])

highest = students[0]
for student in students:
    if student["marks"] > highest["marks"]:
        highest = student
print("\n--- Highest Marks ---")
print("Name:", highest["name"])
print("Marks:", highest["marks"])