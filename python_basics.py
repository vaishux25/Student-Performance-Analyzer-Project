
def demonstrate_python_basics(students_clean):

    # List
    student_names = students_clean["Name"].tolist()

    # Tuple
    subjects = ("Math", "Python", "Statistics", "DBMS", "English")

    # Set
    departments = set(students_clean["Department"])

    # Dictionary
    student_info = {
        "Name": "Rahul",
        "Department": "CS",
        "Marks": 85
    }

    # String methods
    name = "  rahul kumar  "
    print("Formatted Name:", name.strip().title())

    # List comprehension
    passed_students = [
        name for name, result
        in zip(students_clean["Name"], students_clean["Result"])
        if result == "Pass"
    ]

    # Lambda, map and filter
    averages = list(map(
        lambda x: round(x, 2),
        students_clean["Average"]
    ))

    high_scorers = list(filter(
        lambda x: x >= 75,
        averages
    ))

    print("\nPYTHON CORE CONCEPTS")
    print("Total Names:", len(student_names))
    print("Subjects:", subjects)
    print("Departments:", departments)
    print("Dictionary:", student_info)
    print("Passed Students:", len(passed_students))
    print("High Scorers:", len(high_scorers))
