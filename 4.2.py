# Name: Vishal Kumar Singh  Roll No: RU-25-11792  Unit: 4  Question: 4.2
# Structured data ETL: CSV to JSON, XML and HTML

import csv
import json
import xml.etree.ElementTree as ET
from statistics import mean

rows = [[i, f"Student{i}", "CSE" if i % 2 else "IT", 50 + i * 5, "Pass"]
        for i in range(1, 11)]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["ID", "Name", "Branch", "Score", "Status"])
    writer.writerows(rows)

with open("students.csv", "r") as file:
    records = list(csv.DictReader(file))

scores = [int(row["Score"]) for row in records]
print("Mean:", mean(scores), "Minimum:", min(scores), "Maximum:", max(scores))
for branch in sorted(set(row["Branch"] for row in records)):
    group = [int(row["Score"]) for row in records if row["Branch"] == branch]
    print(branch, "count:", len(group), "mean:", mean(group))

clean = [row for row in records if int(row["Score"]) >= 70]
with open("students.json", "w") as file:
    json.dump(clean, file, indent=4)

root = ET.Element("Students")
for row in clean:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = value
ET.ElementTree(root).write("students.xml", encoding="unicode")

with open("students.html", "w") as file:
    file.write("<html><head><style>table{border-collapse:collapse}td,th{border:1px solid;padding:8px}</style></head><body>")
    file.write("<h2>Student Report</h2><table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th></tr>")
    for row in clean:
        file.write(f"<tr><td>{row['ID']}</td><td>{row['Name']}</td><td>{row['Branch']}</td><td>{row['Score']}</td></tr>")
    file.write("</table></body></html>")

print("Created students.csv, students.json, students.xml and students.html")
