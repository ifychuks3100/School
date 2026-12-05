import csv


def calculate_total(scores):
    """Calculate and return the total of all subject scores."""
    return sum(scores)


def calculate_average(scores):
    """Calculate and return the average of all subject scores."""
    return calculate_total(scores) / len(scores)


def get_grade(average):
    """Determine and return a letter grade from an average."""
    if average < 40:
        return "F"
    elif average < 45:
        return "E"
    elif average < 50:
        return "D"
    elif average < 60:
        return "C"
    elif average < 70:
        return "B"
    else:
        return "A"


def create_student(name, age, gender, scores):
    """Create and return a student dictionary."""
    total = calculate_total(scores)
    average = calculate_average(scores)
    grade = get_grade(average)

    student = {
        "name": name,
        "age": age,
        "gender": gender,
        "scores": scores,
        "total": total,
        "average": average,
        "grade": grade
    }

    return student


def find_student(students, name):
    """Find and return a student by name."""
    for student in students:
        if student["name"].lower() == name.lower():
            return student

    return None


def calculate_class_average(students):
    """Calculate and return the average of all students."""
    if len(students) == 0:
        return 0

    total = 0

    for student in students:
        total += student["average"]

    return total / len(students)


def find_highest_average(students):
    """Find and return the student with the highest average."""
    if len(students) == 0:
        return None

    highest = students[0]

    for student in students:
        if student["average"] > highest["average"]:
            highest = student

    return highest


def find_lowest_average(students):
    """Find and return the student with the lowest average."""
    if len(students) == 0:
        return None

    lowest = students[0]

    for student in students:
        if student["average"] < lowest["average"]:
            lowest = student

    return lowest


def count_grades(students):
    """Count how many students received each grade."""
    grade_counts = {
        "A": 0,
        "B": 0,
        "C": 0,
        "D": 0,
        "E": 0,
        "F": 0
    }

    for student in students:
        grade = student["grade"]
        grade_counts[grade] += 1

    return grade_counts


def add_student(students):
    """Get information from the user and add a student."""
    print("\n--- Add Student ---")

    name = input("Name: ").title()
    age = int(input("Age: "))
    gender = input("Gender: ").capitalize()

    print("\nEnter subject scores:")

    mathematics = float(input("Mathematics: "))
    english = float(input("English: "))
    physics = float(input("Physics: "))
    chemistry = float(input("Chemistry: "))
    computer_science = float(input("Computer Science: "))

    scores = [
        mathematics,
        english,
        physics,
        chemistry,
        computer_science
    ]

    student = create_student(name, age, gender, scores)

    students.append(student)

    print(f"{name} added successfully.")


def display_student(student):
    """Display one student's information."""
    print(f"""
----------------------------------------
Name: {student["name"]}
Age: {student["age"]}
Gender: {student["gender"]}
----------------------------------------
Mathematics: {student["scores"][0]}
English: {student["scores"][1]}
Physics: {student["scores"][2]}
Chemistry: {student["scores"][3]}
Computer Science: {student["scores"][4]}
----------------------------------------
Total: {student["total"]}
Average: {student["average"]:.2f}
Grade: {student["grade"]}
----------------------------------------
""")


def view_students(students):
    """Display all student records."""
    if len(students) == 0:
        print("\nNo student records found.")
        return

    print("\n---------------- STUDENTS ----------------")

    for number, student in enumerate(students, 1):
        print(
            f"{number}. {student['name']} | "
            f"Average: {student['average']:.2f} | "
            f"Grade: {student['grade']}"
        )

    print("------------------------------------------")


def search_student(students):
    """Search for a student and display the result."""
    name = input("\nEnter student name: ")

    student = find_student(students, name)

    if student is None:
        print("\nStudent record not found.")
    else:
        display_student(student)


def delete_student(students):
    """Delete a student from the list."""
    name = input("\nEnter student name: ")

    student = find_student(students, name)

    if student is None:
        print("\nStudent record not found.")
        return

    students.remove(student)

    print(f"{student['name']} deleted successfully.")


def display_statistics(students):
    """Display class performance statistics."""
    if len(students) == 0:
        print("\nThere are no student records.")
        return

    highest = find_highest_average(students)
    lowest = find_lowest_average(students)
    class_average = calculate_class_average(students)
    grade_counts = count_grades(students)

    print("""
========= CLASS STATISTICS =========
""")

    print(f"Number of students: {len(students)}")

    print(f"""
Highest average: {highest["average"]:.2f}
Student: {highest["name"]}

Lowest average: {lowest["average"]:.2f}
Student: {lowest["name"]}

Class average: {class_average:.2f}
""")

    print("Grade distribution:")

    for grade in grade_counts:
        print(f"Students with {grade}: {grade_counts[grade]}")


def save_students(students, filename):
    """Save student records to a CSV file."""
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Name",
            "Age",
            "Gender",
            "Mathematics",
            "English",
            "Physics",
            "Chemistry",
            "Computer Science",
            "Total",
            "Average",
            "Grade"
        ])

        for student in students:
            writer.writerow([
                student["name"],
                student["age"],
                student["gender"],
                student["scores"][0],
                student["scores"][1],
                student["scores"][2],
                student["scores"][3],
                student["scores"][4],
                student["total"],
                student["average"],
                student["grade"]
            ])

    return True


def read_students(filename):
    """Read student records from a CSV file."""
    students = []

    try:
        with open(filename, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                scores = [
                    float(row["Mathematics"]),
                    float(row["English"]),
                    float(row["Physics"]),
                    float(row["Chemistry"]),
                    float(row["Computer Science"])
                ]

                student = create_student(
                    row["Name"],
                    int(row["Age"]),
                    row["Gender"],
                    scores
                )

                students.append(student)

    except FileNotFoundError:
        pass

    return students


def main():
    """Run the Student Academic Performance Management System."""

    filename = "students.csv"

    students = read_students(filename)

    print("Student records loaded successfully.")

    option = ""

    while option != "8":

        print("""
==================================================
       STUDENT ACADEMIC PERFORMANCE SYSTEM
==================================================

1. Add Student
2. View All Students
3. Search Student
4. Delete Student
5. Calculate Statistics
6. Save Records
7. Reload Records
8. Exit
""")

        option = input("Choose an option: ")

        if option == "1":
            add_student(students)

        elif option == "2":
            view_students(students)

        elif option == "3":
            search_student(students)

        elif option == "4":
            delete_student(students)

        elif option == "5":
            display_statistics(students)

        elif option == "6":
            save_students(students, filename)
            print("\nStudent records saved successfully.")

        elif option == "7":
            students = read_students(filename)
            print("\nStudent records reloaded successfully.")

        elif option == "8":
            print("\nThank you for using the Student Academic Performance System.")

        else:
            print("\nInvalid option.")


if __name__ == "__main__":
    main()