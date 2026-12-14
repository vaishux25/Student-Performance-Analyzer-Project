
import numpy as np


def perform_numpy_analysis(students_clean):
    subjects = ["Math", "Python", "Statistics", "DBMS", "English"]

    # Create a 2D NumPy array
    marks = students_clean[subjects].to_numpy()

    print("\nNUMPY ANALYSIS")
    print("-" * 40)

    # Check array shape and dimensions
    print("Array Shape:", marks.shape)
    print("Number of Dimensions:", marks.ndim)

    # Reshape the array
    reshaped_marks = marks.reshape(-1, 5)
    print("Reshaped Array:", reshaped_marks.shape)

    # Calculate statistics by subject
    print("\nMean Marks:", np.mean(marks, axis=0))
    print("Maximum Marks:", np.max(marks, axis=0))
    print("Minimum Marks:", np.min(marks, axis=0))

    # Calculate statistics by student
    print("\nAverage Marks of First 5 Students:")
    print(np.mean(marks[:5], axis=1))

    # Broadcasting: Add 5 grace marks, capped at 100
    grace_marks = np.minimum(marks + 5, 100)

    print("\nMarks After Adding 5 Grace Marks:")
    print(grace_marks[:5])

    return grace_marks
