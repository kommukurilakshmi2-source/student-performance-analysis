"""
Student Performance Analysis
Beginner-friendly data analysis project using Pandas and Matplotlib.

Run:
    pip install -r requirements.txt
    python analysis.py
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "data" / "student_performance.csv"
OUTPUT_DIR = ROOT / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

def main():
    # 1. Load data
    df = pd.read_csv(DATA_FILE)

    # 2. Basic preparation
    subject_columns = ["math_marks", "science_marks", "english_marks"]
    df[subject_columns] = df[subject_columns].apply(pd.to_numeric, errors="coerce")
    df = df.drop_duplicates()
    df["average_marks"] = df[subject_columns].mean(axis=1).round(2)
    df["result"] = df["average_marks"].apply(
        lambda mark: "Pass" if mark >= 50 else "Needs Support"
    )

    # 3. Display useful summaries
    print("\\nSTUDENT PERFORMANCE ANALYSIS")
    print("=" * 32)
    print(f"Number of students: {len(df)}")
    print(f"Class average: {df['average_marks'].mean():.2f}")
    print(f"Highest average: {df['average_marks'].max():.2f}")
    print(f"Lowest average: {df['average_marks'].min():.2f}")
    print(f"Students passing: {(df['result'] == 'Pass').sum()}")
    print("\\nSubject-wise average marks:")
    print(df[subject_columns].mean().round(2))
    print("\\nTop 5 students:")
    print(df.nlargest(5, "average_marks")[["name", "average_marks"]].to_string(index=False))

    # 4. Save processed data and summary
    df.to_csv(OUTPUT_DIR / "student_analysis_results.csv", index=False)
    summary = [
        "STUDENT PERFORMANCE SUMMARY",
        f"Number of students: {len(df)}",
        f"Class average: {df['average_marks'].mean():.2f}",
        f"Highest average: {df['average_marks'].max():.2f}",
        f"Lowest average: {df['average_marks'].min():.2f}",
        f"Students passing: {(df['result'] == 'Pass').sum()}",
        "",
        "Subject-wise average marks:",
        df[subject_columns].mean().round(2).to_string()
    ]
    (OUTPUT_DIR / "summary.txt").write_text("\\n".join(summary), encoding="utf-8")

    # 5. Visualise average marks
    plt.figure(figsize=(9, 5))
    plt.bar(df["name"], df["average_marks"])
    plt.title("Average Marks by Student")
    plt.xlabel("Student")
    plt.ylabel("Average Marks")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "average_marks_by_student.png", dpi=150)
    plt.close()

    # 6. Visualise subject averages
    subject_averages = df[subject_columns].mean()
    plt.figure(figsize=(7, 5))
    plt.bar(["Maths", "Science", "English"], subject_averages.values)
    plt.title("Average Marks by Subject")
    plt.xlabel("Subject")
    plt.ylabel("Average Marks")
    plt.ylim(0, 100)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "subject_average_marks.png", dpi=150)
    plt.close()

    # 7. Explore study hours and average marks
    plt.figure(figsize=(7, 5))
    plt.scatter(df["study_hours_per_week"], df["average_marks"])
    plt.title("Study Hours and Average Marks")
    plt.xlabel("Study Hours per Week")
    plt.ylabel("Average Marks")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "study_hours_vs_marks.png", dpi=150)
    plt.close()

    print(f"\\nFiles saved in: {OUTPUT_DIR}")
    print("Analysis completed successfully.")

if __name__ == "__main__":
    main()
