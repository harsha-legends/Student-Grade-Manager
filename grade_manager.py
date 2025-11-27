import os

FILE_NAME = "grades.txt"

def calculate_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"

def add_student():
    name = input("Enter student name: ")
    marks = int(input("Enter marks (0-100): "))
    grade = calculate_grade(marks)

    with open(FILE_NAME, "a") as file:
        file.write(f"{name} - {marks} - {grade}\n")

    print("Student added successfully!")

def view_students():
    if not os.path.exists(FILE_NAME):
        print("No records found yet!")
        return

    print("\n--- Student Records ---")
    with open(FILE_NAME, "r") as file:
        print(file.read())

def main():
    while True:
        print("\n===== Student Grade Manager =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Exit")

        ch = input("Enter your choice: ")

        if ch == "1":
            add_student()
        elif ch == "2":
            view_students()
        elif ch == "3":
            print("Thank you for using Grade Manager!")
            break
        else:
            print("Invalid choice, try again!")

if __name__ == "__main__":
    main()
