
def student_menu(students_clean):

    while True:
        print("\nSTUDENT PERFORMANCE MENU")
        print("1. Search student by ID")
        print("2. Display top 10 students")
        print("3. Department-wise student count")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            student_id = input("Enter Student ID: ")

            result = students_clean[
                students_clean["Student_ID"] == student_id
            ]

            if not result.empty:
                print(result[["Student_ID", "Name", "Department", "Average", "Grade"]])
            else:
                print("Student not found.")

        elif choice == "2":
            toppers = students_clean.sort_values(
                by="Average", ascending=False
            ).head(10)

            print(toppers[["Name", "Department", "Average", "Grade"]])

        elif choice == "3":
            print(
                students_clean["Department"].value_counts()
            )

        elif choice == "4":
            print("Exiting student menu.")
            break

        else:
            print("Invalid choice. Please try again.")
