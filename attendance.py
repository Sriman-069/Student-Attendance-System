students = {}

while True:
    print("\n1. Mark Attendance")
    print("2. View Attendance")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Student Name: ")
        students[name] = "Present"
        print("Attendance Marked")

    elif choice == "2":
        print("\nAttendance Report")
        for name, status in students.items():
            print(name, "-", status)

    elif choice == "3":
        break
print("Total Students:", len(students))