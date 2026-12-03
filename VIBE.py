# Ricky L Barnum Jr
# CIS261
# Student Grade Calculator

# Ricky L Barnum Jr
# CIS261
# Option B - Student Grade Calculator


class Student:
    """Represents one student and the student's grades."""

    def __init__(self, name, student_id, test1, test2, test3):
        self.name = name
        self.student_id = student_id
        self.test1 = float(test1)
        self.test2 = float(test2)
        self.test3 = float(test3)

        self.average = self.calculate_average()
        self.grade = self.calculate_grade()

    def calculate_average(self):
        """Calculate and return the average of three test scores."""
        return (self.test1 + self.test2 + self.test3) / 3

    def calculate_grade(self):
        """Calculate and return the letter grade."""
        if self.average >= 90:
            return "A"
        elif self.average >= 80:
            return "B"
        elif self.average >= 70:
            return "C"
        elif self.average >= 60:
            return "D"
        else:
            return "F"

    def to_file_string(self):
        """Return the student data in pipe-delimited format."""
        return (
            f"{self.name}|"
            f"{self.student_id}|"
            f"{self.test1:.2f}|"
            f"{self.test2:.2f}|"
            f"{self.test3:.2f}|"
            f"{self.average:.2f}|"
            f"{self.grade}"
        )


def get_test_score(prompt):
    """Get and validate a test score between 0 and 100."""
    while True:
        try:
            score = float(input(prompt))

            if score < 0 or score > 100:
                print("Score must be between 0 and 100.")
            else:
                return score

        except ValueError:
            print("Invalid entry. Please enter a numeric score.")


def add_student(students):
    """Add a new student record."""
    print("\n" + "=" * 60)
    print("ADD NEW STUDENT")
    print("=" * 60)

    name = input("Enter student name or ESC to finish: ").strip()

    if name.upper() == "ESC":
        return False

    while name == "":
        print("Student name cannot be blank.")
        name = input(
            "Enter student name or ESC to finish: "
        ).strip()

        if name.upper() == "ESC":
            return False

    student_id = input("Enter student ID: ").strip()

    while student_id == "":
        print("Student ID cannot be blank.")
        student_id = input("Enter student ID: ").strip()

    test1 = get_test_score("Enter Test 1 score: ")
    test2 = get_test_score("Enter Test 2 score: ")
    test3 = get_test_score("Enter Test 3 score: ")

    student = Student(
        name,
        student_id,
        test1,
        test2,
        test3
    )

    students.append(student)

    print("\nStudent added successfully!")
    print(f"Student: {student.name}")
    print(f"Average: {student.average:.2f}")
    print(f"Letter Grade: {student.grade}")

    return True


def display_all_students(students):
    """Display all students in a formatted table."""
    print("\n" + "=" * 90)
    print("STUDENT GRADE REPORT")
    print("=" * 90)

    if len(students) == 0:
        print("No student records found.")
        return

    print(
        f"{'Name':<20}"
        f"{'ID':<12}"
        f"{'Test 1':>10}"
        f"{'Test 2':>10}"
        f"{'Test 3':>10}"
        f"{'Average':>12}"
        f"{'Grade':>10}"
    )

    print("-" * 90)

    for student in students:
        print(
            f"{student.name:<20}"
            f"{student.student_id:<12}"
            f"{student.test1:>10.2f}"
            f"{student.test2:>10.2f}"
            f"{student.test3:>10.2f}"
            f"{student.average:>12.2f}"
            f"{student.grade:>10}"
        )

    print("=" * 90)


def calculate_class_statistics(students):
    """Calculate and display class statistics."""
    print("\n" + "=" * 60)
    print("CLASS STATISTICS")
    print("=" * 60)

    if len(students) == 0:
        print("No student records available.")
        return

    averages = [
        student.average
        for student in students
    ]

    highest_average = max(averages)
    lowest_average = min(averages)
    class_average = sum(averages) / len(averages)

    print(f"Number of Students: {len(students)}")
    print(f"Highest Average:    {highest_average:.2f}")
    print(f"Lowest Average:     {lowest_average:.2f}")
    print(f"Class Average:      {class_average:.2f}")
    print("=" * 60)


def search_student(students):
    """Search for a student by name."""
    if len(students) == 0:
        print("\nNo student records available.")
        return

    search_name = input(
        "\nEnter student name to search: "
    ).strip().lower()

    matches = []

    for student in students:
        if student.name.lower() == search_name:
            matches.append(student)

    if len(matches) == 0:
        print("\nNo student found with that name.")
        return

    print("\n" + "=" * 60)
    print("SEARCH RESULTS")
    print("=" * 60)

    for student in matches:
        print(f"Name:       {student.name}")
        print(f"Student ID: {student.student_id}")
        print(f"Test 1:     {student.test1:.2f}")
        print(f"Test 2:     {student.test2:.2f}")
        print(f"Test 3:     {student.test3:.2f}")
        print(f"Average:    {student.average:.2f}")
        print(f"Grade:      {student.grade}")
        print("-" * 60)


def save_students_to_file(students, filename):
    """Save all student records to a text file."""
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for student in students:
                file.write(student.to_file_string() + "\n")

        print(
            f"\n{len(students)} student record(s) "
            f"saved to {filename}."
        )

    except OSError as error:
        print(f"\nError saving student records: {error}")


def load_students_from_file(filename):
    """Load student records from a text file."""
    students = []

    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, 1):
                line = line.strip()

                if line == "":
                    continue

                try:
                    parts = line.split("|")

                    if len(parts) != 7:
                        print(
                            f"Skipping invalid record "
                            f"on line {line_number}."
                        )
                        continue

                    student = Student(
                        parts[0],
                        parts[1],
                        float(parts[2]),
                        float(parts[3]),
                        float(parts[4])
                    )

                    students.append(student)

                except ValueError:
                    print(
                        f"Skipping invalid record "
                        f"on line {line_number}."
                    )

    except FileNotFoundError:
        # The file will be created when the user saves.
        pass

    except OSError as error:
        print(f"\nError loading student records: {error}")

    return students


def display_menu():
    """Display the main menu."""
    print("\n" + "=" * 60)
    print("OPTION B - STUDENT GRADE CALCULATOR")
    print("=" * 60)
    print("1. Add New Student")
    print("2. Display All Students")
    print("3. Search Student by Name")
    print("4. View Class Statistics")
    print("5. Save and Exit")
    print("=" * 60)


def main():
    """Run the Student Grade Calculator program."""
    filename = "student_grades.txt"

    print("=" * 60)
    print("WELCOME TO THE STUDENT GRADE CALCULATOR")
    print("=" * 60)

    students = load_students_from_file(filename)

    if len(students) > 0:
        print(
            f"{len(students)} existing student record(s) loaded."
        )

    while True:
        display_menu()

        choice = input(
            "Select an option (1-5) or enter ESC to exit: "
        ).strip()

        if choice.upper() == "ESC":
            save_students_to_file(students, filename)
            print(
                "\nThank you for using the "
                "Student Grade Calculator!"
            )
            break

        elif choice == "1":
            while True:
                added = add_student(students)

                if not added:
                    break

                another_student = input(
                    "\nWould you like to add another "
                    "student? (yes/no): "
                ).strip().lower()

                if another_student not in ("yes", "y"):
                    break

        elif choice == "2":
            display_all_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            calculate_class_statistics(students)

        elif choice == "5":
            save_students_to_file(students, filename)
            print(
                "\nThank you for using the "
                "Student Grade Calculator!"
            )
            break

        else:
            print(
                "\nInvalid selection. "
                "Please enter 1-5 or ESC."
            )


if __name__ == "__main__":
    main()