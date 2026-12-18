#William Luttrell
#CIS261
#WK10 VIBE Coding
# Data structure choice: Option B - Student class


# ============================================================
# Student class
# ============================================================
class Student:
    def __init__(self, name, student_id, test1, test2, test3):
        self.name = name
        self.id = student_id
        self.test1 = float(test1)
        self.test2 = float(test2)
        self.test3 = float(test3)
        self.average = 0.0
        self.grade = ""

        # Average and grade are calculated automatically
        self.calculate_average()
        self.calculate_grade()

    def calculate_average(self):
        self.average = (self.test1 + self.test2 + self.test3) / 3

    def calculate_grade(self):
        if self.average >= 90:
            self.grade = "A"
        elif self.average >= 80:
            self.grade = "B"
        elif self.average >= 70:
            self.grade = "C"
        elif self.average >= 60:
            self.grade = "D"
        else:
            self.grade = "F"

    def to_file_string(self):
        return (f"{self.name}|{self.id}|{self.test1:.2f}|{self.test2:.2f}|"
                f"{self.test3:.2f}|{self.average:.2f}|{self.grade}")

    def __str__(self):
        return (f"{self.name:<20}{self.id:<10}{self.test1:>8.2f}"
                f"{self.test2:>8.2f}{self.test3:>8.2f}"
                f"{self.average:>10.2f}{self.grade:>7}")


# ============================================================
# Input functions
# ============================================================
def get_text(prompt):
    # Blank values and "|" are not allowed ("|" separates fields in the file)
    while True:
        value = input(prompt).strip()
        if value == "":
            print("This field cannot be blank.")
        elif "|" in value:
            print('The "|" character is not allowed.')
        else:
            return value


def get_score(prompt):
    while True:
        try:
            score = float(input(prompt))
            if 0 <= score <= 100:
                return score
            print("Score must be between 0 and 100.")
        except ValueError:
            print("Please enter a number.")


# ============================================================
# Feature functions
# ============================================================
def add_students(students):
    print("\n" + "=" * 50)
    print("ADD STUDENTS (type ESC as the name to stop)")
    print("=" * 50)
    added = 0
    while True:
        name = get_text("\nStudent name (or ESC to stop): ")
        if name.upper() == "ESC" or "\x1b" in name:
            break
        student_id = get_text("Student ID: ")
        test1 = get_score("Test 1 score: ")
        test2 = get_score("Test 2 score: ")
        test3 = get_score("Test 3 score: ")

        student = Student(name, student_id, test1, test2, test3)
        students.append(student)
        added += 1
        print(f"Added {student.name}: average {student.average:.2f}, "
              f"grade {student.grade}")
    print(f"\n{added} student(s) added.")


def display_header():
    print(f"{'Name':<20}{'ID':<10}{'Test 1':>8}{'Test 2':>8}{'Test 3':>8}"
          f"{'Average':>10}{'Grade':>7}")
    print("-" * 71)


def display_all_students(students):
    print("\n" + "=" * 71)
    print("ALL STUDENTS")
    print("=" * 71)
    if len(students) == 0:
        print("No student records found.")
        return
    display_header()
    for student in students:
        print(student)
    print("=" * 71)


def display_class_statistics(students):
    print("\n" + "=" * 50)
    print("CLASS STATISTICS")
    print("=" * 50)
    if len(students) == 0:
        print("No student records found.")
        return
    averages = [student.average for student in students]
    highest = max(students, key=lambda s: s.average)
    lowest = min(students, key=lambda s: s.average)
    class_average = sum(averages) / len(averages)
    print(f"Number of Students: {len(students)}")
    print(f"Highest Average:    {highest.average:.2f} ({highest.name})")
    print(f"Lowest Average:     {lowest.average:.2f} ({lowest.name})")
    print(f"Class Average:      {class_average:.2f}")
    print("=" * 50)


def search_student_by_name(students):
    search_name = input("\nEnter name to search: ").strip().lower()
    matches = []
    for student in students:
        if search_name in student.name.lower():
            matches.append(student)

    print("\n" + "=" * 71)
    print(f"SEARCH RESULTS FOR: {search_name}")
    print("=" * 71)
    if len(matches) == 0:
        print("No matching students found.")
        return
    display_header()
    for student in matches:
        print(student)
    print("=" * 71)


# ============================================================
# File functions
# ============================================================
def save_students_to_file(students, filename):
    try:
        with open(filename, 'w') as file:
            for student in students:
                file.write(student.to_file_string() + "\n")
        print(f"\nSaved {len(students)} student record(s) to {filename}")
    except Exception as e:
        print(f"\nError saving file: {e}")


def load_students_from_file(filename):
    students = []
    try:
        with open(filename, 'r') as file:
            for line_number, line in enumerate(file, 1):
                line = line.strip()
                if line:
                    parts = line.split('|')
                    try:
                        # Average and grade are recalculated from the scores
                        students.append(Student(parts[0], parts[1], parts[2],
                                                parts[3], parts[4]))
                    except (ValueError, IndexError):
                        print(f"Skipping bad record on line {line_number}")
        print(f"Loaded {len(students)} student record(s) from {filename}")
    except FileNotFoundError:
        print(f"No existing file found ({filename}). Starting with no records.")
    except Exception as e:
        print(f"Error reading file: {e}")
    return students


# ============================================================
# Menu
# ============================================================
def display_menu():
    print("\n" + "=" * 50)
    print("STUDENT GRADE CALCULATOR - MAIN MENU")
    print("=" * 50)
    print("1. Add Students")
    print("2. Display All Students")
    print("3. Class Statistics")
    print("4. Search Student by Name")
    print("5. Save Records")
    print("ESC. Save and Exit")


def main():
    filename = "student_grades.txt"
    print("=" * 50)
    print("STUDENT GRADE CALCULATOR")
    print("=" * 50)
    print("Grades: A=90-100, B=80-89, C=70-79, D=60-69, F=below 60")
    students = load_students_from_file(filename)

    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()
        # ESC can be typed as the letters ESC or by pressing the Esc key (^[)
        if choice.upper() == "ESC" or "\x1b" in choice:
            save_students_to_file(students, filename)
            print("Goodbye!")
            break
        elif choice == "1":
            add_students(students)
        elif choice == "2":
            display_all_students(students)
        elif choice == "3":
            display_class_statistics(students)
        elif choice == "4":
            search_student_by_name(students)
        elif choice == "5":
            save_students_to_file(students, filename)
        else:
            print("Invalid choice. Enter 1-5 or ESC.")


main()
