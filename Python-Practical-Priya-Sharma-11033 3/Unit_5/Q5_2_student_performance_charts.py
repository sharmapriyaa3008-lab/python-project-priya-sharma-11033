# Name: Priya Sharma
# Roll Number: 11033
# Unit: 5
# Question Number: 5.2

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": [f"Student{i:02d}" for i in range(1, 21)],
    "Math": [85, 72, 91, 65, 78, 88, 54, 96, 81, 69, 74, 89, 93, 58, 77, 84, 62, 90, 71, 86],
    "Python": [90, 68, 94, 70, 82, 85, 60, 98, 79, 72, 76, 92, 89, 55, 80, 87, 66, 95, 73, 88],
    "Physics": [78, 75, 88, 62, 80, 91, 58, 93, 84, 67, 70, 86, 90, 61, 74, 82, 64, 89, 76, 85],
    "English": [88, 80, 92, 75, 85, 90, 65, 97, 83, 71, 78, 94, 91, 60, 82, 86, 69, 93, 77, 89],
    "DSA": [82, 70, 95, 68, 79, 87, 57, 94, 86, 73, 75, 90, 92, 63, 78, 85, 67, 91, 72, 88]
}
df = pd.DataFrame(data)
subjects = ["Math", "Python", "Physics", "English", "DSA"]

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

def get_grade(p):
    if p >= 90:
        return "A"
    elif p >= 80:
        return "B"
    elif p >= 70:
        return "C"
    elif p >= 60:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(get_grade)
averages = df[subjects].mean()
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)

print("--- STUDENT PERFORMANCE ---")
print(df.to_string(index=False))
print("\nSubject averages:")
print(averages.round(2))

# 1. Bar chart: average marks per subject with value labels.
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(subjects, averages)
ax.set_title("Average Marks per Subject")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", alpha=0.3)
ax.bar_label(bars, fmt="%.1f")
fig.tight_layout()
fig.savefig("subject_averages.png", dpi=300)
plt.close(fig)

# 2. Pie chart: grade distribution, with the largest slice exploded.
fig, ax = plt.subplots(figsize=(7, 6))
explode = [0.1 if count == grade_counts.max() and count > 0 else 0
           for count in grade_counts]
ax.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%",
       explode=explode, startangle=90)
ax.set_title("Grade Distribution")
fig.tight_layout()
fig.savefig("grade_distribution.png", dpi=300)
plt.close(fig)

# 3. Histogram: overall percentage distribution.
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=6, edgecolor="black")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.grid(axis="y", alpha=0.3)
fig.tight_layout()
fig.savefig("percentage_histogram.png", dpi=300)
plt.close(fig)

df.to_csv("student_performance.csv", index=False)
print("\nSaved subject_averages.png, grade_distribution.png, "
      "percentage_histogram.png and student_performance.csv")
