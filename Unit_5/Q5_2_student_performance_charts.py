# Name: Satyam Kumar
# Roll Number: RU-25-11304
# Unit: 5 | Question: 5.2
# Student performance analysis with bar, pie and histogram charts.

import pandas as pd
import matplotlib.pyplot as plt

students = [
    ("Aarav", 78, 82, 75, 80, 85), ("Riya", 92, 88, 95, 90, 94),
    ("Kabir", 65, 70, 68, 72, 66), ("Meera", 84, 79, 88, 81, 86),
    ("Ishaan", 55, 60, 58, 62, 57), ("Anaya", 96, 94, 91, 97, 95),
    ("Dev", 45, 52, 48, 50, 46), ("Sara", 88, 91, 86, 89, 90),
    ("Arjun", 72, 75, 70, 74, 73), ("Diya", 81, 85, 80, 83, 82),
    ("Vivaan", 67, 69, 65, 71, 68), ("Aisha", 90, 93, 89, 92, 91),
    ("Rehan", 38, 42, 40, 45, 41), ("Tara", 76, 78, 80, 75, 79),
    ("Neil", 59, 61, 57, 60, 58), ("Ira", 86, 84, 88, 87, 85),
    ("Om", 71, 68, 73, 70, 72), ("Zoya", 94, 96, 92, 95, 93),
    ("Kian", 50, 55, 53, 52, 54), ("Myra", 82, 80, 84, 86, 83)
]
subjects = ["Python", "Maths", "DSA", "AI", "English"]
df = pd.DataFrame(students, columns=["Name"] + subjects)
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100

def grade(p):
    if p >= 90: return "A"
    if p >= 80: return "B"
    if p >= 70: return "C"
    if p >= 60: return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(grade)
averages = df[subjects].mean()
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)

print("SUBJECT AVERAGES\n", averages.round(2))
print("\nSTUDENT RESULTS\n", df.to_string(index=False))
df.to_csv("student_performance.csv", index=False)

# Bar chart: average marks per subject with value labels.
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(averages.index, averages.values, label="Average marks")
ax.bar_label(bars, fmt="%.1f", padding=3)
ax.set_title("Average Marks per Subject")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 110)
ax.grid(axis="y", alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig("subject_averages.png", dpi=300)
plt.close(fig)

# Pie chart: grade distribution, exploding the largest category.
fig, ax = plt.subplots(figsize=(7, 6))
explode = [0.12 if count == grade_counts.max() and count > 0 else 0 for count in grade_counts]
ax.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%",
       startangle=90, explode=explode)
ax.set_title("Grade Distribution")
ax.legend(title="Grades", loc="best")
fig.tight_layout()
fig.savefig("grade_distribution.png", dpi=300)
plt.close(fig)

# Histogram: overall percentage distribution.
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=6, edgecolor="black", label="Students")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.grid(axis="y", alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig("percentage_histogram.png", dpi=300)
plt.close(fig)

print("\nSaved subject_averages.png, grade_distribution.png and percentage_histogram.png")
