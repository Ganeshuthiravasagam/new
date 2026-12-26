
students = []

def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


def add_student():
    name = input("Enter student name: ")
    mark = float(input("Enter mark: "))

    if mark < 0 or mark > 100:
        print("Invalid mark!")
    else:
        grade = get_grade(mark)
        students.append([name, mark, grade])
        print("Student added successfully!")


def show_results():
    if len(students) == 0:
        print("No student records!")
        return

    print("\nName\tMark\tGrade")

    marks = []

    for student in students:
        print(student[0], "\t", student[1], "\t", student[2])
        marks.append(student[1])

    print("Average:", sum(marks) / len(marks))
    print("Highest:", max(marks))
    print("Lowest:", min(marks))


while True:
    print("\n1. Add Student")
    print("2. Show Results")
    print("3. Quit")

    choice = input("Enter your choice: ")

    try:
        if choice == "1":
            add_student()

        elif choice == "2":
            show_results()

        elif choice == "3":
            print("Thank you!")
            break

        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter a valid mark!")