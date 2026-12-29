
# ==================================================
#       STUDENT MANAGEMENT SYSTEM USING PYTHON
# ==================================================

students = []


# 1. ADD STUDENT DETAILS
def add_student():

    print("\n------ ADD STUDENT ------")

    roll_no = input("Enter Roll Number: ")

    # Check duplicate roll number
    for student in students:
        if student["roll_no"] == roll_no:
            print("Roll Number already exists!")
            return

    name = input("Enter Student Name: ")

    try:
        age = int(input("Enter Student Age: "))
        marks = float(input("Enter Student Marks: "))

        if age <= 0 or marks < 0 or marks > 100:
            print("Invalid age or marks!")
            return

        student = {
            "roll_no": roll_no,
            "name": name,
            "age": age,
            "marks": marks
        }

        students.append(student)

        print("\nStudent added successfully!")

    except ValueError:
        print("Please enter valid numeric values!")


# 2. VIEW ALL STUDENTS
def view_students():

    print("\n------ ALL STUDENT RECORDS ------")

    if len(students) == 0:
        print("No student records available.")

    else:
        for student in students:

            print("\nRoll Number:", student["roll_no"])
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Marks:", student["marks"])
            print("--------------------------------")


# 3. SEARCH STUDENT
def search_student():

    print("\n------ SEARCH STUDENT ------")

    roll = input("Enter Roll Number to search: ")

    for student in students:

        if student["roll_no"] == roll:

            print("\nStudent Found!")
            print("Roll Number:", student["roll_no"])
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Marks:", student["marks"])
            return

    print("Student not found!")


# 4. UPDATE STUDENT DETAILS
def update_student():

    print("\n------ UPDATE STUDENT ------")

    roll = input("Enter Roll Number to update: ")

    for student in students:

        if student["roll_no"] == roll:

            print("Student Found!")

            new_name = input("Enter New Name: ")
            
            try:
                new_age = int(input("Enter New Age: "))
                new_marks = float(input("Enter New Marks: "))

                if new_age <= 0 or new_marks < 0 or new_marks > 100:
                    print("Invalid age or marks!")
                    return

                student["name"] = new_name
                student["age"] = new_age
                student["marks"] = new_marks

                print("Student details updated successfully!")
                return

            except ValueError:
                print("Please enter valid numeric values!")
                return

    print("Student not found!")


# 5. DELETE STUDENT RECORD
def delete_student():

    print("\n------ DELETE STUDENT ------")

    roll = input("Enter Roll Number to delete: ")

    for student in students:

        if student["roll_no"] == roll:

            students.remove(student)

            print("Student record deleted successfully!")
            return

    print("Student not found!")


# 6. CALCULATE STUDENT GRADE
def calculate_grade():

    print("\n------ CALCULATE GRADE ------")

    roll = input("Enter Roll Number: ")

    for student in students:

        if student["roll_no"] == roll:

            marks = student["marks"]

            if marks >= 90:
                grade = "A"

            elif marks >= 75:
                grade = "B"

            elif marks >= 60:
                grade = "C"

            elif marks >= 35:
                grade = "D"

            else:
                grade = "Fail"

            print("\nStudent Name:", student["name"])
            print("Marks:", marks)
            print("Grade:", grade)

            return

    print("Student not found!")


# 7. MAIN MENU
def main_menu():

    while True:

        print("\n======================================")
        print("       STUDENT MANAGEMENT SYSTEM")
        print("======================================")

        print("1. Add Student Details")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student Details")
        print("5. Delete Student Record")
        print("6. Calculate Student Grade")
        print("7. Exit")

        print("======================================")

        choice = input("Enter Your Choice (1-7): ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            calculate_grade()

        elif choice == "7":
            print("\nThank you for using Student Management System!")
            print("Application closed successfully.")
            break

        else:
            print("Invalid choice! Please select 1 to 7.")


# ==================================================
# START THE APPLICATION
# ==================================================

main_menu()
