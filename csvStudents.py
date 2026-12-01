# Before starting the project, complete these exercises yourself.
# Exercise	Task
# 1	Create a CSV file containing five students.
# 2	Read the CSV file and print every row.
# 3	Print only the names using DictReader().
# 4	Add a sixth student without overwriting existing data.
# 5	Create a new CSV file using DictWriter().

import csv

# printing students and printing only the names
with open('students.csv', 'r') as csvfile:
    reader = csv.reader(csvfile, delimiter=' ')
    for row in reader:
        print(row)


    reader = csv.DictReader(csvfile, delimiter=' ')
    for row in reader:
        print(row['names'])


# adding a student
with open('students.csv', 'a', newline='') as csvfile:
    fieldnames = ['names', 'ages', 'sex']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames, delimiter=' ')
    writer.writeheader()
    writer.writerow({'names': 'joy', 'ages': 18, 'sex': 'M'})
