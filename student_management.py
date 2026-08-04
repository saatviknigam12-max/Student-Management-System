students = []
#Add Students
def add_students():
    print("\n====Add Students ====")
    roll=int(input("enter Roll number:"))
    name=(input("enter Name:"))
    age=int(input("enter Age:"))
    marks=int(input("enter Marks:"))

    for student in students:
        if student["roll"]==roll:
            print("Student with this roll number already exists.")
            return
    
    student = {
    "roll": roll,
    "name": name,
    "age": age,
    "marks": marks
}
    students.append(student)
    print("student added succcessfully!\n")

#Display Students
def display_students():
    print("\n====Student List ====")
    if len(students) == 0:
        print("No students found.\n")
        return
    for student in students:
        print("    ")
        print("roll:",student["roll"])
        print("name:",student["name"])
        print("age:",student["age"])
        print("marks:",student["marks"])
    print("    ")

#search student
def search_student():
    print("\n==== Search Student ====")
    roll=int(input("enter roll number:"))
    for student in students:
        if student["roll"] == roll:
            print("\n Student Found")
            print("Roll :", student["roll"])
            print("Name :", student["name"])
            print("Age  :", student["age"])
            print("Marks:", student["marks"])
            return

    print("Student Not Found.")
# ----------------------------
# Update Student
# ----------------------------
def update_student():

    print("\n===== Update Student =====")

    roll = int(input("Enter Roll Number: "))

    for student in students:

        if student["roll"] == roll:

            student["name"] = input("Enter New Name: ")
            student["age"] = int(input("Enter New Age: "))
            student["marks"] = float(input("Enter New Marks: "))

            print("Student Updated Successfully.")
            return

    print("Student Not Found.")


# ----------------------------
# Delete Student
# ----------------------------
def delete_student():

    print("\n===== Delete Student =====")

    roll = int(input("Enter Roll Number: "))

    for student in students:

        if student["roll"] == roll:

            students.remove(student)

            print("Student Deleted Successfully.")
            return

    print("Student Not Found.")


#count students
def count_students():
    print("\nTotal Students =", len(students))
#Highest Marks
def highest_marks():

    if len(students) == 0:
        print("No students available.")
        return

    topper = students[0]

    for student in students:
        if student["marks"] > topper["marks"]:
            topper = student

    print("\n===== Topper =====")
    print("Name :", topper["name"])
    print("Roll :", topper["roll"])
    print("Marks:", topper["marks"])

#main menu
while True:
    print("\n=================================")
    print("Student Management System")
    print("=========================")
    print("1.Add student")
    print("2.Display Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Count Students")
    print("7. Highest Marks")
    print("8. Exit")

    choice=input("enter choice:")
    if choice == "1":
        add_students()

    elif choice == "2":
        display_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        count_students()

    elif choice == "7":
        highest_marks()

    elif choice == "8":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")