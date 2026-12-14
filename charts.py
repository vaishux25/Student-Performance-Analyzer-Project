
import matplotlib.pyplot as plt


def create_dashboard(students_clean, output_path="student_performance_dashboard.png"):
    """Create and save the student performance dashboard."""

    subjects = ["Math", "Python", "Statistics", "DBMS", "English"]

    fig, axes = plt.subplots(2, 3, figsize=(18, 10))

    # 1. Department-wise Average Marks
    department_avg = students_clean.groupby("Department")["Average"].mean()

    axes[0, 0].bar(department_avg.index, department_avg.values)
    axes[0, 0].set_title("Department-wise Average Marks")
    axes[0, 0].set_xlabel("Department")
    axes[0, 0].set_ylabel("Average Marks")
    axes[0, 0].tick_params(axis="x", rotation=45)

    # 2. Student Average Distribution
    axes[0, 1].hist(
        students_clean["Average"],
        bins=10,
        edgecolor="black"
    )
    axes[0, 1].set_title("Student Average Distribution")
    axes[0, 1].set_xlabel("Average Marks")
    axes[0, 1].set_ylabel("Number of Students")

    # 3. Study Hours vs Average Marks
    sample_students = students_clean.sample(
        n=min(150, len(students_clean)),
        random_state=42
    )

    axes[0, 2].scatter(
        sample_students["Study_Hours_Per_Week"],
        sample_students["Average"],
        s=25,
        alpha=0.6
    )
    axes[0, 2].set_title("Study Hours vs Average Marks")
    axes[0, 2].set_xlabel("Study Hours Per Week")
    axes[0, 2].set_ylabel("Average Marks")

    # 4. Subject-wise Marks Boxplot
    axes[1, 0].boxplot(
        [students_clean[subject] for subject in subjects],
        tick_labels=subjects
    )
    axes[1, 0].set_title("Subject-wise Marks Distribution")
    axes[1, 0].set_xlabel("Subjects")
    axes[1, 0].set_ylabel("Marks")

    # 5. Grade Distribution
    grade_counts = students_clean["Grade"].value_counts()

    axes[1, 1].pie(
        grade_counts.values,
        labels=grade_counts.index,
        autopct="%1.1f%%",
        startangle=90
    )
    axes[1, 1].set_title("Grade Distribution")

    # 6. Average Marks by Exam Date
    date_analysis = students_clean.groupby("Exam_Date")["Average"].mean()

    axes[1, 2].plot(
        date_analysis.index,
        date_analysis.values,
        marker="o"
    )
    axes[1, 2].set_title("Average Marks by Exam Date")
    axes[1, 2].set_xlabel("Exam Date")
    axes[1, 2].set_ylabel("Average Marks")
    axes[1, 2].tick_params(axis="x", rotation=45)

    # Dashboard title
    fig.suptitle(
        "STUDENT PERFORMANCE ANALYZER DASHBOARD",
        fontsize=18,
        fontweight="bold"
    )

    plt.tight_layout()

    # Save dashboard
    plt.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight"
    )

    print("Dashboard saved successfully!")

    plt.show()

    return fig
