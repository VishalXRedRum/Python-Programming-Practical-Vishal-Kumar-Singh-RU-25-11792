# Name: Vishal Kumar Singh Roll No: RU-25-11792  Unit: 5  Question: 5.2
# Student performance report with bar, pie and histogram charts

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": [f"Student{i}" for i in range(1, 21)],
    "Math": [60 + i for i in range(20)],
    "Python": [55 + i for i in range(20)],
    "Java": [65 + i for i in range(20)],
    "English": [70 + i // 2 for i in range(20)],
    "DSA": [50 + 2 * i for i in range(20)]
}
df = pd.DataFrame(data)
subjects = ["Math", "Python", "Java", "English", "DSA"]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

def get_grade(value):
    if value >= 80:
        return "A"
    if value >= 70:
        return "B"
    if value >= 60:
        return "C"
    if value >= 50:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(get_grade)
print(df)
averages = df[subjects].mean()
print("Subject averages:\n", averages)

ax = averages.plot(kind="bar", title="Average Marks by Subject")
ax.set_ylabel("Average marks")
ax.grid(axis="y")
for bar in ax.patches:
    ax.annotate(f"{bar.get_height():.1f}", (bar.get_x() + bar.get_width()/2, bar.get_height()),
                ha="center", va="bottom", fontsize=8)
plt.tight_layout()
plt.savefig("bar_chart.png", dpi=300)
plt.show()

grade_counts = df["Grade"].value_counts()
plt.figure()
plt.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%",
        explode=[0.1] + [0] * (len(grade_counts) - 1))
plt.title("Grade Distribution")
plt.legend()
plt.savefig("pie_chart.png", dpi=300)
plt.show()

plt.figure()
plt.hist(df["Percentage"], bins=6, edgecolor="black", label="Students")
plt.title("Student Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of students")
plt.grid()
plt.legend()
plt.savefig("histogram.png", dpi=300)
plt.show()
