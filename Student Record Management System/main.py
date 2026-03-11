import csv

FILE_NAME = "students.csv"


def add_student():
    student_id = input("Enter Student ID: ")
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([student_id, name, age, course])

    print("Student added successfully!\n")


def view_students():
    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                print("ID:", row[0], "| Name:", row[1], "| Age:", row[2], "| Course:", row[3])
    except FileNotFoundError:
        print("No student records found.\n")


def search_student():
    search_id = input("Enter Student ID to search: ")
    found = False

    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                if row[0] == search_id:
                    print("Student Found:", row)
                    found = True

        if not found:
            print("Student not found.")
    except FileNotFoundError:
        print("No records available.")


def delete_student():
    student_id = input("Enter Student ID to delete: ")
    rows = []

    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                if row[0] != student_id:
                    rows.append(row)

        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(rows)

        print("Student record deleted if ID existed.\n")

    except FileNotFoundError:
        print("No records available.")


def menu():
    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            break
        else:
            print("Invalid choice")


menu()