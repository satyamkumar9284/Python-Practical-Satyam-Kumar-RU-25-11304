# Name: Satyam Kumar
# Roll Number: RU-25-11304
# Unit: 4 | Question: 4.2
# CSV to JSON, XML and HTML ETL pipeline.

import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict
from statistics import mean
from html import escape

records = [
    {"ID": "S01", "Name": "Aarav", "Branch": "CSE", "Score": 88, "Status": "Pass"},
    {"ID": "S02", "Name": "Riya", "Branch": "AIML", "Score": 92, "Status": "Pass"},
    {"ID": "S03", "Name": "Kabir", "Branch": "CSE", "Score": 67, "Status": "Pass"},
    {"ID": "S04", "Name": "Meera", "Branch": "ECE", "Score": 74, "Status": "Pass"},
    {"ID": "S05", "Name": "Ishaan", "Branch": "AIML", "Score": 81, "Status": "Pass"},
    {"ID": "S06", "Name": "Anaya", "Branch": "ECE", "Score": 55, "Status": "Pass"},
    {"ID": "S07", "Name": "Dev", "Branch": "CSE", "Score": 39, "Status": "Fail"},
    {"ID": "S08", "Name": "Sara", "Branch": "AIML", "Score": 96, "Status": "Pass"},
    {"ID": "S09", "Name": "Arjun", "Branch": "ECE", "Score": 63, "Status": "Pass"},
    {"ID": "S10", "Name": "Diya", "Branch": "CSE", "Score": 77, "Status": "Pass"}
]

with open("students.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=records[0].keys())
    writer.writeheader()
    writer.writerows(records)

with open("students.csv", "r", encoding="utf-8") as file:
    data = list(csv.DictReader(file))
for row in data:
    row["Score"] = int(row["Score"])

threshold = 60
cleaned = [row for row in data if row["Score"] >= threshold]
scores = [row["Score"] for row in data]
groups = defaultdict(list)
for row in data:
    groups[row["Branch"]].append(row["Score"])

print("Overall mean:", round(mean(scores), 2))
print("Minimum:", min(scores), "Maximum:", max(scores), "Count:", len(scores))
print("Branch-wise statistics:")
for branch, values in groups.items():
    print(branch, "mean:", round(mean(values), 2), "min:", min(values),
          "max:", max(values), "count:", len(values))

with open("students_cleaned.json", "w", encoding="utf-8") as file:
    json.dump(cleaned, file, indent=4)

root = ET.Element("Students")
for row in cleaned:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.indent(root, space="  ")
ET.ElementTree(root).write("students_cleaned.xml", encoding="utf-8", xml_declaration=True)

headers = list(records[0].keys())
html_rows = "\n".join(
    "<tr>" + "".join(f"<td>{escape(str(row[h]))}</td>" for h in headers) + "</tr>"
    for row in cleaned
)
html = """<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Student Report</title>
<style>body{font-family:Arial;margin:30px}table{border-collapse:collapse;width:80%}
th,td{border:1px solid #999;padding:9px;text-align:left}
th{background:#17365d;color:white}tr:nth-child(even){background:#eef3f8}</style>
</head><body><h1>Students scoring 60 or above</h1>
<table><tr>""" + "".join(f"<th>{h}</th>" for h in headers) + "</tr>" + html_rows + "</table></body></html>"

with open("students_report.html", "w", encoding="utf-8") as file:
    file.write(html)

print("\nExported students_cleaned.json, students_cleaned.xml and students_report.html")
