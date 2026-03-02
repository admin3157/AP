

student_entered = False

while True:
    print("\n--- Student Menu ---")
    print("1. Enter Student Details")
    print("2. Calculate Total and Percentage")
    print("3. Display Report Card")
    print("4. Exit")

    choice = int(input("Enter your choice (1-4): "))

    match choice:
        case 1:
            name = input("Enter student name: ")
            roll = input("Enter roll number: ")
            marks1 = float(input("Enter marks of Subject 1: "))
            marks2 = float(input("Enter marks of Subject 2: "))
            marks3 = float(input("Enter marks of Subject 3: "))
            student_entered = True
            print("Student details entered successfully.")

        case 2:
            if student_entered:
                total = marks1 + marks2 + marks3
                percentage = (total / 300) * 100
                print("Total Marks:", total)
                print("Percentage:", percentage, "%")
            else:
                print("Please enter student details first.")

        case 3:
            if student_entered:
                print("\n--- Report Card ---")
                print("Name:", name)
                print("Roll Number:", roll)
                print("Marks:", marks1, marks2, marks3)
                print("Total:", total)
                print("Percentage:", percentage, "%")
            else:
                print("Please enter student details first.")

        case 4:
            print("Exiting program. Thank you!")
            break

        case _:
            print("Invalid choice. Please try again.")