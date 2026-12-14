# Student Performance Analyzer

A Python project for cleaning student records, analyzing academic performance, and generating a six chart dashboard.

![Student Performance Analyzer dashboard](student_performance_dashboard.png)

## What it does

- Cleans student and department CSV data, including duplicates, missing values, inconsistent gender labels, invalid study hours, and selected outliers.
- Calculates subject totals, averages, grades, and pass/fail results.
- Shows top students and department summaries, and provides an interactive student lookup menu.
- Demonstrates Python basics, object-oriented programming, NumPy operations, and Pandas analysis.
- Saves a cleaned dataset, a JSON summary, and a dashboard image.

## Project files

- `main.py` runs the complete analysis.
- `loader.py`, `analysis.py`, `charts.py`, and `numpy_analysis.py` contain the data loading, cleaning, analysis, visualization, and NumPy code.
- `student.py`, `student_menu.py`, and `python_basics.py` demonstrate classes, an interactive menu, and core Python techniques.
- `student_performance.csv` and `department_info.csv` are the input data files.
- `Student_Performance_Analyzer.ipynb` is the main notebook; `Student_Performance_Report.docx` contains the project report.
- `cleaned_students.csv` and `summary.json` are generated analysis outputs.

## Requirements

- Python 3.9 or later
- Packages listed in `requirements.txt`

Install the dependencies from the project directory:

```bash
python -m pip install -r requirements.txt
```

## Run

Run the complete script from the project directory so it can find the CSV input files:

```bash
python main.py
```

The script prints analysis results, opens an interactive student menu, and writes `cleaned_students.csv`, `summary.json`, and `student_performance_dashboard.png` to the current directory.

## Dashboard

The dashboard compares average marks by department, the student average distribution, study hours and average marks, subject mark distributions, grade distribution, and average marks by exam date.
