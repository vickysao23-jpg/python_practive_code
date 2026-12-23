# Name: Vicky Sao
# Roll No: RU-25-10713
# Unit: 4
# Question: 4.2

import csv
import json
import xml.etree.ElementTree as ET

# Step 1: Create CSV file
students = [
    [1, "Aman", "CSE", 85, "Pass"],
    [2, "Rahul", "IT", 72, "Pass"],
    [3, "Priya", "CSE", 90, "Pass"],
    [4, "Rohan", "ECE", 65, "Pass"],
    [5, "Neha", "IT", 88, "Pass"],
    [6, "Sumit", "ECE", 45, "Fail"],
    [7, "Anjali", "CSE", 78, "Pass"],
    [8, "Vikas", "IT", 55, "Pass"],
    [9, "Pooja", "ECE", 92, "Pass"],
    [10, "Karan", "CSE", 60, "Pass"]
]

with open("students.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow(["ID", "Name", "Category", "Score", "Status"])

    writer.writerows(students)

print("CSV file created successfully!")

# Step 2: Read CSV file
records = []

with open("students.csv", "r") as file:

    reader = csv.DictReader(file)

    for row in reader:
        row["ID"] = int(row["ID"])
        row["Score"] = int(row["Score"])

        records.append(row)

# Step 3: Calculate summary statistics
categories = {}

for student in records:

    category = student["Category"]

    if category not in categories:
        categories[category] = []

    categories[category].append(student["Score"])

print("\n===== SUMMARY STATISTICS =====")

for category, scores in categories.items():

    mean = sum(scores) / len(scores)
    minimum = min(scores)
    maximum = max(scores)
    count = len(scores)

    print("\nCategory:", category)
    print("Mean:", mean)
    print("Minimum:", minimum)
    print("Maximum:", maximum)
    print("Count:", count)

# Step 4: Filter students using threshold
threshold = int(input("\nEnter minimum score: "))

filtered = []

for student in records:

    if student["Score"] >= threshold:
        filtered.append(student)

print("\n===== FILTERED STUDENTS =====")

for student in filtered:
    print(student)

# Step 5: Export JSON file
with open("students.json", "w") as file:

    json.dump(filtered, file, indent=4)

print("\nJSON file created successfully!")

# Step 6: Export XML file
root = ET.Element("Students")

for student in filtered:

    student_element = ET.SubElement(root, "Student")

    for key, value in student.items():

        child = ET.SubElement(student_element, key)
        child.text = str(value)

tree = ET.ElementTree(root)

ET.indent(tree, space="    ")

tree.write("students.xml", encoding="utf-8", xml_declaration=True)

print("XML file created successfully!")

# Step 7: Generate HTML report
with open("students.html", "w") as file:

    file.write("""
    <html>
    <head>
        <title>Student Report</title>
        <style>
            body {
                font-family: Arial;
                background-color: #f2f2f2;
                text-align: center;
            }

            table {
                margin: auto;
                border-collapse: collapse;
                width: 70%;
            }

            th, td {
                border: 1px solid black;
                padding: 10px;
            }

            th {
                background-color: lightblue;
            }
        </style>
    </head>

    <body>
        <h2>Student Performance Report</h2>

        <table>
            <tr>
                <th>ID</th>
                <th>Name</th>
                <th>Category</th>
                <th>Score</th>
                <th>Status</th>
            </tr>
    """)

    for student in filtered:

        file.write("<tr>")

        for key in ["ID", "Name", "Category", "Score", "Status"]:
            file.write("<td>" + str(student[key]) + "</td>")

        file.write("</tr>")

    file.write("""
        </table>
    </body>
    </html>
    """)

print("HTML report created successfully!")

print("\nAll ETL operations completed!")