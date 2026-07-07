# Student Management System

students = []

def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    branch = input("Enter Branch: ")
    year = input("Enter Year: ")
    cgpa = input("Enter CGPA: ")

    student = {
        "Roll": roll,
        "Name": name,
        "Branch": branch,
        "Year": year,
        "CGPA": cgpa
    }

    students.append(student)
    print("\nStudent Added Successfully!\n")


def view_students():
    if len(students) == 0:
        print("\nNo Student Records Found!\n")
    else:
        print("\n------ Student Records ------")
        for s in students:
            print("------------------------------")
            print("Roll Number :", s["Roll"])
            print("Name        :", s["Name"])
            print("Branch      :", s["Branch"])
            print("Year        :", s["Year"])
            print("CGPA        :", s["CGPA"])
        print("------------------------------")


def search_student():
    roll = input("Enter Roll Number to Search: ")

    for s in students:
        if s["Roll"] == roll:
            print("\nStudent Found")
            print("-----------------------")
            print("Roll Number :", s["Roll"])
            print("Name        :", s["Name"])
            print("Branch      :", s["Branch"])
            print("Year        :", s["Year"])
            print("CGPA        :", s["CGPA"])
            return

    print("\nStudent Not Found!\n")


def update_student():
    roll = input("Enter Roll Number to Update: ")

    for s in students:
        if s["Roll"] == roll:
            s["Name"] = input("Enter New Name: ")
            s["Branch"] = input("Enter New Branch: ")
            s["Year"] = input("Enter New Year: ")
            s["CGPA"] = input("Enter New CGPA: ")
            print("\nStudent Updated Successfully!\n")
            return

    print("\nStudent Not Found!\n")


def delete_student():
    roll = input("Enter Roll Number to Delete: ")

    for s in students:
        if s["Roll"] == roll:
            students.remove(s)
            print("\nStudent Deleted Successfully!\n")
            return

    print("\nStudent Not Found!\n")


while True:

    print("\n===================================")
    print("     STUDENT MANAGEMENT SYSTEM")
    print("===================================")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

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
        print("\nThank You!\n")
        break

    else:
        print("\nInvalid Choice!\n")
