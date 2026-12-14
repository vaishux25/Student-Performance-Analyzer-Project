
import json

from analysis import (add_performance_columns, clean_student_data,
                      department_summary, get_top_students)
from charts import create_dashboard
from loader import load_department_data, load_student_data
from numpy_analysis import perform_numpy_analysis
from python_basics import demonstrate_python_basics
from student import Student, TopperStudent
from student_menu import student_menu


def main():

    print("=" * 50)
    print("       STUDENT PERFORMANCE ANALYZER")
    print("=" * 50)

    # Load datasets
    students = load_student_data()
    departments = load_department_data()

    if students is None or departments is None:
        print("Unable to continue because data loading failed.")
        return

    # Clean student data
    students_clean = clean_student_data(students)

    # Add performance columns
    students_clean = add_performance_columns(students_clean)
    demonstrate_python_basics(students_clean)

    # NumPy analysis
    grace_marks = perform_numpy_analysis(students_clean)

    # OOP demonstration
    sample_student = Student(
        "Rahul",
        "Computer Science",
        [75, 80, 85, 70, 90]
    )

    sample_topper = TopperStudent(
        "Priya",
        "Computer Science",
        [95, 92, 98, 94, 96]
    )

    print("\nOOP DEMONSTRATION")
    sample_student.display_details()
    sample_topper.display_details()

    # Merge department information
    students_clean = students_clean.merge(
        departments,
        on="Department",
        how="left"
    )

    # Display basic information
    print("\nTotal Students:", len(students_clean))

    # Display top 10 students
    print("\nTOP 10 STUDENTS")
    print(
        get_top_students(students_clean)[
            ["Name", "Department", "Total", "Average", "Grade"]
        ].to_string(index=False)
    )

    # Department summary
    print("\nDEPARTMENT PERFORMANCE")
    print(department_summary(students_clean))
    # Student menu
    student_menu(students_clean)

    # Save cleaned dataset
    students_clean.to_csv("cleaned_students.csv", index=False)
    print("\nCleaned dataset saved successfully!")

    summary = {"total_students": int(len(students_clean)),"total_departments": int(students_clean["Department"].nunique()),"overall_average": round(float(students_clean["Average"].mean()), 2),"highest_average": round(float(students_clean["Average"].max()), 2),"lowest_average": round(float(students_clean["Average"].min()), 2),"pass_count": int((students_clean["Result"] == "Pass").sum()), "fail_count": int((students_clean["Result"] == "Fail").sum())}
    try:
        with open("summary.json", "w") as file:
            json.dump(summary, file, indent=4)
    except OSError as error:
        print("Error saving summary:", error)
    else:
        print("Summary JSON saved successfully!")
    finally:
        print("File handling completed.")
    # Create dashboard
    create_dashboard(students_clean)

    print("\nProject completed successfully!")


if __name__ == "__main__":
    main()
