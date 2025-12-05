############################________________________ STUDENT MANAGMENT CONSOLE APP________________#################################

students = []


# AGE 
def A():

    name = input("Enter student name: ").strip()

    # Validate age
    while True:
        try:
            age = int(input("Enter student age: "))
            if age < 0:
                print("Age cannot be negative. Try again.")
            else:
                break
        except ValueError:
            print("Invalid input! Please enter a number.")

    # MARKS KE LIYE CODE
    while True:
        try:
            marks = float(input("Enter student marks: "))
            if marks < 0:
                print("Marks cannot be negative. Try again.")
            else:
                break
        except ValueError:
            print("Invalid input! Please enter a number.")

    students.append({"name": name, "age": age, "marks": marks})
    print("Student added successfully!\n")


# Student view


def B():
    if not students:
        print("No students found.\n")
        return

    print("\n--- Student List ---")
    for s in students:
        print(f"Name: {s['name']}, Age: {s['age']}, Marks: {s['marks']}")
    print()


# search
def C():
    name = input("Enter student name to search: ").strip()
    found = False

    for s in students:
        if s["name"].lower() == name.lower():
            print(f"Found: Name: {s['name']}, Age: {s['age']}, Marks: {s['marks']}\n")
            found = True
            break

    if not found:
        print("Student not found.\n")


def D():
    name = input("Enter student name to update marks: ").strip()

    for s in students:
        if s["name"].lower() == name.lower():

            # Validate marks
            while True:
                try:
                    new_marks = float(input("Enter new marks: "))
                    if new_marks < 0:
                        print("Marks cannot be negative.")
                    else:
                        break
                except ValueError:
                    print("Invalid input! Please enter a number.")

            s["marks"] = new_marks
            print("Marks updated successfully!\n")
            return

    print("Student not found.\n")


# Dashboard
while True:
    print("========= Student Record System =========")
    print("A. Add New Student")
    print("B. View All Students")
    print("C. Search Student by Name")
    print("D. Update Marks of Student")
    print("E. Exit")

    choice = input("Enter your choice = ").strip().upper()

    if choice == "A":
        A()
    elif choice == "B":
        B()
    elif choice == "C":
        C()

    elif choice == "D":
        D()
    elif choice == "E":
        print(" Goodbye! PHIR MILTY HAIN")
        break
    else:
        print("Invalid choice! Try again.\n")
