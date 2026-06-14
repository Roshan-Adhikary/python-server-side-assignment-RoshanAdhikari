# 5. Write Python code to read from a CSV file of student marks and calculate average marks.

import csv

total_marks = 0
count = 0

with open('qn5_students.csv', 'r') as csvfile: #must create a csv file 
    reader = csv.DictReader(csvfile)
    
    for row in reader:
        total_marks += float(row['Marks'])
        count += 1

if count > 0:
    average = total_marks / count
    print(f"Average Marks: {average}")
else:
    print("No data found")