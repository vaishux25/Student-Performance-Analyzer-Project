
import pandas as pd


def load_student_data(file_path="student_performance.csv"):
    """Load student performance data from a CSV file."""
    try:
        students = pd.read_csv(file_path)
        print("Student data loaded successfully!")
        return students

    except FileNotFoundError:
        print("Error: Student data file not found.")
        return None

    except Exception as e:
        print("Error while loading student data:", e)
        return None


def load_department_data(file_path="department_info.csv"):
    """Load department information from a CSV file."""
    try:
        departments = pd.read_csv(file_path)
        print("Department data loaded successfully!")
        return departments

    except FileNotFoundError:
        print("Error: Department data file not found.")
        return None

    except Exception as e:
        print("Error while loading department data:", e)
        return None
