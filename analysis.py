
import pandas as pd


def calculate_grade(marks):
    """Calculate grade based on average marks."""
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"


def clean_student_data(students):
    """Clean and prepare student performance data."""

    students_clean = students.copy()

    # Remove duplicate records
    students_clean = students_clean.drop_duplicates()

    # Standardize Gender
    students_clean["Gender"] = (
        students_clean["Gender"].str.strip().str.title()
    )
    students_clean["Gender"] = students_clean["Gender"].fillna(
        students_clean["Gender"].mode()[0]
    )

    # Handle missing numerical values
    numeric_columns = [
        "Attendance_Pct",
        "Study_Hours_Per_Week",
        "Math",
        "Python",
        "English"
    ]

    for col in numeric_columns:
        students_clean[col] = students_clean[col].fillna(
            students_clean[col].median()
        )

    # Handle missing categorical values
    students_clean["Parental_Education"] = (
        students_clean["Parental_Education"].fillna(
            students_clean["Parental_Education"].mode()[0]
        )
    )

    students_clean["Extracurricular"] = (
        students_clean["Extracurricular"].fillna("Not Specified")
    )

    # Convert exam dates
    students_clean["Exam_Date"] = pd.to_datetime(
        students_clean["Exam_Date"],
        format="%d-%m-%Y"
    )

    # Handle invalid negative study hours
    invalid_hours = students_clean["Study_Hours_Per_Week"] < 0

    students_clean.loc[
        invalid_hours, "Study_Hours_Per_Week"
    ] = pd.NA

    students_clean["Study_Hours_Per_Week"] = (
        students_clean["Study_Hours_Per_Week"].fillna(
            students_clean["Study_Hours_Per_Week"].median()
        )
    )

    # Handle outliers using IQR capping
    columns_to_cap = [
        "Study_Hours_Per_Week",
        "Statistics"
    ]

    for col in columns_to_cap:
        Q1 = students_clean[col].quantile(0.25)
        Q3 = students_clean[col].quantile(0.75)
        IQR = Q3 - Q1

        lower = Q1 - 1.5 * IQR
        upper = Q3 + 1.5 * IQR

        students_clean[col] = students_clean[col].clip(
            lower=lower,
            upper=upper
        )

    return students_clean


def add_performance_columns(students_clean):
    """Calculate total, average, grade and result."""

    subjects = ["Math", "Python", "Statistics", "DBMS", "English"]

    students_clean = students_clean.copy()

    students_clean["Total"] = students_clean[subjects].sum(axis=1)

    students_clean["Average"] = students_clean[subjects].mean(axis=1)

    students_clean["Grade"] = (
        students_clean["Average"].apply(calculate_grade)
    )

    students_clean["Result"] = students_clean[subjects].apply(
        lambda row: "Pass" if (row >= 40).all() else "Fail",
        axis=1
    )

    return students_clean


def get_top_students(students_clean, n=10):
    """Return the top-performing students."""

    return students_clean.sort_values(
        by="Average",
        ascending=False
    ).head(n)


def department_summary(students_clean):
    """Calculate department-wise performance."""

    return students_clean.groupby("Department")["Average"].agg(
        ["count", "mean", "max", "min"]
    ).round(2)
