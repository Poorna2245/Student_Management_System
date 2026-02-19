# Student Management System Project

students = {}

# Add Student
def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    dept = input("Enter Department: ")
    year = input("Enter Year: ")

    students[roll] = {
        "Name": name,
        "Department": dept,
        "Year": year
    }

    print("✅ Student Added Successfully!\n")


# View All Students
def view_students():
    if not students:
        print("⚠ No student records found.\n")
        return

    print("\n--- Student Records ---")
    for roll, details in students.items():
        print(f"Roll No: {roll}")
        print(f"Name: {details['Name']}")
        print(f"Department: {details['Department']}")
        print(f"Year: {details['Year']}")
        print("----------------------")
    print()


# Search Student
def search_student():
    roll = input("Enter Roll Number to Search: ")

    if roll in students:
        print("\n✅ Student Found:")
        print(students[roll])
    else:
        print("❌ Student Not Found.\n")


# Update Student
def update_student():
    roll = input("Enter Roll Number to Update: ")

    if roll in students:
        name = input("Enter New Name: ")
        dept = input("Enter New Department: ")
        year = input("Enter New Year: ")

        students[roll] = {
            "Name": name,
            "Department": dept,
            "Year": year
        }

        print("✅ Student Updated Successfully!\n")
    else:
        print("❌ Student Not Found.\n")


# Delete Student
def delete_student():
    roll = input("Enter Roll Number to Delete: ")

    if roll in students:
        del students[roll]
        print("✅ Student Deleted Successfully!\n")
    else:
        print("❌ Student Not Found.\n")


# Main Menu
def main():
    while True:
        print("====== Student Management System ======")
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
            print("Exiting Program... Goodbye!")
            break
        else:
            print("⚠ Invalid Choice. Try Again.\n")


# Run Project