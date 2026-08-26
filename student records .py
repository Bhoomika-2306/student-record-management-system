import csv

FILE_NAME = "students.csv"


# CREATE - Add student
def add_student():
    roll_no = input("Enter Roll Number: ")
    name = input("Enter Student Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([roll_no, name, age, course])

    print("Student added successfully!")


# READ - View students
def view_students():
    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)

            print("\nStudent Records")
            print("---------------------------")

            for row in reader:
                if row:
                    print("Roll No:", row[0])
                    print("Name:", row[1])
                    print("Age:", row[2])
                    print("Course:", row[3])
                    print("---------------------------")

    except FileNotFoundError:
        print("No student records found.")


# READ - Search student
def search_student():
    roll_no = input("Enter Roll Number to search: ")

    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)

            for row in reader:
                if row and row[0] == roll_no:
                    print("\nStudent Found!")
                    print("Roll No:", row[0])
                    print("Name:", row[1])
                    print("Age:", row[2])
                    print("Course:", row[3])
                    return

            print("Student not found.")

    except FileNotFoundError:
        print("No student records found.")


# UPDATE - Update student
def update_student():
    roll_no = input("Enter Roll Number to update: ")
    students = []
    found = False

    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)

            for row in reader:
                if row and row[0] == roll_no:
                    print("Enter new details:")
                    name = input("Enter Student Name: ")
                    age = input("Enter Age: ")
                    course = input("Enter Course: ")

                    students.append([roll_no, name, age, course])
                    found = True
                else:
                    students.append(row)

        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(students)

        if found:
            print("Student updated successfully!")
        else:
            print("Student not found.")

    except FileNotFoundError:
        print("No student records found.")


# DELETE - Delete student
def delete_student():
    roll_no = input("Enter Roll Number to delete: ")
    students = []
    found = False

    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)

            for row in reader:
                if row and row[0] == roll_no:
                    found = True
                else:
                    students.append(row)

        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(students)

        if found:
            print("Student deleted successfully!")
        else:
            print("Student not found.")

    except FileNotFoundError:
        print("No student records found.")


# MAIN MENU
def main():
    while True:
        print("\n===== Student Record Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ")

        try:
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
                print("Program ended.")
                break

            else:
                print("Invalid choice. Please try again.")

        except Exception as e:
            print("An error occurred:", e)


main()
