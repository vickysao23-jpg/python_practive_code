# Name: Vicky Sao
# Roll No: RU-25-10713
# Unit: 5
# Question: 5.2

import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create student dataset
data = {
    "Name": [
        "Aman", "Rahul", "Priya", "Rohan", "Neha",
        "Sumit", "Anjali", "Vikas", "Pooja", "Karan",
        "Riya", "Arjun", "Sneha", "Mohit", "Aakash",
        "Kavya", "Nitin", "Simran", "Varun", "Meena"
    ],

    "Python": [
        85, 70, 90, 65, 88, 55, 78, 60, 92, 75,
        82, 68, 95, 72, 80, 89, 58, 76, 84, 91
    ],

    "Java": [
        80, 75, 85, 60, 90, 50, 82, 65, 88, 70,
        78, 72, 93, 68, 85, 86, 55, 80, 81, 94
    ],

    "Math": [
        75, 65, 95, 70, 85, 60, 80, 55, 90, 78,
        84, 69, 92, 74, 88, 83, 62, 79, 86, 96
    ],

    "English": [
        90, 80, 88, 75, 92, 65, 85, 70, 95, 82,
        87, 76, 94, 78, 89, 91, 68, 84, 86, 93
    ],

    "DBMS": [
        85, 72, 92, 68, 87, 58, 83, 62, 94, 76,
        80, 71, 96, 73, 86, 88, 60, 81, 89, 95
    ]
}

df = pd.DataFrame(data)

print("===== STUDENT DATA =====")
print(df)

# Step 2: Calculate subject averages
subjects = ["Python", "Java", "Math", "English", "DBMS"]

averages = df[subjects].mean()

print("\n===== SUBJECT AVERAGES =====")
print(averages)

# Step 3: Calculate total marks
df["Total"] = df[subjects].sum(axis=1)

# Step 4: Calculate percentage
df["Percentage"] = df["Total"] / 5

# Step 5: Calculate grades
def calculate_grade(per):

    if per >= 90:
        return "A"
    elif per >= 80:
        return "B"
    elif per >= 70:
        return "C"
    elif per >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(calculate_grade)

print("\n===== FINAL STUDENT RESULT =====")
print(df)

# Step 6: Grade distribution
grade_count = df["Grade"].value_counts().sort_index()

print("\n===== GRADE DISTRIBUTION =====")
print(grade_count)

# Step 7: BAR CHART
plt.figure(figsize=(8, 5))

bars = plt.bar(
    averages.index,
    averages.values,
    color=["skyblue", "orange", "green", "pink", "purple"]
)

plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")

plt.grid(axis="y", alpha=0.3)

# Add value labels
for bar in bars:

    height = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"{height:.1f}",
        ha="center",
        va="bottom"
    )

plt.tight_layout()

plt.savefig("bar_chart.png", dpi=300)

plt.show()

# Step 8: PIE CHART
plt.figure(figsize=(7, 7))

explode = [0.1 if grade_count.idxmax() == grade
           else 0 for grade in grade_count.index]

plt.pie(
    grade_count,
    labels=grade_count.index,
    autopct="%1.1f%%",
    explode=explode,
    startangle=90
)

plt.title("Grade Distribution")

plt.legend(title="Grades")

plt.savefig("pie_chart.png", dpi=300)

plt.show()

# Step 9: HISTOGRAM
plt.figure(figsize=(8, 5))

plt.hist(
    df["Percentage"],
    bins=5,
    edgecolor="black"
)

plt.title("Student Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")

plt.grid(axis="y", alpha=0.3)

plt.savefig("histogram.png", dpi=300)

plt.show()

# Step 10: Display topper
topper = df.loc[df["Percentage"].idxmax()]

print("\n===== CLASS TOPPER =====")
print("Name:", topper["Name"])
print("Total Marks:", topper["Total"])
print("Percentage:", topper["Percentage"])
print("Grade:", topper["Grade"])

print("\nAll Charts Saved Successfully!")