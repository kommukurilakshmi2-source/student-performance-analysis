# Student Performance Analysis

## Project Overview
This beginner-friendly Data Science project analyses a small sample student dataset using Python, Pandas, and Matplotlib. It calculates average marks, identifies top performers, summarises subject results, and creates charts.

## Objectives
- Load and inspect a CSV dataset with Pandas.
- Clean duplicate rows and convert marks to numeric values.
- Calculate each student's average marks.
- Summarise class and subject performance.
- Visualise results with bar charts and a scatter plot.
- Save processed data and a text summary.

## Project Structure
```text
Student_Performance_Analysis/
├── data/
│   └── student_performance.csv
├── outputs/
│   └── (created when the program runs)
├── analysis.py
├── requirements.txt
└── README.md
```

## Requirements
- Python 3.9 or later
- pandas
- matplotlib

## How to Run (Windows PowerShell)
1. Extract this ZIP file.
2. Open PowerShell in the `Student_Performance_Analysis` folder.
3. Install dependencies:
   ```powershell
   py -m pip install -r requirements.txt
   ```
4. Run the analysis:
   ```powershell
   py analysis.py
   ```
5. Open the `outputs` folder to view the generated charts, summary, and processed CSV file.

## Main Analysis
- Student-wise average marks
- Class average, highest and lowest average
- Number of students meeting the pass threshold (average >= 50)
- Subject-wise average marks
- Top five students
- Relationship between weekly study hours and average marks

## Dataset
The included CSV is a small sample dataset created for learning and demonstration. Names and marks are illustrative, not real student records. The pass threshold of 50 is an example rule and should be changed to match an institution's policy.

## Limitations
This is a descriptive analysis project, not a predictive machine-learning model. A small sample cannot establish that study hours cause higher marks. More representative data and appropriate statistical methods would be needed for stronger conclusions.

## Author
Name: [Enter your name]
Course / Internship: [Enter your course or internship]
