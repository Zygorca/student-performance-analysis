<<<<<<< HEAD
# Student Performance Analysis

A beginner-friendly Python data analysis project that explores how study time
and attendance relate to student performance in Maths, English and Science.

> The dataset is synthetic and contains no real student information.

## Key findings

- Study hours have a strong positive relationship with average score.
- Attendance has a weaker positive relationship with average score.
- English has the highest average subject score; Maths has the lowest.
- Result categories are based on the average of the three subject scores.

## Project structure

```text
student-performance-analysis/
├── analysis.py
├── generate_data.py
├── students.csv
├── images/
│   ├── study_hours_vs_score.png
│   ├── subject_averages.png
│   └── results_breakdown.png
├── requirements.txt
└── README.md
```

## How to run

From the project directory:

```bash
python -m pip install -r requirements.txt
python generate_data.py
python analysis.py
```

`generate_data.py` creates the synthetic 200-row dataset. The included
`students.csv` means this step is optional.

## Charts

![Study hours versus average score](images/study_hours_vs_score.png)

![Average score by subject](images/subject_averages.png)

![Students by result category](images/results_breakdown.png)

## What this project demonstrates

- Loading and validating data with pandas
- Creating derived features
- Calculating summary statistics and correlations
- Grouping and categorising observations
- Producing charts with Matplotlib

## Tools

Python, pandas, NumPy and Matplotlib
=======
# student-performance-analysis
Python analysis of how study time and attendance affect student exam scores.
>>>>>>> origin/main
