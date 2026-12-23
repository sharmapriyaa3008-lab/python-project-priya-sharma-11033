# Name: Priya Sharma
# Roll Number: 11033
# Unit: 4
# Question Number: 4.2

import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict
from html import escape
from statistics import mean

csv_file = "students.csv"
records = [
    {"ID": 101, "Name": "Aarav", "Branch": "CSE", "Score": 88, "Status": "Pass"},
    {"ID": 102, "Name": "Diya", "Branch": "ECE", "Score": 76, "Status": "Pass"},
    {"ID": 103, "Name": "Kabir", "Branch": "CSE", "Score": 92, "Status": "Pass"},
    {"ID": 104, "Name": "Meera", "Branch": "IT", "Score": 64, "Status": "Pass"},
    {"ID": 105, "Name": "Arjun", "Branch": "ECE", "Score": 35, "Status": "Fail"},
    {"ID": 106, "Name": "Anaya", "Branch": "CSE", "Score": 81, "Status": "Pass"},
    {"ID": 107, "Name": "Ishaan", "Branch": "IT", "Score": 58, "Status": "Pass"},
    {"ID": 108, "Name": "Sara", "Branch": "ECE", "Score": 95, "Status": "Pass"},
    {"ID": 109, "Name": "Reyansh", "Branch": "CSE", "Score": 42, "Status": "Pass"},
    {"ID": 110, "Name": "Tara", "Branch": "IT", "Score": 29, "Status": "Fail"}
]

with open(csv_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=records[0].keys())
    writer.writeheader()
    writer.writerows(records)

with open(csv_file, "r", newline="", encoding="utf-8") as file:
    data = list(csv.DictReader(file))

for row in data:
    row["ID"] = int(row["ID"])
    row["Score"] = float(row["Score"])

groups = defaultdict(list)
for row in data:
    groups[row["Branch"]].append(row["Score"])

print("--- SUMMARY BY BRANCH ---")
for branch, scores in groups.items():
    print(branch, "Count:", len(scores), "Mean:", round(mean(scores), 2),
          "Min:", min(scores), "Max:", max(scores))

threshold = float(input("\nEnter minimum score threshold: "))
filtered = [row for row in data if row["Score"] >= threshold]

with open("cleaned_students.json", "w", encoding="utf-8") as file:
    json.dump(filtered, file, indent=4)

root = ET.Element("Students")
for row in filtered:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.indent(root, space="    ")
ET.ElementTree(root).write("cleaned_students.xml",
                           encoding="utf-8", xml_declaration=True)

table_rows = "\n".join(
    "<tr>" + "".join(f"<td>{escape(str(value))}</td>" for value in row.values())
    + "</tr>" for row in filtered
)
headers = "".join(f"<th>{escape(key)}</th>" for key in records[0].keys())
html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Student Report</title>
<style>
body {{ font-family: Arial; margin: 30px; }}
table {{ border-collapse: collapse; width: 100%; }}
th, td {{ border: 1px solid #999; padding: 8px; text-align: left; }}
th {{ background: #dce6f1; }}
tr:nth-child(even) {{ background: #f2f2f2; }}
</style></head><body>
<h2>Students Meeting Score Threshold: {threshold:g}</h2>
<table><tr>{headers}</tr>{table_rows}</table>
</body></html>"""

with open("student_report.html", "w", encoding="utf-8") as file:
    file.write(html)

print(f"\n{len(filtered)} records exported to JSON, XML and HTML.")
