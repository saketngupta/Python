import json

FILE_NAME = "students.txt"

def load_records():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except:
        return []

def save_records(records):
    with open(FILE_NAME, "w") as file:
        json.dump(records, file, indent=4)

def add_student(records):
    roll = input("Enter Roll Number: ")
    name = input("Enter Student Name: ")
    branch = input("Enter Branch: ")
    marks = float(input("Enter Marks: "))
    student = {
        "Roll": roll,
        "Name": name,
        "Branch": branch,
        "Marks": marks
    }
    records.append(student)
    save_records(records)
    print("\nStudent Record Added Successfully.\n")

def view_students(records):
    if len(records) == 0:
        print("\nNo Records Found.\n")
        return
    print("\n------ Student Records ------")
    for student in records:
        print("Roll:", student["Roll"])
        print("Name:", student["Name"])
        print("Branch:", student["Branch"])
        print("Marks:", student["Marks"])
        print("-----------------------------")

def search_student(records):
    roll = input("Enter Roll Number to Search: ")
    for student in records:
        if student["Roll"] == roll:
            print("\nStudent Found")
            print(student)
            return
    print("Student Record Not Found.")

def update_student(records):
    roll = input("Enter Roll Number to Update: ")
    for student in records:
        if student["Roll"] == roll:
            student["Name"] = input("Enter New Name: ")
            student["Branch"] = input("Enter New Branch: ")
            student["Marks"] = float(input("Enter New Marks: "))
            save_records(records)
            print("Record Updated Successfully.")
            return
    print("Student Record Not Found.")

def delete_student(records):
    roll = input("Enter Roll Number to Delete: ")
    for student in records:
        if student["Roll"] == roll:
            records.remove(student)
            save_records(records)
            print("Record Deleted Successfully.")
            return
    print("Student Record Not Found.")

students = load_records()

while True:
    print("\n========== Student Record Management ==========")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")
    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_student(students)
    elif choice == "2":
        view_students(students)
    elif choice == "3":
        search_student(students)
    elif choice == "4":
        update_student(students)
    elif choice == "5":
        delete_student(students)
    elif choice == "6":
        print("Thank You.")
        break
    else:
        print("Invalid Choice. Please Try Again.")